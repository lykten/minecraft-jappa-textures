#!/usr/bin/env python3
"""
Stage 10: Local Indexed Reference Search Engine (`tools/ref_search.py`).

Queries `dataset/index/textures.sqlite` (strictly `split = 'research'` by default)
so the agent only loads the 4-8 most relevant references instead of scanning the dataset.

Supports filtering by:
  --name, --material, --purpose, --object-type, --direction, --source,
  --res, --max-colors, --min-contrast, --min-tl-br, --similar-to <png>
And optional compact 4x nearest-neighbor contact sheet export (`--sheet out.png`)
with exact palette hexes for each hit.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import sqlite3
import sys
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB = Path(os.environ.get("MC_TEX_DB", str(ROOT / "dataset" / "index" / "textures.sqlite")))


def compute_dhash(img_rgba: Image.Image) -> str:
    arr = np.asarray(img_rgba, dtype=np.float32)
    val = arr[:, :, :3].max(axis=2) * (arr[:, :, 3] / 255.0)
    val_img = Image.fromarray(np.clip(val, 0, 255).astype(np.uint8), mode="L")
    small = val_img.resize((9, 8), Image.Resampling.BILINEAR)
    s_arr = np.asarray(small, dtype=np.int16)
    diff = s_arr[:, 1:] > s_arr[:, :-1]
    bits = 0
    for b in diff.flatten():
        bits = (bits << 1) | int(b)
    return f"{bits:016x}"


def hamming_hex(a: str, b: str) -> int:
    return (int(a, 16) ^ int(b, 16)).bit_count()


def load_texture_image(stype: str, spath: str, rel_path: str, fw: int, fh: int) -> Optional[Image.Image]:
    raw: Optional[bytes] = None
    if stype in {"jar", "zip"}:
        with zipfile.ZipFile(spath, "r") as zf:
            for info in zf.infolist():
                if info.is_dir():
                    continue
                norm = info.filename.replace("\\", "/").lstrip("/")
                idx = norm.find("assets/")
                if idx != -1 and (idx == 0 or norm[idx - 1] == "/") and norm[idx:] == rel_path:
                    raw = zf.read(info)
                    break
    else:
        p = Path(spath) / rel_path
        if not p.exists():
            for m in Path(spath).rglob(Path(rel_path).name):
                if m.as_posix().endswith(rel_path):
                    p = m
                    break
        if p.exists():
            raw = p.read_bytes()
    if not raw:
        return None
    with Image.open(io.BytesIO(raw)) as im:
        return im.convert("RGBA").crop((0, 0, fw, fh))


def extract_top_palette(im: Image.Image, limit: int = 8) -> List[str]:
    arr = np.asarray(im, dtype=np.uint8)
    vis = arr[:, :, 3] > 16
    if not np.any(vis):
        return []
    rgb = arr[vis][:, :3]
    packed = (rgb[:, 0].astype(np.uint32) << 16) | (rgb[:, 1].astype(np.uint32) << 8) | rgb[:, 2].astype(np.uint32)
    uniq, counts = np.unique(packed, return_counts=True)
    order = np.argsort(counts)[::-1][:limit]
    cols = []
    for v in uniq[order]:
        r, g, b = (int(v) >> 16) & 255, (int(v) >> 8) & 255, int(v) & 255
        lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
        cols.append((lum, f"#{r:02X}{g:02X}{b:02X}"))
    cols.sort(key=lambda x: x[0])
    return [c[1] for c in cols]


def render_ref_sheet(hits: List[Dict[str, Any]], out_path: Path) -> None:
    if not hits:
        return
    scale = 4
    tile = 16 * scale  # 64
    pad = 10
    row_h = tile + 22
    W = 540
    H = pad * 2 + len(hits) * row_h
    canvas = Image.new("RGBA", (W, H), (28, 30, 36, 255))
    dr = ImageDraw.Draw(canvas)

    for idx, h in enumerate(hits):
        y = pad + idx * row_h
        im: Optional[Image.Image] = h.get("_img")
        # Checkerboard cell
        for cy in range(0, tile, 8):
            for cx in range(0, tile, 8):
                c = (56, 60, 72, 255) if ((cx // 8 + cy // 8) % 2 == 0) else (44, 48, 58, 255)
                dr.rectangle([pad + cx, y + cy, pad + cx + 7, y + cy + 7], fill=c)
        if im is not None:
            canvas.alpha_composite(im.resize((tile, tile), Image.Resampling.NEAREST), (pad, y))

        tx = pad + tile + 12
        dr.text((tx, y + 2), f"{h['source_group']} : {h['asset_name']}  [{h['purpose']}/{h['material']}]", fill=(230, 235, 245, 255))
        dr.text(
            (tx, y + 18),
            f"dir={h['art_direction']} | col={h['unique_colors']} | ctr={h['global_contrast']} | orph={h['orphan_pct']}% | TL-BR={h['light_tl_br']}",
            fill=(155, 168, 185, 255),
        )
        # Palette swatches
        for s_idx, hx in enumerate(h.get("palette", [])[:10]):
            sx = tx + s_idx * 22
            sy = y + 36
            r, g, b = int(hx[1:3], 16), int(hx[3:5], 16), int(hx[5:7], 16)
            dr.rectangle([sx, sy, sx + 18, sy + 18], fill=(r, g, b, 255), outline=(90, 95, 110, 255))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path)


def search_refs(args: argparse.Namespace) -> List[Dict[str, Any]]:
    conn = sqlite3.connect(str(args.db))
    wheres = ["tc.estimated_quality IN ('high', 'standard')"]
    params: List[Any] = []

    if args.split != "all":
        wheres.append("ds.split = ?")
        params.append(args.split)
    if args.purpose:
        wheres.append("tc.purpose = ?")
        params.append(args.purpose)
    if args.material:
        wheres.append("tc.material = ?")
        params.append(args.material)
    if args.object_type:
        wheres.append("tc.object_type = ?")
        params.append(args.object_type)
    if args.direction:
        wheres.append("tc.art_direction = ?")
        params.append(args.direction)
    if args.source:
        wheres.append("tc.source_group = ?")
        params.append(args.source)
    if args.res:
        wheres.append("tc.resolution_tier = ?")
        params.append(args.res)
    if args.name:
        wheres.append("t.asset_name LIKE ?")
        params.append(f"%{args.name}%")
    if args.max_colors is not None:
        wheres.append("tm.unique_colors <= ?")
        params.append(args.max_colors)
    if args.min_contrast is not None:
        wheres.append("tm.global_contrast >= ?")
        params.append(args.min_contrast)
    if args.min_tl_br is not None:
        wheres.append("tm.light_tl_br >= ?")
        params.append(args.min_tl_br)

    where_sql = " AND ".join(wheres)
    rows = conn.execute(
        f"""
        SELECT
            t.id, tc.source_group, t.namespace, t.asset_name, t.rel_path,
            t.frame_width, t.frame_height, t.dhash,
            tc.purpose, tc.object_type, tc.material, tc.art_direction, tc.family_key,
            tm.unique_colors, tm.global_contrast, ROUND(tm.orphan_ratio*100, 1), tm.light_tl_br,
            s.source_type, s.source_path
        FROM textures t
        JOIN sources s ON s.id = t.source_id
        JOIN texture_classification tc ON tc.texture_id = t.id
        JOIN dataset_splits ds ON ds.texture_id = t.id
        JOIN texture_metrics tm ON tm.texture_id = t.id
        WHERE {where_sql}
        ORDER BY (tm.global_contrast - tm.orphan_ratio * 140.0 - CASE WHEN tm.has_pure_black = 1 THEN 25 ELSE 0 END) DESC
        LIMIT 250
        """,
        params,
    ).fetchall()

    target_dhash: Optional[str] = None
    if args.similar_to:
        with Image.open(args.similar_to) as qim:
            target_dhash = compute_dhash(qim.convert("RGBA"))

    if target_dhash is not None:
        rows = sorted(rows, key=lambda r: hamming_hex(r[7], target_dhash))

    hits: List[Dict[str, Any]] = []
    seen_fam = set()
    for r in rows:
        fam = r[12]
        if fam in seen_fam:
            continue
        seen_fam.add(fam)
        im = load_texture_image(r[17], r[18], r[4], r[5], r[6])
        pal = extract_top_palette(im) if im is not None else []
        entry: Dict[str, Any] = {
            "id": r[0],
            "source_group": r[1],
            "namespace": r[2],
            "asset_name": r[3],
            "rel_path": r[4],
            "size": f"{r[5]}x{r[6]}",
            "purpose": r[8],
            "object_type": r[9],
            "material": r[10],
            "art_direction": r[11],
            "unique_colors": r[13],
            "global_contrast": r[14],
            "orphan_pct": r[15],
            "light_tl_br": r[16],
            "palette": pal,
            "_img": im,
        }
        if target_dhash is not None:
            entry["dhash_dist"] = hamming_hex(r[7], target_dhash)
        hits.append(entry)
        if len(hits) >= args.limit:
            break

    if args.sheet:
        render_ref_sheet(hits, args.sheet)

    conn.close()
    for h in hits:
        h.pop("_img", None)
    return hits


def main() -> int:
    parser = argparse.ArgumentParser(description="Search local indexed Minecraft texture references.")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    parser.add_argument("--split", choices=["research", "all"], default="research")
    parser.add_argument("--name", type=str, default=None)
    parser.add_argument("--purpose", type=str, default=None)
    parser.add_argument("--material", type=str, default=None)
    parser.add_argument("--object-type", type=str, default=None)
    parser.add_argument("--direction", type=str, default=None)
    parser.add_argument("--source", type=str, default=None)
    parser.add_argument("--res", type=str, default="16x16")
    parser.add_argument("--max-colors", type=int, default=16)
    parser.add_argument("--min-contrast", type=float, default=None)
    parser.add_argument("--min-tl-br", type=float, default=None)
    parser.add_argument("--similar-to", type=Path, default=None)
    parser.add_argument("--limit", type=int, default=6)
    parser.add_argument("--sheet", type=Path, default=None, help="Optional output PNG contact sheet of hits.")
    args = parser.parse_args()

    hits = search_refs(args)
    print(json.dumps(hits, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

