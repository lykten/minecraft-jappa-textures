# Changelog — `minecraft-jappa-textures`

## v3.15.0 (2026-12-16)
- **Approved `exp014` 3D Model Trio Added (`examples/` & `README.md`):**
  - `arcane_pedestal` (`v5`, `32×32` `1.00×` UV, `9` cuboids w/ `45°` rotated crystal): noble lilac→indigo stone (`H285°→H222°`), pastel gold (`H52°→H12°`), faceted aqua-sapphire crystal (`H168°→H236°`).
  - `brass_lantern` (`v5`, `32×32` `1.00×` UV, `10` cuboids) & `alchemical_alembic` (`v5`, `64×64` `1.00×` UV, `7` cuboids): smooth 1-step sky-cobalt steel seams (`H230°→H204°`), warm honey-gold pastel metallic brass, and `64°` Hue-shifted emerald elixir (`H216°→H152°`).
- **Anti-Linear-Gradient, 3D-Safe Chroma & Programmatic HSV Laws (`references/user-taste-calibration.md`):** Codified mandatory programmatic per-step Hue-shifting (`colorsys.hsv_to_rgb`), `S ≥ 20–26%` highlight chroma on 3D side faces (preventing dead grey under `0.74×` shading), faceted crystal shading over diagonal linear gradients, and structured relief without flattening (`v5` vs `v6`/`v7`).

## v3.14.0 (2026-12-16)
- **Wave 12 Deep Study Integrated (`references/hsv-domains-and-3d-relief.md`):** Analyzed **476 `research` assets** + **24 `12×` masters** + **7 rotation-aware 3D prop models** (`W12_01..W12_03`) across Doors/Trapdoors/Grates (`n=226`), Lanterns/Chains/Pipes (`n=250`), and 3D Functional Props (`Create peculiar_bell`, `Create copper pipe`, `Supplementaries faucet`). Codified 6-color cylindrical pipe sheen, `4×4` open grate rhythms, `1 px` cutout bevel frames, and single-`16×16`-UV 10-cuboid prop packing.

## v3.13.0 (2026-12-16)
- **Wave 11 Deep Study Integrated (`references/form-and-silhouette-blueprints.md`):** Analyzed **36 `12×` coordinate-grid masters** (`W11_01..W11_03`) + **672 `research` assets** across Weapons/Tools (`n=250`), Magic Artifacts/Rings (`n=172`), and Carved/Gilded `3×3` Blocks (`n=250`). Added exact 3/4 ring blueprints, diagonal blade spine/crescent rules, 5% gilded-inlay masonry (`Ars Nouveau`), `70°` crimson-to-ivory thermal ramps (`Ad Astra`), and cross-tile diamond lattice glass (`Quark`).

## v3.12.0 (2026-12-16)
- **Wave 10 16×16 Form & Silhouette Blueprints (`references/form-and-silhouette-blueprints.md`):** Analyzed **36 `0..F` coordinate-grid masters** (`W10_01..W10_03`) + **800 `research` items** (`bbox_med = 14×14`, `fill = 46.1%`). Codified light top-left outlines (never choking small items in dark borders), monotonic pixel curves, strict `2:1` isometric stairs, and exact multi-part silhouette ratios for pastries/pies/bowls, bottles/flasks, and 3/4 tech modules.

## v3.11.0 (2026-12-16)
- **Approved `exp011` Multi-Face & Animated Block Showcase (`examples/` & `README.md`):**
  - `aetherial_kiln` (`v3` `Top/Side/Front/Front_On` + 3D preview): 100% shared palette, aligned Y-strata brass cap, evenly-stepped chromatic midtones (`V38%→98%` steel, `V56%→100%` brass), and `1 px` warm bezel glow spill.
  - `runic_prism_relay` (`v2` `16×128` 8-frame `.png.mcmeta` + live 3D block `.gif`): exact 16×16 symmetry, jewel-cut cyan prism core, `5.5%` surgical pixel delta/frame.
- **Midtone Depth Law (`references/hsv-domains-and-3d-relief.md`):** Recorded user calibration rule — never slam only the darkest shadow tone toward black/mud to add depth; instead lift/keep the shadow floor clean and evenly lower/enrich intermediate midtones along a smooth Hue-shifted V/S curve.

## v3.10.0 (2026-12-16)
- **Wave 9 Deep Study Integrated (`references/multiface-anim-mobs-craft.md`):** Analyzed **109 complete `Top/Side/Front` multi-face sets** (70% median cross-face palette sharing + seamless Y-strata & corner cap wrap), **667 `Off ↔ On` emissive/active glow pairs** (17.2% median glow budget, `V85=89%`, `S=60%`, `1 px` adjacent bevel light spill), and **181 wearable `64×32` 3D armor layers** (median `9` colors, `15–20` ornate, low-noise `MCR 0.10–0.20`).

## v3.9.0 (2026-12-16)
- **Waves 6–8 Deep Studies Integrated:**
  - `references/hsv-domains-and-3d-relief.md`: Empirical HSV ramp laws across **1,265 `research` textures** (Wood `V≤58% / 5°`, Foliage `V≥40% / 10.5°`, Stone/Ore `S≈28%` host + saturated veins, Food `S 71%→39.5%`), 72 pixel-grid `12×` masters, `3×3` modular grid rhythms (`2/4/8 px`), and 22 rotation-aware 3D JSON+UV models.
  - `references/multiface-anim-mobs-craft.md`: Wave 8 quantitative verification across **400 Mob Box-UV skins** (median `19` colors, low `MCR 0.06–0.15` to prevent 3D motion shimmer), **295 `.mcmeta` animations** (median `8` frames, surgical `5.1%` pixel delta/frame, `43.4%` interpolated), and user-corrected `W8_03` calibration (modern 1.20+ `Create` / `Actually Additions Modern` JAPPA+ shading beats older 1.12-era `Modernity` flat/recolor textures; never equate raw low color count with better shading).

## v3.8.0 (2026-12-16)
- **Approved `exp010` Showcase Set Added (`examples/` & `README.md`):** Added 4 newly user-approved original showcase assets with crisp upscaled & `3×3`/3D previews:
  - `froststeel_halberd.png` (`16×16` chromatic Hue-shifted weapon)
  - `starlight_ward_chestplate.png` (`16×16` sculpted ornate armor)
  - `pastel_travertine_bricks.png` (`16×16` seamless `3×3` stone masonry with per-brick value variation, broken bevels, veins & 2-tone mortar)
  - `steam_extractor` (`v5` 6-cuboid asymmetric 3D JSON model + `64×64` `1.00×` UV + isometric render)
- **3D Architectural Relief & Pure Material Harmony (`references/user-taste-calibration.md`):** Documented the `exp010` v2–v5 verified lessons: machined `2 px` cooling ribs, 3-step recessed bezels, 3D-shaded louver slats, modular bolted deck plates, lifted Hue-shifted recesses (`#334570` / `#9E4F32`), and avoiding clashing cross-material straps on cohesive brass/steel volumes.

## v3.7.0 (2026-12-16)
- **Q03 Calibration Integrated (41 User-Rated Textures Total in `references/user-taste-calibration.md`):** Completed the 13-category 10/10 North Star benchmark — adding `Ad Astra water_pump` (asymmetric 5-cuboid 3D JSON + `64×64` UV model benchmark), `Thaum Pack paving_stone_barrier` (`3×3` CTM multiblock benchmark), `AE2 nether_quartz_axe` (weapons/tools), `Malum malignant_stronghold_chestplate`, `Create netherite_diving_helmet`, `Alex's Mobs roadrunner_boots`, and `Ars Nouveau ring_of_lesser_discount`.

## v3.6.0 (2026-12-16)
- **Wave 5 Mega-Deep Study (+554 fresh unseen assets; cumulative ~4,720+ visually studied textures & 487+ pixel-grid masters):** Visually studied 507 fresh textures across pastel/noble blocks, isometric tech tablets/cores, clean organic/food, machines, Hue-shifted weapons/armor, and flora (`W01`–`W06`), plus 47 new 12× full-ramp / `3×3` masters (`WA01`–`WA04`).
- **Added Wave 5 Craft Laws (`references/craft-nuances-ramps-and-selout.md`):** Asymmetric pastel brick breakup (`7+9`/`6+10` + soft mortar), isometric flat-with-thickness tech cards (`2 px` darkened underside lip + aligned diagonal pins), cool-lavender ceramic bowls to make warm food pop, and chromatic blade shadows (`|ΔH| = 33°–46°`).

## v3.5.0 (2026-12-16)
- **Q02 Calibration Integrated (27 User-Rated Textures Total in `references/user-taste-calibration.md`):** Expanded the 10/10 North Star table across all 7 major categories — adding `AE2 processing_pattern` (isometric flat object with thickness), `Create zinc_block` & `Ad Astra 3` (`3×3` metal blocks), `Galosphere pastel_pink_salt_bricks` (`3×3` pastel bricks), `Farmer's Delight noodle_soup` (complex 21-color food), and `Galosphere preserved_flesh` (pastel organic). Confirmed bans on muddy beige runes, neon-pink/clashing-red inserts, and heavy small-surface dithering.

## v3.4.0 (2026-12-16)
- **README Showcase Updated:** Added `Cryo Resonator Core`, `Chronicle of Frost`, and 3D `Aether Condenser` (`JSON + 32×32 UV + 3D render`) to the top of `README.md`.
- **`3×3` Seamless Metal & Hue-Shift Band Study (`DS01`–`DS02`, `Q02`):** Measured the **`|ΔH| = 24°–35°`** golden Hue-Shift band on 12 high-craft masters and documented `3×3` forged metal block architecture (`Create andesite_block / zinc_block`, `Ad Astra steel_block`) in `references/micro-shading-physics.md`.

## v3.3.0 (2026-12-16)
- **Approved Showcase Examples Added (`examples/`):** Added user-approved original 16×16 Gold Standard item (`cryo_resonator_core.png`) and 9-cuboid 3D JSON model + `32×32` `1.00×` UV atlas + isometric render (`aether_condenser.json`, `aether_condenser_uv.png`, `aether_condenser_3d_render.png`).
- **Brass vs Copper vs Olive Calibration (`references/micro-shading-physics.md`):** Locked in the exact user-verified Pastel Metallic Brass HSV ramp (`H50° → H43° → H35° → H25° → H14°`) preventing both muddy-olive (`H23°`) and red-copper (`H5°`) drift.

## v3.2.2 (2026-12-16)
- **Edge Continuity Law (`references/uv-models-and-multiblocks.md`):** Added mandatory `up ↔ side` 90° edge tone harmonization (±1 step max) for 3D model UV islands (pedestals, brass caps, crystal finials) and 4-corner geometric symmetry for 3×3 tileable decorative blocks, verified on `exp009` v4.

## v3.2.1 (2026-12-16)
- **User Calibration from `exp009` Practice Review (`references/user-taste-calibration.md`):**
  - Slightly more **pastel, refined** blue/copper tones (`S` 10–15% softer than primary brights).
  - Compact `6–8` color palettes accepted when tones are deep and intentional.
  - Strict **3×3 seamless edge discipline** on tileable blocks (no heavy dark perimeter frames that double into harsh gridlines; reserve bold frames for CTM 2×2).
  - **Two-layer depth in 3D glass/energy chambers** (deep interior + dithered/textured luminous core/bubbles + crisp surface specular — never plain linear gradients).

## v3.2.0 (2026-12-15)
- **15-Texture User Calibration (`references/user-taste-calibration.md`):** Locked in the user's 10/10 North Star standard from `Q01` (`#02 AE2 formation_core` `c=15 gC=177 MCR=0.27` & `#06 AE2 spatial_storage` `c=12 gC=158 MCR=0.25`): crisp 3D/isometric planes, clean cool-silver/warm-accent harmony, `12–16` clean colors, soft colored outlines, and explicit bans on muddy dull palettes, harsh cheap purple/neon overload, flat single-color blocks, and mechanical vanilla recolors.

## v3.1.0 (2026-12-15)
- **Grand Deep-Dive Study (+580 fresh unseen assets; cumulative ~4,170+ visually studied textures & 440+ pixel-grid masters):** Visually studied 520 fresh textures across all 8 domains (`G01`–`G08`) + 12 complete `Top/Side/Front` multi-face blocks (`GA02`), 12 animated strips (`GA03`), 24 exotic-material & micro-composition 12× masters (`GA04`–`GA05`), 8 Mob Box-UV skins (`GA06`), and built 15-item user calibration board (`Q01`).
- **New Reference (`references/multiface-anim-mobs-craft.md`):** Codified Shared Y-Strata Alignment for multi-face blocks, 4 canonical animation architectures, 3-Zone 16×16 micro-composition & hollow-cavity depth, and 12-color Mob Box-UV discipline (even at `128×128`).

## v3.0.1 (2026-12-15)
- **User Aesthetic Profile Locked into `SKILL.md`:** Set default profile to soft/light color-integrated `Sel-Out` outlines (`Create goggles` / glass rim style), grounded restrained base palettes with deliberate vivid/neon accents where justified, and clean compact palettes (`8–15` colors) that scale adaptively (`16–28`) for genuinely complex multi-material assets.

## v3.0.0 (2026-12-15)
- **Deep Craft Nuances Study (+441 fresh unseen assets; cumulative ~3,590+ visually studied textures & 408 12×–16× pixel-grid masters):** Visually studied 391 fresh textures across weapons/tools, armor/relics, food/potions/tech, and blocks (`N01`–`N04`), plus 50 new 12× masters with full sorted HSV color-ramp bars (`NA01`–`NA06`, `NA08`).
- **New Reference (`references/craft-nuances-ramps-and-selout.md`):** Codified Color Ramp Rhythm & S-Curve Saturation (specular jump vs matte cap at `V=67–85%`), Diagonal Blade AA & `4–5 : 9–11` handle-to-head proportions, Selective Colored Outlines (`Sel-Out` + pale sky-blue glass rims), and Multi-Material `1 px` contact seams.

## v2.9.1 (2026-12-15)
- **User Calibration on `MCR` Spectrum (`references/statistical-correlations-40k.md`):** Reframed `MCR` (`local_contrast / global_contrast`) from a naive "Good vs Bad" filter into a **3-tier Surface-Type & Detail-Frequency Spectrum**: `0.07–0.13` (Clean Sci-Fi like `AE2` & soft-draped two-zone materials like `phantom_sail`), `0.16–0.28` (standard living JAPPA+), and `0.35–0.48` (ornate mosaics, carved patterns, glowing fractures, woven lattices like `azulejo`, `cincinnasite`, `blue_crying`, `blaze_block`).

## v2.9.0 (2026-12-15)
- **Large-Scale Correlation & Invariant Mining (`references/statistical-correlations-40k.md`):** Mined **40,067** non-utility `research` textures (`9,751` 16×16 items, `8,325` 16×16 tileable blocks, `1,144` multi-texture families).
- **Universal Goldilocks `MCR` (`local_contrast / global_contrast`) Constant:** Proved all 12 top mods (`Create 0.22` → `Ars Nouveau 0.28`) and all 10 materials (`0.23–0.28`) converge to `MCR = 0.16–0.28` (`< 0.12` = flat/plastic, `> 0.35` = noisy pixel-soup), visually verified on `C02`.
- **5 Non-Trivial Spearman Laws + Family Invariance Hierarchy:** Quantified `hue_shift_abs ↔ global_contrast` (`r = +0.475`), `effective_colors_95 ↔ orphan_ratio` (`r = +0.572`), `sat_shadow_minus_hl ↔ outline_sat_delta` (`r = +0.410`), and 95.4% palette-size cohesion across 1,144 families.

## v2.8.0 (2026-12-15)
- **Deep Study of Surface Depth, Material Dynamics & Exact Book Coordinates (`references/surface-depth-and-dynamics.md`):** Dissected 43 high-magnification (`12×–16×`) coordinate & UV sub-island masters (`DD01`–`DD04`) solving the Pendulum Trap (noisy pixel-soup vs flat plastic fills).
- **4 Verified Laws Added:** Horizontal Cylindrical Sheen Sweeps on narrow `2–4 px` 3D UV trims (`Malum 11×3`, `AE2 7×4`, `Create 5×5`), Macro-Breakup + Gradient Bevels on living metal/stone (`Create brass_block`, `asurine_cut_polished`), Recessed-Frame vs Raised-Center hierarchy, and the exact `0..15` Sandwiched-Pages Book silhouette verified across 7/7 iconic books (`Vanilla`, `Supplementaries`, `Alex's Caves`, `Ars Nouveau`, `BetterEnd`).

## v2.7.1 (2026-12-15)
- **Verified Iteration Laws from `exp008` v2 → v3:**
  - Added **Strict Parallel Isometric Edges Law** to `references/json-32x-and-quality-filter.md` (`2:1` & `1:1` parallel cover edges prevent "burger/pastry" book rounding).
  - Added **Zero-Soup Law for Small 3D UV Islands** to `references/uv-models-and-multiblocks.md` (smooth 2–3 tone bands on narrow 2–6 px 3D model trims + clear glass meniscus/specular zones instead of noisy alternating pixels).

## v2.7.0 (2026-12-15)
- **3D JSON Models, UV Atlases & Multiblock / CTM Architecture (`references/uv-models-and-multiblocks.md`):** Analyzed **2,215** paired `(3D JSON model ↔ UV texture)` assets across `16×16` (1,844), `32×32` (199), and `64×64` (170), plus visually dissected 33 exact JSON UV-island overlay sheets (`UV01`–`UV03`) and 24 Compact CTM / Multiblock `32×32` 2×2 atlases (`UV04`).
- **Key Laws Added:** Strict **`1.00×` texel parity** (`1 px = 1/16 block`) across all UV atlas sizes, Modular Per-Face Reuse (`48–82%` reuse + baked contact-shadow AO on `up` faces) vs Contiguous Box-UV Unfold, and the 4-quadrant Compact CTM `32×32` multiblock casing blueprint.

## v2.6.1 (2026-12-15)
- **User Calibration on Quality Filtering (`references/json-32x-and-quality-filter.md`):** Corrected overly strict raw `unique_colors` / `orphan_ratio` rejection — painterly/overlay-lit textures (`BetterEnd spawn_egg`, `Blood Magic upgradetome`) can have high raw RGB counts (`c=112–170`) while still possessing strong silhouette, volume, and readable lighting. Quality filtering now prioritizes form, volume, contrast, and perceptual palette clarity over raw exact-RGB counts.

## v2.6.0 (2026-12-15)
- **JSON-Aware 32×32 Structural Audit (2,167 textures × 50,905 JSON models):** Proved **98.6%** of `32×32` mod PNGs are NOT 2D HD sprites (33.2% custom 3D parent models, 23.7% Entity/BE UVs, 16.9% CTM/Multiblock 2×2 tiles, 11.7% explicit 3D JSON model UVs with `elements > 0`, 13.2% unbound BE/overrides). Only **17 (0.8%)** are true 2D `32×32` items, and only **3** (`Malum *_huge` scythes via `malum:item/handheld_large`) are clean JAPPA pixel art (`13–16` colors).
- **Dataset Quality Contrast (Good vs Weak) + 12× Book/Tome Blueprint + 5 Mod Craft Signatures:** Visually dissected high-craft vs noisy/flat/legacy dataset textures (4 objective red flags), extracted the exact `16×14` isometric Book/Tome pixel template across 12 masters (cumulative **~3,050+ visually studied textures & 315 pixel-grid masters**), and added `references/json-32x-and-quality-filter.md`.

## v2.5.0 (2026-12-15)
- **Micro-Detail & HSV Physics Study (+472 fresh unseen assets; cumulative ~2,910 visually studied textures & 303 pixel-grid masters):** Studied 400 fresh unseen textures (`D01`–`D04`) + 72 new 12× micro-anatomy masters (`DA01`–`DA08`) with exact shadow→highlight HSV endpoint readouts.
- **New Reference (`references/micro-shading-physics.md`):** Measured HSV shadow→highlight recipes for Gold/Brass (`H349°–10°` shadow → `H49°–60°` ivory highlight), Steel/Silver, Gems (`S60–86%` → `S0–10%`), Gourmet Food (`H0°–10°` roasted shadows), Glass, Carved Stone reliefs, and Leather/Cloth.

## v2.4.0 (2026-12-15)
- **Frontier Study (+569 assets; cumulative ~2,440 visually studied textures & 231 pixel-grid masters):** Studied 449 specialized 16×16 textures + 72 new pixel-grid masters (bows/staves, helms/shields, books/rings/amulets, lanterns/doors/windows, emissive glow, crops) + 24 `32×32` masters + 12 Mob Box-UVs + 12 animated frame strips.
- **New Reference (`references/frontier-32px-mobs-anim.md`):** Rules for 32×32 JAPPA+ scaling, 4 canonical animation patterns, Mob Box-UV face discipline, and specialized 16×16 item/block anatomy.

## v2.3.0 (2026-12-15)
- **Mega Visual & Pixel-Grid Study (~1,870 textures + 159 pixel-grid masters):** Visually studied 1,186 additional high-craft textures across 15 mega-sheets (`M01`–`M15`) and dissected 109 new pixel-grid masters (`P01`–`P10`).
- **New Reference (`references/master-craft-secrets.md`):** Distilled the exact AAA modded craft gap — silhouette storytelling (flamberge blades, custom decanters, neck ribbons, overflowing foam), 2–3 material richness (`11–16` colors), deep 5–8 vein ore carving, and cross-temperature color drama.

## v2.2.0 (2026-12-15)
- **50-Master 12× Pixel-Grid Anatomy Library:** Expanded pixel-by-pixel 12× study with 34 new masters across weapons/tools, armor, food/bottles, machine fronts, natural blocks, and organic/magic items (50 total 12× dissected masters).
- **Expanded `references/pixel-craft-laws.md`:** Added 8 concrete pixel-exact techniques (diagonal brushed steel, warm-orange→magenta inner shadow, 2-px razor blade bevel, ore vein transition rim, plank grain discipline, glowing rune contrast, bottle/label cylinder, soft top-edge outline on food/eggs).

## v2.1.0 (2026-12-15)
- **500-Texture Deep Visual Study + 16 Pixel-by-Pixel 12× Masters:** Visually studied 500 diverse 16×16 research textures across 10 thematic categories (tools/weapons, armor, food/drinks, plants/nature, machines/casings, tech components, magic artifacts, minerals/ingots/gems, wood/stone/decor, organic/Biomancy) plus 16 iconic 12× pixel-grid masters.
- **New Reference (`references/category-anatomy-500.md`):** Concrete silhouette, outline, perspective, and shading recipes per category (no dark top-left outline on soft food, 3/4 iso tech & ingots, curved modded tool handles, 3 machine architectures, organic muscle/fold ribbons).

## v2.0.0 (2026-12-15)
- **Empirical Dataset Backbone:** Built safe, read-only ingestion (`ingest.py`), multi-axis classification (`classify.py`), family-aware `research`/`holdout` split (`split.py`), and quantitative analysis (`analyze.py`) over **53,237 indexed textures** across 34 modern mods & resource packs (0 family leakage).
- **Comparative Modernization Analysis:** Measured exact paired before/after deltas (`GregTechCEu → GregTech Refreshed`, `Actually Additions 1.12 → 1.21`, `Vanilla → Modernity`, `Mods → Modernity Adjunct`) and 3,702 block faces (`front > side > top > bottom`).
- **Local Reference Search:** Added `scripts/ref_search.py` to pull 3–6 targeted references + 4× contact sheet + exact hex palettes strictly from `research`.
- **Pixel-Anatomy Craft Laws (`references/pixel-craft-laws.md`):** Added concrete anti-programmer-art rules (Anti-CSS-Box casings, Angular Crystal Planes, Anti-Copy-Paste Masonry) verified through `v1 → v2 → v3` drawing iterations.
- **Holdout Validation:** Independently validated H1, H3, H5 (PASS) and H2 (`+36` contrast, `2.2×` TL-BR, `+40.5` outline) on `4,683` unseen `holdout` textures.
- **Progressive Disclosure:** Refactored `SKILL.md` into a compact router linking modular knowledge files (`empirical-rules.md`, `pixel-craft-laws.md`, `art-directions-guide.md`).

## v1.0.0
- Initial JAPPA-style skill distilled from Blockbench/Plantkillable tutorials + 32 manually inspected tech-mod textures and `mc_tex.py`.
