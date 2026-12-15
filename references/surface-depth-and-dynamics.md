# Surface Depth, Material Dynamics & Exact Book Coordinates

Empirical pixel-level laws distilled from 12×–16× coordinate dissections (`DD01`–`DD04`) solving the **Pendulum Trap** (swinging between noisy pixel-soup and flat plastic fills).

---

## 1. The Anti-Plastic Law: Horizontal Cylindrical Sheen Sweep on Narrow 3D UV Trims

Observed on `Malum spirit_catalyzer` (`11×3`, `dL=15.4`), `Create bracket` (`5×5`, `dL=27.5`), and `AE2 network_tool` (`7×4`, `dL=11.4`):

- **NEVER** paint a narrow `2–4 px` 3D trim as a flat single-color strip (`eddddddddc`) — it looks like flat LEGO plastic.
- **NEVER** alternate high-contrast pixels (`decdeddecb`) — it looks like noisy pixel-soup.
- **DO paint a smooth horizontal metallic sheen wave + 1-step vertical falloff:**
  - Across width (e.g., `10–11 px`): `mid-lit → bright glint (2 px) → smooth mid → darker trough (2 px) → secondary bounce sheen (2 px) → dark corner shadow`.
  - Across height (`2–3 px`): top row 1 step lighter, bottom row 1 step darker.
  - Target local luminance step `dL ≈ 11–18` (smooth, gleaming, zero static).

---

## 2. Living Metal & Stone Panels: Macro-Breakup + Gradient Bevels

Observed on `Create brass_block` (`c=13`, `dL=24.9`), `Create asurine_cut_polished` (`c=11`, `dL=12.1`), `Galosphere polished_pink_salt` (`c=8`, `dL=14.1`), and `Ad Astra steel_factory_block` (`c=10`, `dL=14.5`):

1. **Gradient Bevels (Never Flat Frames):** Even `1 px` outer frames and `1 px` inner bevels shift in brightness from **top-left (brightest)** to **bottom-right (darkest)** with subtle 2–4 px tonal clusters along each edge.
2. **Macro-Breakup on Large Centers (`12×12` / `14×14` / CTM `TL`):** Break up flat metal/stone centers using **2–4 large diagonal sheen bands or organic cloud-like clusters (`3–6 px` wide)** with gentle `ΔV = 8–15%` transitions (`dL = 12–25`). This gives living material depth without zebra striping or noise.
3. **Recessed-Frame vs Raised-Center Hierarchy:** Deep mechanical blocks (`Ad Astra`, `Create`) pair a **dark recessed outer frame + 2×2 recessed corner bolts** with a **brighter raised center panel** carrying directional brushed sheen bars.
4. **Luminous 3D Glass / Arcane Chambers (`Ars Nouveau alchemical_sourcelink` `10×6`):** Split wide chambers with a **dark vertical structural strut** and shade each glass pane with a **smooth diagonal gradient** (bright pale-ivory top-left corner → saturated midtone → deep cool base), never flat single-color fills.

---

## 3. Exact 0..15 Coordinate Blueprint for Minecraft Books (7/7 Iconic Books Verified)

Measured at 15× with explicit `0..F` coordinate rulers across `Vanilla book`, `Vanilla writable_book`, `Supplementaries tattered_book`, `Alex's Caves cave_book`, `Ars Nouveau caster_tome`, `Ars Nouveau annotated_codex`, and `BetterEnd guidebook`:

- **Why naive isometric books fail:** Drawing a tilted sharp-cornered square diamond with pages on the outside edge reads as a **cake slice / burger / stone tile**, NOT a book.
- **Exact Canonical Silhouette (`x = 0..15`, `y = 1..14`):**
  - **Top peak:** `x = 8..10, y = 1`
  - **Left vertical spine wall:** `x = 0, y = 5..9` (**5 px tall vertical edge!**)
  - **Right vertical outer edge:** `x = 15, y = 6..9` (**4 px tall vertical edge!**)
  - **Front corner of top cover:** `x = 5..7, y = 10`
  - **Sandwiched Bright Pages Ribbon (`2 px` thick, tucked *INSIDE* overhanging covers!):**
    - Left side: `(2,7) → (3,8) → (4,9) → (5,10)`
    - Flat curved front base: `x = 5..8, y = 11..12`
    - Right side: `(9,10) → (11,9) → (13,8) → (14,7)`
    - Uses 2–3 ivory/cream tones (`V = 75–98%`) with darker inner shadow right under the top cover overhang.
  - **Thick Dark Bottom Cover (`2 px` thick cradle underneath pages!):**
    - Wraps under the entire page ribbon from `(1,9) → (4,12) → (5..8,13..14) → (11,12) → (14,10)`.
  - **Cover Texture (`dL = 33–50`):** Never flat! Add subtle 2–3 tone leather/cloth shading across the top cover + spine ribs, diagonal strap, or emblem.
