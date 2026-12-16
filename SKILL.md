---
name: minecraft-jappa-textures
description: >-
  Draw authentic modern modded (Vanilla+, JAPPA+, Industrial, Tech, Magic,
  Nature, Food) Minecraft pixel-art textures: 16x16 items, seamless/framed
  16x16 blocks, and Box-UV mob textures, backed by empirical analysis of
  53,237 indexed mod textures, local reference search, 3D/tiling/inventory
  previews, and style auditing. Use when the user asks to draw, design,
  modernize, critique, or fix Minecraft textures or resource-pack/mod assets.
---

# Minecraft Texture Artist — Modern Modded JAPPA+ (v2)

Grounded in quantitative + visual pixel-anatomy analysis of **53,237 indexed textures** across 34 modern Minecraft mods & resource packs (`Create`, `Supplementaries`, `Malum`, `GregTechCEu Modern`, `GregTech Refreshed`, `Farmer's Delight`, `AE2`, `Oritech`, `Ad Astra`, `Oreganized`, `Quark`, `Team Abnormals`, `Modernity`, `Modernity Adjunct`, `Vanilla`, etc.), validated on an independent family-split `holdout` set.

## Reference Routing (Progressive Disclosure — load only what you need)

- **User-Calibrated Gold Standard (`#02` & `#06` 10/10 North Star — read FIRST for default taste!):** [user-taste-calibration.md](./references/user-taste-calibration.md)
- **HSV Domain Physics (Wood/Foliage/Stone/Food), `3×3` Modular Rhythms & 3D UV Relief (Waves 6–7):** [hsv-domains-and-3d-relief.md](./references/hsv-domains-and-3d-relief.md)
- **16×16 Form, Silhouette & 3/4 Perspective Blueprints (`0..F` Coordinates — Wave 10):** [form-and-silhouette-blueprints.md](./references/form-and-silhouette-blueprints.md)
- **Multi-Face Blocks (`Top/Side/Front`), Animations, 16×16 Micro-Composition & 12-Color Mob Box-UVs:** [multiface-anim-mobs-craft.md](./references/multiface-anim-mobs-craft.md)
- **Craft Nuances — Color Ramp Rhythm, S-Curve, Diagonal AA & Sel-Out (441 fresh assets + 50 full-ramp 12× masters):** [craft-nuances-ramps-and-selout.md](./references/craft-nuances-ramps-and-selout.md)
- **Large-Scale Statistical Correlations, `MCR` Spectrum & Family Invariants (40,067 textures):** [statistical-correlations-40k.md](./references/statistical-correlations-40k.md)
- **Surface Depth, Material Dynamics & Exact 0..15 Book Coordinates (Anti-Plastic & Anti-Soup):** [surface-depth-and-dynamics.md](./references/surface-depth-and-dynamics.md)
- **3D JSON Models, UV Atlases (16×/32×/64×) & Multiblock / CTM 2×2 Architecture (2,215 paired models):** [uv-models-and-multiblocks.md](./references/uv-models-and-multiblocks.md)
- **JSON-aware 32×32 taxonomy, Good-vs-Weak quality filter, 16×16 Book blueprint & Mod signatures:** [json-32x-and-quality-filter.md](./references/json-32x-and-quality-filter.md)
- **Micro-shading & exact HSV material physics (3,050+ textures & 315 pixel-grid masters):** [micro-shading-physics.md](./references/micro-shading-physics.md)
- **AAA modded craft secrets:** [master-craft-secrets.md](./references/master-craft-secrets.md)
- **32×32, Mob Box-UVs, Animations & specialized 16×16 (books, rings, bows, lamps, glow):** [frontier-32px-mobs-anim.md](./references/frontier-32px-mobs-anim.md)
- **Category silhouette, outline & shading recipes (500-texture visual study):** [category-anatomy-500.md](./references/category-anatomy-500.md)
- **Pixel-level craft & anti-programmer-art laws:** [pixel-craft-laws.md](./references/pixel-craft-laws.md)
- **Empirical rules H1–H6 (measured ranges & holdout validation):** [empirical-rules.md](./references/empirical-rules.md)
- **10 Art Directions (targets & exemplar mods):** [art-directions-guide.md](./references/art-directions-guide.md)
- **Materials & palettes:** [materials-guide.md](./references/materials-guide.md), [color-theory-and-palettes.md](./references/color-theory-and-palettes.md)
- **Asset types (items, blocks, mobs) & modded tech styles:** [asset-types.md](./references/asset-types.md), [modded-tech-styles.md](./references/modded-tech-styles.md)
- **History & updates:** [CHANGELOG.md](./CHANGELOG.md)

## Core Craft Laws (Always Enforce)

0. **Default Aesthetic Profile (unless user requests otherwise):**
   - **Outlines:** Soft, light, color-integrated `Sel-Out` (`Create goggles` / sky-blue glass rim style — never heavy black borders).
   - **Palette Temperament:** Grounded, cohesive, restrained base (`Create` / `GregTech Refreshed` / `Supplementaries`), using vivid/neon colors strictly as well-matched focal accents (cores, runes, potions, magic energy).
   - **Adaptive Palette Size:** Clean & compact (`8–15` colors) by default; expand cleanly to `16–28` colors only when genuine multi-material complexity requires it.
1. **Compact, deliberate palette (H1):** Target **7–12 effective colors** on simple 16×16 (`< 35%` single-pixel orphans). Never use pure `#000000`; reserve `#FFFFFF` for 1–2 px glints.
2. **Block vs Item contrast split (H2):**
   - **Items:** High contrast (`125–160`), dark color-integrated outline (`+40..+65` darker than interior, lightened 1 step on top-left), clear top-left light (`TL−BR +12..+22`), compact detail-driven footprint (`7–13 px` for gems/food/small items).
   - **Blocks:** Calm contrast (`75–110`, except machine fronts `~120–135`), soft light (`TL−BR +2..+8`), invisible wrap seams on tiling blocks.
3. **Block face hierarchy (H3):** `front` (highest contrast/details) > `side` (vertical light falloff) > `top` (bright, calmer) > `bottom` (calmest/darkest).
4. **No programmer-art / sterile gradients:**
   - **Tech/Industrial casings:** No flat CSS-box borders! Use horizontal rolled-plate seam channels, brushed directional sheen, corner rivets (1 px highlight + 1 px shadow), and a `1 px` dark contact-shadow recess (`AO`) around screens/cores.
   - **Crystals & Magic items:** No concentric rainbow bands! Use 1 bold luminous angular plane (3–4 px wide) + sharp facet drop into cool shadow + 2 px bounce-light rim + soft color-integrated outline.
   - **Stone/Wood/Bricks:** Never copy-paste identical linear gradients across bricks. Give every brick unique horizontal grain clusters, use **2-tone mortar** (darker under overhangs, softer on vertical joints), and add `1 px` contact shadow beneath overhanging moss/vines.
5. **Never trust metrics alone:** Automated audit warnings are heuristics; **visual inspection at 1×, 3×3 tiling, and 3D cube** is mandatory before delivery.

## Workflow

### 1. Pull Targeted References (Local Indexed Search)
Never guess a style from memory when the local `research` index is available. Pull 3–4 clean references + contact sheet:
```powershell
python "<skill-dir>/scripts/ref_search.py" --purpose block --material stone --name brick --max-colors 12 --limit 4 --sheet refs.png
```
`read_file` `refs.png` to study exact cluster shapes, bevels, mortar tones, and palette spacing (never copy silhouettes).

### 2. Plan & Palette
Pick asset type, art direction, material, footprint, and build a hue-shifted ramp (`shadow` = cooler + more saturated; `highlight` = warmer + less saturated):
```powershell
python "<skill-dir>/scripts/mc_tex.py" ramp --hex "#2FB06A" --steps 6
```

### 3. Author Grid Spec (JSON) & Render + Audit
Write the JSON spec (`name`, `type`, `palette`, `grid`, optional `framed: true`, `top_grid`, `boxes`) and render:
```powershell
python "<skill-dir>/scripts/mc_tex.py" render spec.json --out tex.png --preview tex_preview.png
```

### 4. Visual Critique & Iteration (Mandatory)
`read_file` `tex_preview.png` and check honestly:
- Does it look like a **real modern mod artist** drew it, or like a sterile procedural box/gradient?
- Reads instantly at 1×? Distinct silhouette? No pillow-shading, no copy-paste bricks, no polka-dot tiling?
- Fix flaws in `v2` (and `v3` if needed) until it passes visual inspection, then deliver exact RGBA PNGs.
