# Multi-Face Blocks, Animations, Micro-Composition & Mob Box-UV Craft

Distilled from the **Grand Deep-Dive Study** (`520` fresh unseen textures `G01`–`G08` + `GA01`–`GA06`: `12` complete `Top+Side+Front` block trios, `12` animated strips across `60` keyframes, `24` exotic material & micro-composition 12× masters, and `8` Mob Box-UV skins).

---

## 1. Multi-Face Block Cohesion (`Top / Side / Front`)

Observed across `Create smart_observer`, `AE2 spatial_anchor`, `AE2 vibration_chamber`, `Let's Do sandstone_stove / end_stove`, `IndustrialUpgrade programming_table / triple_solid_mixer`:

- **Shared Y-Strata Alignment Law (CRITICAL):** `Side` and `Front` **MUST share identical horizontal trim/band Y-coordinates** (e.g., top brass cap at `y=0..3`, shadow seam at `y=4`, main body `y=5..14`, base trim `y=15`; or glowing energy band at `y=2..6` on both faces). When faces meet at a 90° block corner, aligned Y-strata read as one machined 3D chassis instead of disconnected stickers.
- **Role Contrast Hierarchy:** `TOP` (calmest, `gC=50–150`) < `SIDE` (structural rhythm, `gC=75–165`) < `FRONT` (hero focal point / recessed cavity / dial, `gC=175–220`).

---

## 2. Four Canonical Animation Architectures (`GA03`)

1. **Static Chassis + Moving Window** (`Modernity clock / moon_clock`, `GregTech Refreshed firebox`): Keep **75–85%** of the texture (frame/bezel) **100% pixel-static** across all 32–64 frames; animate only the inner dial or flame (`white-hot base → orange-red rising flicker`).
2. **Phase-Shifting Ring / Cycle** (`Actually Additions item_suction_ring`): 2–3 colors chase smoothly around a closed 1–2 px loop.
3. **Subtle Liquid Shimmer** (`Create chocolate_still / milk_still`, `Amendments dye_still`, `Botania water_bowl`): Shift only `ΔV = 4–8%` across 32 frames so still liquids feel gently alive without strobing.
4. **Iridescent Wave Drift** (`Supplementaries lumisene`, 400 frames): Scroll pastel/iridescent bands diagonally using a **compact 11-color palette**.

---

## 3. Complex 16×16 Micro-Composition & Hollow Depth (`GA05`)

- **3-Zone Vertical Stack** (`Supplementaries mining_lantern`, `Let's Do maggoallan_whiskey`): Divide tall `16 px` gadgets/lanterns/bottles cleanly into **Top handle/neck (`3–4 px`) → Luminous hero core/label (`6–7 px`) → Grounded base (`3–4 px`)**.
- **Hollow Cavity Depth** (`Galosphere echo_bell`): To read a bell, cup, or pipe opening as hollow in `16×16`, paint the **interior cavity 2–3 steps darker than the outer shadow**, framed by a crisp `1 px` lit lip rim.
- **Rimless Organic Food** (`Team Abnormals cooked_turkey_piece`, `Alex's Caves cooked_lanternfish`): Use ~11 cohesive warm tones (`MCR ≈ 0.22`), zero dark outline on lit crust, and a bright pale bone/fin contrast accent.

---

## 4. Mob Box-UV Discipline (`GA06`)

Observed on `Naturalist rhino` (`128×128`, **`c=12`**!), `Naturalist baby` (`64×64`, `c=12`), `Team Abnormals wolf_spicy` (`64×32`, `c=12`), and custom chests (`64×64`, `c=12`):

- **12-Color Discipline Scales to 128×128:** Even on huge `64×64` and `128×128` mob skins, top mod artists use only **10–14 total colors**!
- **Broad Value Zones over Noise:** Shade top-to-bottom (warm sunlit back → cool shadowed belly), draw skin folds/fur tufts with clean 1–2 px stepped lines, and keep eyes crisp (`1 px` sclera + `1 px` dark pupil).

## 5. Wave 8 Empirical Verification (`n = 400` Mobs + `n = 295` Animations)
- **Mob Box-UV `MCR` Floor (`0.06–0.15`, half of blocks):** Across 400 entity skins (`32×32` to `128×128`), median palette is only **19 colors** (`Alex's Mobs warped_toad 128×128` uses **17 colors, `MCR=0.07`**; `Let's Do water_buffalo 128×128` uses **15 colors, `MCR=0.10`**). Smooth large color zones prevent motion shimmer in 3D, concentrating sharp contrast strictly on eyes, claws, and bold `2–3 px` markings (`Alex's Mobs tiger_angry`, `Alex's Caves vallumraptor`).
- **Surgical Animation Economy (`5.1%` pixel change/frame across 295 `.mcmeta` assets):**
  - Keep **~90–95% of the frame rock-solid** (metallic casing, glass dome, brick grate, stone border) and animate only the **3–13%** focal core (LED travel bars in `GregTechCEu`, pulsing embers in `Let's Do brick_stove_top_on`, spinning clockwork core in `Thaum Pack mind_clockwork`).
  - Median strip length = **8 frames** (`4–8` keyframes); **43.4%** use `"interpolate": true` in `.png.mcmeta` for smooth glow/pulse without hand-drawing 32 frames.
- **User Calibration Correction on `W8_03` (`Create` / `Actually Additions Modern` vs `Modernity`):** Never assume a "modernization" pack is newer or better than a modern 1.20+ mod!
  - `Create rose_quartz` (`c=8, dH=54°`, sculpted faceted planes) beats `Modernity`'s vanilla-quartz silhouette recolor (`c=6, dH=33°`).
  - `Actually Additions Modern` (1.20.1) `block_misc_ore_bla` has real JAPPA+ layered stone depth & shaded veins, beating `Modernity`'s older 1.12-era flat grey stone + flat black stripes (`c=15`). **Never use raw low color count alone as a proxy for better shading!**

## 6. Wave 9 Empirical Verification (`109` Multi-Face Sets, `667` Glow Pairs, `181` 3D Armor Layers)
- **Multi-Face Blocks & Machines (`W9_01`, `109` complete `Top/Side/Front` sets):**
  - **70% Palette Sharing Law (`med = 70.0%`, up to `87%` on `AE2 io_port`):** Share at least 70% of exact colors across `Top`, `Side`, and `Front`.
  - **Continuous Y-Strata & Corner Rim Wrap:** Align horizontal bands (upper cap/bevel, mid bay, lower plinth) on identical Y-rows across `Front` & `Side` (`Create smart_observer` brass cap wraps seamlessly onto the upper `4 px` collar of `Front/Side`; `AE2` outer white bezel wraps into the `1 px` top edge of sides).
- **Emissive & Active Glow States (`W9_02`, `667` `Off ↔ On` pairs):**
  - **Focal Glow Budget = `9%–20%` (`med = 17.2%`):** Keep `80%+` of the machine grounded so the active core pops (`Ad Astra coal_generator 18%`, `AE2 vibration_chamber 12%`, `Alex's Caves abyssmarine 13%`).
  - **Core + `1 px` Spill Physics (`V85 = 89%`, `S = 60%`):** Bright pastel/white hot core (`V95–100%`) + `1 px` colored light spill onto the immediately adjacent frame bevel (`Ad Astra coal_generator_on`).
- **Wearable 3D Armor Layers (`W9_03`, `181` `64×32` sheets):**
  - Compact palettes (`med = 9`, ornate `15–20`) and smooth limb readability (`MCR 0.10–0.20` on top sets like `Galosphere sterling`, `Create netherite_diving`, `Alex's Mobs centipede_leggings`): anchor visual interest on waistbelt buckles, visor slits, shoulder trim, and clean 2-material contrast.
