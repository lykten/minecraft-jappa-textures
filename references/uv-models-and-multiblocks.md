# 3D JSON Models, UV Atlases & Multiblock / CTM Architecture

Empirical findings from analyzing **2,215** real `(3D JSON model ↔ UV texture)` pairs (`elements >= 2`) and visually dissecting **33 JSON UV-island overlay sheets** (`16×16`, `32×32`, `64×64`) + **24 Multiblock/CTM `32×32` 2×2 atlases** across `Create`, `AE2`, `Ad Astra`, `Ars Nouveau`, `GregTechCEu Modern`, `GregTech Refreshed`, `Mekanism`, `Thaum Pack`, `Modernity Adjunct`, and `Alex's Mobs`.

---

## 1. The Golden Law of 3D Model UVs: Strict `1.00×` Texel Parity

Measured across **2,215** paired models in `research`:

| UV Atlas Size | Pairs | Median Texel Density | Median UV Island Reuse | Median Atlas Coverage | Best Use Case |
|---|---:|---:|---:|---:|---|
| `16×16` | 1,844 | **1.00 px / (1/16 blk)** | **63.1%** | 56.2% | Simple 3D blocks (2–7 cuboids): lanterns, cranks, fixtures, pipes |
| `32×32` | 199 | **1.00 px / (1/16 blk)** | **57.1%** | 51.4% | Medium machinery & props (6–18 cuboids): pedestals, generators, handheld 3D gadgets |
| `64×64` | 170 | **1.00 px / (1/16 blk)** | **37.4%** | 29.5% | Complex machinery & multi-part blocks (15–30+ cuboids): `AE2` inscriber/charger, `Ad Astra` NASA workbench, `Ars` statues |

**Core Rule:** A `32×32` or `64×64` 3D model UV atlas **never** means higher pixel density. Every face keeps **exact `1.00 px = 1/16 block`** parity with vanilla cubes; the larger canvas simply holds more cuboid faces without stretching or shrinking texels.

---

## 2. Two Proven UV-Packing Architectures

### A. Modular Per-Face Reuse (`48%–82%` reuse — Tech, Machinery, Architecture)
Exemplars: `Ad Astra nasa_workbench` (`82%`), `Ad Astra oxygen_distributor` (`78%`), `Thaum Pack void_siphon` (`74%`), `AE2 charger/inscriber` (`47%–48%`).
- **Share symmetrical faces:** All 4 vertical sides of a symmetrical pillar, tank, or leg point to **one** cleanly shaded UV rectangle.
- **Bake vertical light falloff on side islands:** Every vertical face island gets a `1 px` bright top bevel, clean midtone body, and `1–2 px` darker base rim so the 3D geometry has depth even under flat smooth-lighting.
- **Bake Contact Shadows (AO) on `up` faces:** Wherever a narrower upper cuboid sits on a wider lower base, paint a `1 px` darker recessed shadow footprint directly onto the lower base's `up` UV island.
- **Dedicated accent sub-tiles:** Give glowing cores, gauges, vents, and bolts compact `4×4`–`8×8` sub-tiles surrounded by a `1 px` dark recessed AO frame.

### B. Contiguous Box-UV Unfold (`0%–35%` reuse — Organic, Props, Statues, 3D Weapons)
Exemplars: `Alex's Mobs blood_sprayer`, `Ars Nouveau starbuncle_plush`, `Ars Nouveau drygmy_stone`.
- Unfold each cuboid into a classic contiguous Box-UV cross (`U/D/N/S/E/W`) so organic shading, gradients, and stripes wrap seamlessly across edges.

### Zero-Soup Law for Small 3D UV Islands (CRITICAL)
- Because Minecraft's 3D engine already applies directional face shading (`up=1.0`, `south=0.86`, `east=0.70`), **never pack noisy alternating/checkerboard pixels onto narrow 2–6 px UV islands** (collars, rings, pipes, small glass chambers) — in 3D it multiplies into unreadable pixel-soup!
- Use **smooth 2–3 tone horizontal/vertical bands** on narrow trims (`2 px` tall brass ring = 1 clean lit top row + 1 clean shaded bottom row) and **clear structural zones** on small glass chambers (dark empty air pocket + crisp liquid meniscus + 1 diagonal white specular streak).

### Edge Continuity Law (`up ↔ side` 3D Face Harmony — CRITICAL!)
- When two faces of a 3D cuboid meet at a 90° edge (especially `up` meeting `south`/`east` on pedestals, brass caps, and small crystal finials), **boundary pixels on both faces MUST harmonize within ±1 value step** — never place a dark shadow corner pixel on `up` directly touching a bright highlight pixel on `side`!
- Remember Minecraft already darkens `south` (`0.86×`) and `east` (`0.70×`) relative to `up` (`1.00×`), so matching the base tone across the shared edge automatically produces a crisp, natural 3D bevel without ugly seam breaks.
- For **3×3 tileable decorative blocks**, keep corner brackets/accents **geometrically symmetric across all 4 corners** so 4-block intersections form clean uniform clasps instead of lopsided/crooked seams.

### Technical Hygiene for JSON Models + UV PNGs
- Declare `"texture_size": [W, H]` in the JSON model (`[32, 32]` or `[64, 64]`).
- Place all UV island boundaries on **exact integer pixel coordinates** (in Minecraft JSON `0..16` UV space: `u = px * 16 / W`, `v = py * 16 / H`).
- Keep unused atlas space **transparent (`alpha = 0`)** so islands stay visually legible during editing and never bleed.

---

## 3. Multiblock & Connected-Texture (CTM) `32×32` 2×2 Atlas Layout

When designing a **multiblock casing** (e.g., `GregTechCEu`, `Create`, `Modernity Adjunct`, `Thaum Pack`, `Mekanism`), a `32×32` PNG is divided into **four `16×16` quadrants** representing the 4 CTM connection states (Compact CTM / Fusion format):

| Quadrant (pixel coords) | Role in Multiblock Wall | Visual & Shading Rules |
|---|---|---|
| **Top-Left (`0..15, 0..15`)** | **Interior / Seamless Center** | **Zero outer border!** Calm, seamless tiling interior (`ctr=65–95`) that fills the middle of 3×3 or 5×5 multiblock faces without repeating gridlines |
| **Top-Right (`16..31, 0..15`)** | **Vertical Edge / Column** | Outer beveled border on **left & right**, open/seamless top & bottom |
| **Bottom-Left (`0..15, 16..31`)** | **Horizontal Edge / Beam** | Outer beveled border on **top & bottom**, open/seamless left & right |
| **Bottom-Right (`16..31, 16..31`)** | **Corner / Frame Intersection** | Full 4-corner outer bevels, rivets, or trim brackets (`1 px` highlight on top-left inner bevel, `1 px` dark shadow on bottom-right outer edge) |

**Alternative — 2×2 Repeating Macro-Tile (`Mekanism` induction cells, `Create` cut layers):**
- All four `16×16` quadrants form one continuous `32×32` seamless pattern spanning 2×2 blocks to eliminate visible 16×16 tiling repetition on large walls.

### Multiblock Cohesion Rule
- Keep the **outer frame bevels** consistent in width (`1–2 px`) and value (`+15..+25` top-left catch-light, `-25..-35` bottom-right shadow) across all 4 quadrants so corners, edges, and centers snap together with **zero seam breaks**.
- Pair multiblock casings with a dedicated **Controller / Front face (`16×16`)** that uses higher contrast (`ctr=120–145`) and a recessed screen/core (`1 px` dark AO pocket) so the player immediately spots the machine's interactive front on a large multiblock wall.
