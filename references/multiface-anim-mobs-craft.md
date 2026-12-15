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
