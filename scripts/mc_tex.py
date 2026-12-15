#!/usr/bin/env python3
"""
mc_tex.py - Zero-dependency (pure Python 3) toolkit for Mojang / Jappa-style Minecraft textures.

Commands
  ramp      --hex "#D83838" [--steps 5] [--metal] [--matte]
            Hue-shifted ramp (cool/saturated shadows, warm/desaturated highlights).
  render    <spec.json> --out <tex.png> [--preview <preview.png>] [--scale 16]
            Grid spec -> game-ready PNG + inspection sheet + automated style audit.
  analyze   <image.png>
            Inspect any reference PNG (vanilla or modded): palette, color count, HSV curve, footprint, light dir.
  template  --boxes "body:0,0:8,4,6;leg:28,0:1,3,1" --size 64x32 [--out spec.json]
            Box-UV template: prints/creates a mob spec whose grid is pre-filled with
            per-face marker letters (T top, B bottom, R right, F front, L left, K back).
  sheet     <a.png> [<b.png> ...] --out <showcase.png> [--scale 12]
            Showcase several native textures side by side.

Spec format (JSON)
  {
    "name": "ruby", "type": "item" | "block" | "mob",
    "palette": {"a": "#RRGGBB", "b": "#RRGGBBAA", ...},   // '.' and ' ' = transparent
    "grid": ["16 chars", ... 16 rows],
    "top_grid": [...],            // optional (block): separate top face for the 3D preview, saved as <out>_top.png
    "boxes": [ {"name": "body", "uv": [0,0], "size": [w,h,d]}, ... ]   // mob: Box-UV cuboids for 3D preview + lints
  }
"""

import argparse
import colorsys
import json
import os
import struct
import sys
import zlib
from typing import Dict, List, Optional, Tuple

RGBA = Tuple[int, int, int, int]
Grid = List[List[RGBA]]
CLEAR: RGBA = (0, 0, 0, 0)

# ---------------------------------------------------------------------------
# PNG I/O (RGBA 8-bit, no dependencies)
# ---------------------------------------------------------------------------

def _chunk(t: bytes, d: bytes) -> bytes:
    return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)


def write_png(path: str, px: Grid) -> None:
    h, w = len(px), len(px[0])
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    raw = bytearray()
    for row in px:
        raw.append(0)
        for p in row:
            raw.extend(p)
    data = b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
    data += _chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + _chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(data)


def read_png(path: str) -> Grid:
    with open(path, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a PNG: {path}")
    pos, idat, plte, trns = 8, [], None, None
    w = h = depth = ctype = 0
    while pos < len(data):
        ln = struct.unpack(">I", data[pos:pos + 4])[0]
        t, d = data[pos + 4:pos + 8], data[pos + 8:pos + 8 + ln]
        pos += 12 + ln
        if t == b"IHDR":
            w, h, depth, ctype = struct.unpack(">IIBB", d[:10])
        elif t == b"PLTE":
            plte = [tuple(d[i:i + 3]) for i in range(0, len(d), 3)]
        elif t == b"tRNS":
            trns = d
        elif t == b"IDAT":
            idat.append(d)
        elif t == b"IEND":
            break
    if depth != 8 or ctype not in (2, 3, 6):
        raise ValueError(f"Unsupported PNG (depth={depth}, type={ctype})")
    bpp = {2: 3, 3: 1, 6: 4}[ctype]
    raw = zlib.decompress(b"".join(idat))
    stride = w * bpp
    rec = bytearray(h * stride)
    i = 0
    for y in range(h):
        flt = raw[i]; i += 1
        for x in range(stride):
            v = raw[i]; i += 1
            a = rec[y * stride + x - bpp] if x >= bpp else 0
            b = rec[(y - 1) * stride + x] if y else 0
            c = rec[(y - 1) * stride + x - bpp] if (y and x >= bpp) else 0
            if flt == 1: v += a
            elif flt == 2: v += b
            elif flt == 3: v += (a + b) >> 1
            elif flt == 4:
                p = a + b - c; pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                v += a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
            rec[y * stride + x] = v & 0xFF
    out: Grid = []
    for y in range(h):
        row = []
        for x in range(w):
            o = y * stride + x * bpp
            if ctype == 6:
                row.append(tuple(rec[o:o + 4]))
            elif ctype == 2:
                row.append((rec[o], rec[o + 1], rec[o + 2], 255))
            else:
                idx = rec[o]
                r, g, b = plte[idx]
                row.append((r, g, b, trns[idx] if trns and idx < len(trns) else 255))
        out.append(row)
    return out

# ---------------------------------------------------------------------------
# Color helpers
# ---------------------------------------------------------------------------

def parse_hex(c: str) -> RGBA:
    c = c.strip().lstrip("#")
    if len(c) == 6:
        return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), 255)
    if len(c) == 8:
        return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), int(c[6:8], 16))
    raise ValueError(f"Bad hex color: #{c}")


def to_hex(p: RGBA) -> str:
    return f"#{p[0]:02X}{p[1]:02X}{p[2]:02X}" + ("" if p[3] == 255 else f"{p[3]:02X}")


def lum(p: RGBA) -> float:
    return 0.2126 * p[0] + 0.7152 * p[1] + 0.0722 * p[2]


def shade(p: RGBA, k: float) -> RGBA:
    return (min(255, int(p[0] * k)), min(255, int(p[1] * k)), min(255, int(p[2] * k)), p[3])


def _toward(h: float, target: float, amt: float) -> float:
    diff = ((target - h + 180.0) % 360.0) - 180.0
    return (h + max(-amt, min(amt, diff))) % 360.0


def jappa_ramp(base: str, steps: int = 5, metal: bool = False, matte: bool = False) -> List[str]:
    """Midtone-out ramp. Shadows -> toward blue/purple (~250 deg) and more saturated;
    highlights -> toward yellow (~60 deg) and less saturated. 'metal' widens value
    jumps (reflective), 'matte' keeps saturation flat (stone, dirt, ash)."""
    r, g, b, _ = parse_hex(base)
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    h *= 360
    mid = (steps - 1) // 2
    dv_dark, dv_lit = (0.20, 0.17) if metal else (0.15, 0.12)
    out = []
    for i in range(steps):
        d = i - mid
        if d == 0:
            nh, ns, nv = h, s, v
        elif d < 0:
            n = -d
            nh = _toward(h, 250.0, (7 if matte else 11) * n)
            ns = min(0.95, s + (0.02 if matte or s < 0.12 else 0.09) * n)
            nv = max(0.10, v - dv_dark * n)
        else:
            n = d
            nh = _toward(h, 60.0, (5 if matte else 9) * n)
            ns = max(0.04, s - (0.04 if matte else 0.11) * n)
            nv = min(0.98, v + dv_lit * n)
        rr, gg, bb = colorsys.hsv_to_rgb(nh / 360, ns, nv)
        out.append(to_hex((round(rr * 255), round(gg * 255), round(bb * 255), 255)))
    return out

# ---------------------------------------------------------------------------
# Canvas helpers
# ---------------------------------------------------------------------------

def canvas(w: int, h: int, bg: RGBA) -> Grid:
    return [[bg] * w for _ in range(h)]


def blend(dst: RGBA, src: RGBA) -> RGBA:
    a = src[3] / 255
    if a >= 1: return src
    if a <= 0: return dst
    return (round(src[0] * a + dst[0] * (1 - a)), round(src[1] * a + dst[1] * (1 - a)),
            round(src[2] * a + dst[2] * (1 - a)), 255)


def rect(c: Grid, x0: int, y0: int, w: int, h: int, col: RGBA) -> None:
    for y in range(max(0, y0), min(len(c), y0 + h)):
        row = c[y]
        for x in range(max(0, x0), min(len(row), x0 + w)):
            row[x] = col


def checker(c: Grid, x0: int, y0: int, w: int, h: int, cell: int = 8) -> None:
    for y in range(h):
        for x in range(w):
            c[y0 + y][x0 + x] = (54, 58, 66, 255) if ((x // cell + y // cell) % 2 == 0) else (68, 72, 82, 255)


def blit(c: Grid, src: Grid, dx: int, dy: int, s: int, gray: bool = False, k: float = 1.0) -> None:
    for sy, row in enumerate(src):
        for sx, p in enumerate(row):
            if p[3] == 0:
                continue
            if gray:
                l = round(lum(p)); p = (l, l, l, p[3])
            if k != 1.0:
                p = shade(p, k)
            for yy in range(dy + sy * s, dy + sy * s + s):
                if 0 <= yy < len(c):
                    r = c[yy]
                    for xx in range(dx + sx * s, dx + sx * s + s):
                        if 0 <= xx < len(r):
                            r[xx] = blend(r[xx], p)


def fill_quad(c: Grid, pts, col: RGBA) -> None:
    """Fill a convex quad (scanline, point-in-polygon at pixel centers)."""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    for y in range(int(min(ys)), int(max(ys)) + 1):
        if not (0 <= y < len(c)): continue
        for x in range(int(min(xs)), int(max(xs)) + 1):
            if not (0 <= x < len(c[0])): continue
            px, py = x + 0.5, y + 0.5
            sign = 0; inside = True
            for i in range(4):
                ax, ay = pts[i]; bx, by = pts[(i + 1) % 4]
                cr = (bx - ax) * (py - ay) - (by - ay) * (px - ax)
                if cr != 0:
                    sg = 1 if cr > 0 else -1
                    if sign == 0: sign = sg
                    elif sg != sign: inside = False; break
            if inside:
                c[y][x] = blend(c[y][x], col)


def face_iso(c: Grid, tex: Grid, origin, ux, uy, k: float) -> None:
    """Project a texture face: texel (i,j) -> origin + i*ux + j*uy (ux, uy are 2D vectors)."""
    for j, row in enumerate(tex):
        for i, p in enumerate(row):
            if p[3] == 0: continue
            ox = origin[0] + i * ux[0] + j * uy[0]
            oy = origin[1] + i * ux[1] + j * uy[1]
            pts = [(ox, oy), (ox + ux[0], oy + ux[1]), (ox + ux[0] + uy[0], oy + ux[1] + uy[1]), (ox + uy[0], oy + uy[1])]
            fill_quad(c, pts, shade(p, k))


def crop(px: Grid, x: int, y: int, w: int, h: int) -> Grid:
    return [[px[yy][xx] if (0 <= yy < len(px) and 0 <= xx < len(px[0])) else CLEAR for xx in range(x, x + w)] for yy in range(y, y + h)]


def flip_h(px: Grid) -> Grid:
    return [list(reversed(r)) for r in px]

# ---------------------------------------------------------------------------
# Box UV (Minecraft entity layout)
# ---------------------------------------------------------------------------

def box_faces(u: int, v: int, w: int, h: int, d: int) -> Dict[str, Tuple[int, int, int, int]]:
    """Return face rects (x, y, w, h) in vanilla box-UV layout.
    Row 1: [d gap][top w][bottom w]   Row 2: [right d][front w][left d][back w]
    'right' = the entity's right side (seen on the viewer's LEFT when facing it)."""
    return {
        "top": (u + d, v, w, d), "bottom": (u + d + w, v, w, d),
        "right": (u, v + d, d, h), "front": (u + d, v + d, w, h),
        "left": (u + d + w, v + d, d, h), "back": (u + d + w + d, v + d, w, h),
    }

FACE_MARK = {"top": "T", "bottom": "B", "right": "R", "front": "F", "left": "L", "back": "K"}

# ---------------------------------------------------------------------------
# 3D previews (in-game style face shading: top 1.0, N/S 0.8, E/W 0.6)
# ---------------------------------------------------------------------------

def iso_block(side: Grid, top: Grid, s: int) -> Grid:
    n = len(side)
    W = int(2 * n * s * 0.87) + 4
    H = int(n * s * 2) + 4
    c = canvas(W, H, (36, 39, 46, 255))
    a = s * 0.866; b = s * 0.5
    cx, cy = W / 2, 2
    # top: x axis -> down-right, z axis -> down-left
    face_iso(c, top, (cx, cy), (a, b), (-a, b), 1.0)
    # left (south) face: origin at left corner of top
    face_iso(c, side, (cx - n * a, cy + n * b), (a, b), (0, s), 0.8)
    # right (east) face
    face_iso(c, side, (cx, cy + 2 * n * b), (a, -b), (0, s), 0.6)
    return c


def iso_box(tex: Grid, box: dict, s: int) -> Grid:
    u, v = box["uv"]; w, h, d = box["size"]
    f = box_faces(u, v, w, h, d)
    front = crop(tex, *f["front"]); top = crop(tex, *f["top"]); left = crop(tex, *f["left"])
    a = s * 0.866; b = s * 0.5
    W = int((w + d) * a) + 6; H = int((w + d) * b + h * s) + 6
    c = canvas(W, H, (36, 39, 46, 255))
    ox, oy = 3, 3 + d * b
    # top face: texel rows run back->front (row 0 = back edge)
    face_iso(c, top, (ox + d * a, oy - d * b), (a, b), (-a, b), 1.0)
    face_iso(c, front, (ox, oy), (a, b), (0, s), 0.85)
    face_iso(c, left, (ox + w * a, oy + w * b), (a, -b), (0, s), 0.65)
    return c

# ---------------------------------------------------------------------------
# Preview sheet
# ---------------------------------------------------------------------------

def item_slot(px: Grid, size: int) -> Grid:
    c = canvas(size, size, (198, 198, 198, 255))
    pad = size // 10
    rect(c, pad, pad, size - 2 * pad, size - 2 * pad, (55, 55, 55, 255))
    bd = max(2, size // 40)
    rect(c, pad + bd, pad + bd, size - 2 * pad - bd, size - 2 * pad - bd, (255, 255, 255, 255))
    rect(c, pad + bd, pad + bd, size - 2 * pad - 2 * bd, size - 2 * pad - 2 * bd, (139, 139, 139, 255))
    s = max(1, (size - 2 * pad - 6 * bd) // len(px[0]))
    off = (size - s * len(px[0])) // 2
    blit(c, px, off, off, s)
    return c


def paste(dst: Grid, src: Grid, x: int, y: int) -> None:
    for yy, row in enumerate(src):
        if 0 <= y + yy < len(dst):
            d = dst[y + yy]
            for xx, p in enumerate(row):
                if 0 <= x + xx < len(d):
                    d[x + xx] = p


def build_preview(px: Grid, kind: str, palette: List[RGBA], s: int, top: Optional[Grid] = None,
                  boxes: Optional[list] = None) -> Grid:
    h, w = len(px), len(px[0])
    s = max(4, min(s, 512 // max(w, h)))
    pad = 16
    panels: List[Grid] = []
    main = canvas(w * s, h * s, (0, 0, 0, 255)); checker(main, 0, 0, w * s, h * s, max(4, s // 2)); blit(main, px, 0, 0, s)
    panels.append(main)
    side = w * s
    if kind == "block":
        t = max(1, side // (w * 3)); tile = canvas(side, side, (36, 39, 46, 255))
        o = (side - w * t * 3) // 2
        for ty in range(3):
            for tx in range(3):
                blit(tile, px, o + tx * w * t, o + ty * h * t, t)
        panels.append(tile)
        panels.append(iso_block(px, top or px, max(2, side // (2 * w))))
    elif kind == "item":
        panels.append(item_slot(px, side))
    elif kind == "mob" and boxes:
        views = [iso_box(px, bx, max(3, s // 2)) for bx in boxes]
        tot_w = sum(len(v[0]) for v in views) + pad * (len(views) - 1)
        tot_h = max(len(v) for v in views)
        strip = canvas(tot_w, tot_h, (36, 39, 46, 255)); x = 0
        for v in views:
            paste(strip, v, x, tot_h - len(v)); x += len(v[0]) + pad
        panels.append(strip)
    g = canvas(w * (s // 2), h * (s // 2), (60, 60, 60, 255)); blit(g, px, 0, 0, s // 2, gray=True)
    panels.append(g)
    # native-size readability strip: 1x, 2x, 3x on light and dark backgrounds
    nat_w = (w * 6 + 4 * 3) * 2 + pad; nat_h = h * 3 + 8
    nat = canvas(nat_w, nat_h, (24, 26, 32, 255)); x = 0
    for bg in ((139, 139, 139, 255), (40, 40, 44, 255)):
        rect(nat, x, 0, w * 6 + 12, nat_h, bg); xx = x + 2
        for k in (1, 2, 3):
            blit(nat, px, xx, 2, k); xx += w * k + 4
        x += w * 6 + 12 + pad
    total_w = pad + sum(len(p[0]) + pad for p in panels)
    total_w = max(total_w, nat_w + 2 * pad)
    top_h = max(len(p) for p in panels)
    total_h = pad + top_h + pad + nat_h + pad + 28 + pad
    c = canvas(total_w, total_h, (24, 26, 32, 255)); x = pad
    for p in panels:
        rect(c, x - 2, pad - 2, len(p[0]) + 4, len(p) + 4, (92, 98, 112, 255)); paste(c, p, x, pad); x += len(p[0]) + pad
    y = pad + top_h + pad
    paste(c, nat, pad, y)
    y += nat_h + pad
    pal = sorted([p for p in palette if p[3] > 0], key=lum)
    if pal:
        sw = max(8, min(40, (total_w - 2 * pad) // len(pal)))
        for i, p in enumerate(pal):
            rect(c, pad + i * sw, y, sw - 2, 28, p)
    return c

# ---------------------------------------------------------------------------
# Style audit (heuristics distilled from the Blockbench style guide & Plantkillable)
# ---------------------------------------------------------------------------

def _region_stats(px: Grid, x0, y0, w, h):
    vals = [lum(px[y][x]) for y in range(y0, y0 + h) for x in range(x0, x0 + w) if px[y][x][3] > 0]
    return (sum(vals) / len(vals)) if vals else None


def audit(px: Grid, kind: str, boxes: Optional[list] = None, framed: bool = False) -> List[str]:
    H, W = len(px), len(px[0])
    out: List[str] = []
    opaque = [(x, y) for y in range(H) for x in range(W) if px[y][x][3] > 0]
    cols = {px[y][x] for x, y in opaque}
    out.append(f"Size       : {W}x{H}, {len(opaque)} opaque px, {len(cols)} colors")
    if not opaque:
        return out + ["WARN: texture is empty"]
    ls = [lum(px[y][x]) for x, y in opaque]
    lo, hi = min(ls), max(ls)
    out.append(f"Value range: {lo:.0f}..{hi:.0f} (spread {hi - lo:.0f})")
    if kind == "item" and hi - lo < 90:
        out.append("WARN: items are higher-contrast than blocks; push the darkest outline / brightest highlight further apart")
    if kind == "block" and hi - lo > 170:
        out.append("NOTE: very high block contrast (bedrock-like). Fine for rough/ore blocks, too loud for walls (terracotta/stone)")
    if any(px[y][x][:3] == (0, 0, 0) for x, y in opaque):
        out.append("WARN: pure #000000 found - use a tinted, hue-shifted darkest shade")
    nwhite = sum(1 for x, y in opaque if px[y][x][:3] == (255, 255, 255))
    if nwhite > 2:
        out.append(f"WARN: {nwhite} pure #FFFFFF px - reserve near-white for 1-2 px glints")
    semi = sum(1 for x, y in opaque if px[y][x][3] < 255)
    if semi and kind != "block":
        out.append(f"NOTE: {semi} semi-transparent px (only valid for translucent materials such as glass/ice/slime)")

    # orphans: pixel differing from all 8 neighbours AND not a darkest/brightest accent
    def nb(x, y, wrap):
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx or dy:
                    nx, ny = x + dx, y + dy
                    if wrap: yield px[ny % H][nx % W]
                    elif 0 <= nx < W and 0 <= ny < H: yield px[ny][nx]
    orphans = 0
    for x, y in opaque:
        n = list(nb(x, y, kind == "block"))
        if n and all(q[3] > 0 for q in n) and all(q != px[y][x] for q in n):
            orphans += 1
    out.append(f"Isolated px: {orphans} (single pixels unlike all 8 neighbours = noise unless they are deliberate glints/dots)")
    if orphans > max(4, len(opaque) // 25):
        out.append("WARN: noisy - merge stray pixels into clusters; every pixel must mean something")

    # light direction: top-left half must be brighter than bottom-right half
    tl = [lum(px[y][x]) for x, y in opaque if x + y < (W + H) / 2 - 1]
    br = [lum(px[y][x]) for x, y in opaque if x + y > (W + H) / 2]
    if tl and br and kind in ("item", "block"):
        d = sum(tl) / len(tl) - sum(br) / len(br)
        out.append(f"Light dir  : top-left minus bottom-right mean value = {d:+.1f}")
        if d < 0 and kind == "item":
            out.append("WARN: bottom-right is brighter than top-left - light must come from the TOP-LEFT")

    if kind == "item":
        edge = [(x, y) for x, y in opaque if any(not (0 <= x + dx < W and 0 <= y + dy < H) or px[y + dy][x + dx][3] == 0
                                              for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
        inner = [(x, y) for x, y in opaque if (x, y) not in set(edge)]
        if inner:
            le = sum(lum(px[y][x]) for x, y in edge) / len(edge)
            li = sum(lum(px[y][x]) for x, y in inner) / len(inner)
            out.append(f"Outline    : edge mean {le:.0f} vs interior {li:.0f}")
            if le > li - 15:
                out.append("WARN: outline is not significantly darker than the fill (items need a darker outline)")
            # outline lit side: outline pixels on top-left should be lighter than bottom-right
            etl = [lum(px[y][x]) for x, y in edge if x + y < (W + H) / 2 - 1]
            ebr = [lum(px[y][x]) for x, y in edge if x + y > (W + H) / 2]
            if etl and ebr and sum(etl) / len(etl) <= sum(ebr) / len(ebr):
                out.append("WARN: outline should be brighter where exposed to light (top-left) than in shadow")
            # hugging / rim-light ring: inner ring dominated by one colour
            eset = set(edge)
            ring = [px[y][x] for x, y in inner if any((x + dx, y + dy) in eset for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
            if ring:
                top = max(set(ring), key=ring.count)
                if ring.count(top) / len(ring) > 0.65 and len(ring) > 12:
                    out.append("WARN: one colour hugs the whole inside of the outline (banding/'rim highlight around the item'); "
                               "light should follow the form, not trace the silhouette")
        xs = [x for x, _ in opaque]; ys = [y for _, y in opaque]
        bw, bh = max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
        out.append(f"Footprint  : {bw}x{bh} - size by DETAIL NEED, not by canvas: small/simple objects (nugget, seed, "
                   "berry, gem, key) look cleaner compact (~6-11 px); use the full 14-16 px only when the object "
                   "needs that many pixels to read (tools, armor, complex items)")
        if bw >= 15 and bh >= 15:
            out.append("NOTE: silhouette touches/nearly touches every edge - make sure the detail justifies it; leave 1 px breathing room")
        if len(cols) > 14:
            out.append("NOTE: >14 colours - item palettes are usually ~7 per material")

    if kind == "block":
        hs = sum(abs(lum(px[y][W - 1]) - lum(px[y][0])) for y in range(H)) / H
        vs = sum(abs(lum(px[H - 1][x]) - lum(px[0][x])) for x in range(W)) / W
        inner_h = sum(abs(lum(px[y][x]) - lum(px[y][x + 1])) for y in range(H) for x in range(W - 1)) / (H * (W - 1))
        out.append(f"Tiling     : wrap seam H={hs:.1f} V={vs:.1f} vs average neighbour step {inner_h:.1f}" + (" (framed block)" if framed else ""))
        if not framed and max(hs, vs) > inner_h * 1.8 + 6:
            out.append("WARN: wrap seam is much harsher than the interior - a visible grid will appear when tiled")
        q = W // 2
        c = _region_stats(px, q // 2, q // 2, q, q); e = _region_stats(px, 0, 0, W, 2)
        if c is not None and e is not None and c - e > 25:
            out.append("WARN: bright centre / dark border = pillow shading (only OK for framed blocks)")

    if kind == "mob" and boxes:
        for bx in boxes:
            u, v = bx["uv"]; w, h, d = bx["size"]
            f = box_faces(u, v, w, h, d)
            m = {k: _region_stats(px, *r) for k, r in f.items()}
            if m["top"] is not None and m["bottom"] is not None and m["top"] <= m["bottom"]:
                out.append(f"WARN: [{bx['name']}] top face is not brighter than bottom face")
            if m["front"] is not None and m["back"] is not None and m["front"] < m["back"] - 2:
                out.append(f"WARN: [{bx['name']}] front face is darker than back face (top & front must be brightest)")
            # pixel bleed: identical colour run continuing across a fold between adjacent faces
            pairs = [("right", "front"), ("front", "left"), ("left", "back")]
            for a, b in pairs:
                ax, ay, aw, ah = f[a]; bxx, by, bw, bh = f[b]
                if aw == 0 or bw == 0: continue
                same = sum(1 for yy in range(ah) if px[ay + yy][ax + aw - 1] == px[by + yy][bxx] and px[by + yy][bxx][3] > 0)
                if ah >= 3 and same / ah > 0.75:
                    out.append(f"NOTE: [{bx['name']}] {a}->{b} fold: {same}/{ah} edge px identical - 'pixel bleed'; "
                               "break lines so they do not continue straight around the corner")
            if any(px[y][x][3] == 0 for k, r in f.items() for y in range(r[1], r[1] + r[3]) for x in range(r[0], r[0] + r[2])):
                out.append(f"NOTE: [{bx['name']}] has transparent pixels on its faces (OK only if intentional cut-outs)")
    return out

# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

def load_grid(rows: List[str], pal: Dict[str, RGBA]) -> Grid:
    w = len(rows[0]); g: Grid = []
    for y, r in enumerate(rows):
        if len(r) != w:
            raise ValueError(f"row {y} has length {len(r)}, expected {w}: '{r}'")
        row = []
        for x, ch in enumerate(r):
            if ch not in pal:
                raise ValueError(f"unknown palette key '{ch}' at x={x}, y={y}")
            row.append(pal[ch])
        g.append(row)
    return g


def cmd_ramp(a):
    labels = ["darkest/outline", "shadow", "midtone", "lit", "highlight", "glint", "extra"]
    ramp = jappa_ramp(a.hex, a.steps, a.metal, a.matte)
    print(f"Hue-shifted ramp from midtone {a.hex.upper()} (dark -> light):")
    for i, c in enumerate(ramp):
        print(f"  [{i}] {c}")


def cmd_render(a):
    spec = json.load(open(a.spec, encoding="utf-8"))
    kind = spec.get("type", "item").lower()
    pal: Dict[str, RGBA] = {".": CLEAR, " ": CLEAR}
    order: List[RGBA] = []
    for k, v in spec["palette"].items():
        pal[k] = parse_hex(v)
        if pal[k][3] and pal[k] not in order:
            order.append(pal[k])
    px = load_grid(spec["grid"], pal)
    write_png(a.out, px)
    print(f"Texture  -> {a.out}")
    top = None
    if spec.get("top_grid"):
        top = load_grid(spec["top_grid"], pal)
        tp = os.path.splitext(a.out)[0] + "_top.png"
        write_png(tp, top); print(f"Top face -> {tp}")
    boxes = spec.get("boxes")
    if a.preview:
        write_png(a.preview, build_preview(px, kind, order, a.scale, top, boxes))
        print(f"Preview  -> {a.preview}")
    used = {p for r in px for p in r if p[3]}
    unused = [k for k, v in spec["palette"].items() if v and parse_hex(v) not in used and (top is None or parse_hex(v) not in {p for r in top for p in r})]
    framed = bool(spec.get("framed", False))
    print("--- Style audit ---")
    for line in audit(px, kind, boxes, framed=framed):
        print("  " + line)
    if unused:
        print(f"  NOTE: unused palette keys: {', '.join(unused)}")


def cmd_template(a):
    W, H = (int(t) for t in a.size.lower().split("x"))
    grid = [["." for _ in range(W)] for _ in range(H)]
    boxes = []
    for part in a.boxes.split(";"):
        name, uv, size = part.split(":")
        u, v = (int(t) for t in uv.split(","))
        w, h, d = (int(t) for t in size.split(","))
        boxes.append({"name": name, "uv": [u, v], "size": [w, h, d]})
        for face, (x, y, fw, fh) in box_faces(u, v, w, h, d).items():
            for yy in range(y, y + fh):
                for xx in range(x, x + fw):
                    if 0 <= yy < H and 0 <= xx < W:
                        if grid[yy][xx] != ".":
                            print(f"WARN: overlap at {xx},{yy} ({name}.{face})", file=sys.stderr)
                        grid[yy][xx] = FACE_MARK[face]
    spec = {"name": "mob_template", "type": "mob",
            "palette": {m: c for m, c in zip("TBRFLK", ["#C8D0A0", "#505060", "#8090B0", "#B0C890", "#90A0C0", "#686878"])},
            "grid": ["".join(r) for r in grid], "boxes": boxes}
    txt = json.dumps(spec, indent=1)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt); print(f"Template -> {a.out}")
    for r in spec["grid"]:
        print(r)


def cmd_sheet(a):
    texs = [read_png(p) for p in a.inputs]
    s, pad = a.scale, 16
    mh = max(len(t) * s for t in texs)
    W = pad + sum(len(t[0]) * s + pad for t in texs)
    c = canvas(W, mh + 2 * pad, (26, 29, 36, 255)); x = pad
    for t in texs:
        w, h = len(t[0]) * s, len(t) * s; y = pad + (mh - h) // 2
        rect(c, x - 2, y - 2, w + 4, h + 4, (96, 102, 118, 255)); checker(c, x, y, w, h, max(4, s // 2)); blit(c, t, x, y, s)
        x += w + pad
    write_png(a.out, c); print(f"Sheet -> {a.out}")


def cmd_analyze(a):
    from collections import Counter
    px = read_png(a.image)
    h, w = len(px), len(px[0])
    if w == 16 and h > 16:
        px = px[:16]; h = 16
        print(f"Note: cropped animated strip to top 16x16 frame")
    op = [(x, y, px[y][x]) for y in range(h) for x in range(w) if px[y][x][3] > 0]
    if not op:
        print("Empty image"); return
    cols = Counter(p[:3] for _, _, p in op)
    lums = [lum((*c, 255)) for _, _, c in op]
    hsvs = sorted((colorsys.rgb_to_hsv(p[0]/255, p[1]/255, p[2]/255) for _, _, p in op), key=lambda t: t[2])
    n3 = max(1, len(hsvs) // 3)
    sd = sum(t[1] for t in hsvs[:n3]) / n3 * 100
    sm = sum(t[1] for t in hsvs[n3:2*n3]) / max(1, len(hsvs[n3:2*n3])) * 100
    sl = sum(t[1] for t in hsvs[2*n3:]) / max(1, len(hsvs[2*n3:])) * 100
    xs = [x for x, _, _ in op]; ys = [y for _, y, _ in op]
    tl = [lum(p) for x, y, p in op if x + y < (w + h) / 2 - 1]
    br = [lum(p) for x, y, p in op if x + y > (w + h) / 2]
    ld = (sum(tl)/len(tl) - sum(br)/len(br)) if (tl and br) else 0.0
    print(f"File       : {a.image} ({w}x{h}, footprint {max(xs)-min(xs)+1}x{max(ys)-min(ys)+1})")
    print(f"Colors     : {len(cols)} unique opaque colors")
    print(f"Luminance  : {min(lums):.0f}..{max(lums):.0f} (spread {max(lums)-min(lums):.0f}), TL-BR={ld:+.1f}")
    print(f"Saturation : dark={sd:.0f}% / mid={sm:.0f}% / light={sl:.0f}%")
    top = [f"#{r:02X}{g:02X}{b:02X}({n})" for (r, g, b), n in cols.most_common(12)]
    print("Top colors : " + " ".join(top))


def main():
    ap = argparse.ArgumentParser(description="Mojang/Jappa-style Minecraft texture toolkit")
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("ramp"); p.add_argument("--hex", required=True); p.add_argument("--steps", type=int, default=5)
    p.add_argument("--metal", action="store_true"); p.add_argument("--matte", action="store_true"); p.set_defaults(f=cmd_ramp)
    p = sp.add_parser("render"); p.add_argument("spec"); p.add_argument("--out", required=True); p.add_argument("--preview")
    p.add_argument("--scale", type=int, default=16); p.set_defaults(f=cmd_render)
    p = sp.add_parser("analyze"); p.add_argument("image"); p.set_defaults(f=cmd_analyze)
    p = sp.add_parser("template"); p.add_argument("--boxes", required=True); p.add_argument("--size", default="64x32")
    p.add_argument("--out"); p.set_defaults(f=cmd_template)
    p = sp.add_parser("sheet"); p.add_argument("inputs", nargs="+"); p.add_argument("--out", required=True)
    p.add_argument("--scale", type=int, default=12); p.set_defaults(f=cmd_sheet)
    a = ap.parse_args(); a.f(a)


if __name__ == "__main__":
    main()
