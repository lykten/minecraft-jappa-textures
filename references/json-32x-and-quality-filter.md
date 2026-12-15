# JSON-Aware 32×32 Taxonomy, Quality Filtering & Isometric Book Blueprint

Empirical findings from auditing **2,167** non-utility `32×32` textures against **50,905** JSON models (`research` split), side-by-side **Good vs Weak** quality contrast on the uncurated dataset, **12× pixel-grid Book/Tome anatomy**, and **5 Mod Craft Signatures**.

---

## 1. The 32×32 Reality Check (Always Check JSON Models First!)

Out of **2,167** `32×32` textures in the `research` split, **98.6% are NOT 2D HD sprites**:

| Structural Role (via JSON + `.mcmeta`) | Count | Share | What it actually is |
|---|---:|---:|---|
| Custom 3D parent models (`OTHER_MODEL_32x`) | 720 | 33.2% | Shelves, signs, flags, toolboxes, packages, in-hand spears |
| Entity / Armor / BlockEntity Box-UV | 513 | 23.7% | Rendered by code / GeckoLib / BER |
| Multiblock / CTM tile atlases | 366 | 16.9% | 2×2 connected textures (`GregTechCEu`, `Create`, `IndustrialUpgrade`) |
| Explicit 3D JSON model UV (`elements > 0`, `texture_size: [32,32]`) | 254 | 11.7% | `AE2`, `Ars Nouveau`, `Ad Astra`, `Malum`, `Oritech`, `Mekanism` |
| Unbound BlockEntity / override renders | 284 | 13.2% | Dynamic/code-bound renders |
| **True 2D `32×32` items (`item/generated` / `handheld`)** | **17** | **0.8%** | Only **3** (`Malum *_huge` scythes via `malum:item/handheld_large`) are clean JAPPA pixel art (`13–16` colors); others are wing sprites or legacy `300+`-color blurry renders |
| True 2D `32×32` blocks (`block/cube*`) | 13 | 0.6% | Rare 32× tileable blocks |

### Actionable Rules
1. **Never sample a `32×32` PNG as a 2D HD reference** without verifying its JSON model has `parent: item/generated` or `item/handheld*` and `elements_count == 0`.
2. **Even for `16×16` blocks**, watch for partial transparent quadrants — they are UV fragments for custom JSON `elements`, not tileable cube faces.
3. **When drawing a true `32×32` oversized weapon** (`handheld_large` style): keep the **same 12–18 color disciplined palette and pixel-cluster economy** as 16×16 so pixel density matches in-hand. Never use blurry 300-color gradients.

---

## 2. Dataset Quality Filter: Good vs Weak (Nuanced, Visual-First)

Uncurated mod datasets mix masterworks, painterly soft-shaded textures, and genuinely weak assets. **Never reject a texture solely for high raw `unique_colors` or `orphan_ratio`!** Artists using Multiply/Overlay lighting layers or subtle ±2–5 RGB painterly jitter (`BetterEnd spawn_egg`, `Blood Magic upgradetome`) often have `c=110–170` and `o=0.95+` while still having **good silhouette, clear volume (`ctr=130–140`), and readable lighting (`bias > +8`)**.

True **Red Flags** of weak textures (what NOT to imitate) are **visual/structural**, not raw color-count artifacts:

1. **Flat / Washed-Out Depth:** `global_contrast < 50` on solid blocks/items (`betterend:quartz_lantern` `ctr=16`, `gregtechceu:metalsheet` `ctr=17`, `betterend:chorus_nylium` `ctr=24`) — reads as flat wallpaper or muddy fog with no form.
2. **Unshaded Wire / Muddy Greyscale Pillow-Shading:** No directional lighting (`bias ≈ 0` or inverted) + neutral-grey radial gradients without hue-shift (`botania:red_string`, legacy programmer-art blobs).
3. **Weak Form + Muddy Palette Together:** Even when silhouette/form is decent (like `upgradetome`), desaturated/muddy midtones without crisp hue-shifted highlights weaken the final read — fix the palette while keeping the strong silhouette!
4. **UV Fragments Masquerading as Blocks:** 16×16 or 32×32 block PNGs with empty transparent corners/quadrants (parts of custom 3D JSON `elements`, not tileable cube faces).

Prefer references matching these **4 High-Craft Hallmarks**:
- `12–28` disciplined colors, `global_contrast` `110–200`, `orphan_ratio < 0.25`.
- **2–3 contrasting materials** inside one 16×16 sprite (e.g., brass + glass + steel, or dark leather + cream pages + gold clasp).
- Clear **TL→BR light direction** (`light_tl_br > +10`) with specular pinned to the top-left curve.
- Clean 2–6 px structural planes with intentional 1 px accents only for speculars, rivets, and clasps.

---

## 3. Exact 16×16 Isometric Book / Tome / Grimoire Blueprint

Verified at 12× pixel-grid across `Vanilla book`, `Alex's Caves cave_book`, `Ars Nouveau caster_tome`, `Botania lexicon_elven`, `BetterEnd guidebook`, and `Supplementaries tattered_book`:

- **Bounding Box:** Full width **`x = 0..15`**, height **`y = 1..14`** (`16×14` or `16×15`). Never shrink a book into a small 10×10 central diamond!
- **Top Cover (tilted isometric parallelogram):**
  - Top corner: `(9..10, 1)` *(shifted right of center!)*
  - Left corner: `(0..1, 7..8)`
  - Right corner: `(14..15, 6..7)`
  - Front-bottom corner: `(6..7, 10..11)`
- **Strict Parallel Isometric Edges Law (CRITICAL — prevents "burger/pastry" rounding!):**
  - Opposite edges of the top cover **MUST be strictly parallel straight pixel staircases** (`2:1` slope on spine & bottom-right edge; `1:1` slope on top-right & bottom-left edge) with **4 sharp corners** — never round the front corner or bulge the pages downward!
  - Top-left spine (`2:1`): `(1,6)→(3,5)→(5,4)→(7,3)→(9,2)→(10,1)`
  - Top-right edge (`1:1`): `(10,1)→(11,2)→(12,3)→(13,4)→(14,5)→(15,6)`
  - Bottom-right cover (`2:1`): `(6,11)→(8,10)→(10,9)→(12,8)→(14,7)→(15,6)`
  - Bottom-left cover (`1:1`): `(1,6)→(2,7)→(3,8)→(4,9)→(5,10)→(6,11)`
- **Pages V-Wedge (the #1 instant readability cue):**
  - Sits *strictly parallel* 2 px beneath the bottom-left (shadowed cream) and bottom-right (bright cream `V=88–98%`) cover edges, meeting at a sharp V-tip at `(6..7, 12)`.
- **Bottom Cover Lip:** `1 px` dark outline strictly *underneath* the pages along `(1, 11) → (6, 14) → (14, 9)` to sell 3D sandwich thickness.
- **Details:** Spine ridge, gold corner clasps, diagonal strap, or hanging bookmark (`x=10..11, y=7..13`) layer *over* this exact silhouette without breaking the V-wedge of bright pages.

---

## 4. Mod Craft Signatures (Universal vs Mod-Specific)

| Mod | Palette & Contrast Signature | Typical Colors | Best Used For |
|---|---|---:|---|
| **Malum** | High-drama occult (`ctr=178–203`), deep violet-indigo shadows (`H265–285°`) vs electric magenta/amber/soul-cyan glows | 13–21 | Dark magic, runes, scythes, soul artifacts |
| **Create** | Warm brass (`H35–48°`) + cool brushed steel/andesite, crisp bevels & glass domes | 12–18 | Steampunk machinery, casings, mechanical items |
| **Farmer's Delight** | Warm rustic browns + appetizing saturated highlights, crimson-umber shadows | 15–22 | Gourmet food, wood cabinets, cozy kitchenware |
| **Supplementaries** | Classic Vanilla+ silhouette clarity, warm ochre-brass + muted natural tones | 12–28 | Decorative blocks, functional Vanilla+ props |
| **Ars Nouveau** | Royal amethyst + gold filigree + crisp pale parchment/marble | 12–25 | High-fantasy arcane blocks, flasks, charms |
