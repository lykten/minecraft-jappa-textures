# HSV Domain Physics, Architectural Rhythms & 3D UV Relief (Waves 6–7)

Distilled from **700 fresh unseen `research` textures**, **72 pixel-grid `12×` masters with exact HSV swatches**, **22 rotation-aware 3D JSON+UV models**, and quantitative ramp measurements across **1,265 textures** (`W6_01..M4`, `W7_01..3D_02`).

## 1. Universal Clean Ramp Law (`n = 561` High-Craft Textures)
- **Inverted Saturation Curve (Clean vs Muddy):** Highlights get **lighter & more pastel**, shadows get **richer & more chromatic** — never darken toward black/grey!
  - Shadow: `S_med = 46%` (IQR `25–67%`), `V_med = 27%` (pastel blocks lift `V_floor` to `40–59%`!).
  - Highlight: `S_med = 19%` (IQR `4–40%`), `V_med = 89%` (`75–100%`).
- **Hue-Shift Step Size:** `ΔH_step` median = **`8.5°` per luminance step** (IQR `5°–17°`):
- **Midtone Depth Law (Anti-Muddy-Floor Rule — `exp011` User Calibration):** When a texture looks too pale or lacks depth, **NEVER just slam the single darkest shadow tone down toward black/mud** while leaving midtones pale! Instead, keep the shadow floor clean and chromatic (`V ≥ 36–55%` depending on material) and **pull the INTERMEDIATE midtones (`2, 3, 4`) evenly downward & richer in saturation** along a smooth `ΔV ≈ 10–12%` + `ΔH ≈ 6–8°` step curve.
  - Warm copper/bronze (`Let's Do silo_copper`, `c=7`): `H353° V27 → H000° → H006° → H017° → H026° → H038° V100`.
  - Cool cyan-steel (`BetterEnd thallasium_ingot`, `c=10`): `H201° S65 V37 → H188° → H174° → H147° S17 V98`.
  - Magic violet metal (`Malum soul_stained_steel_helmet`, `c=9`): `H256° S52 V29 → H276° → H291° → H328° S23 V100`.
  - Pastel glazed tile (`Create rose_quartz_tiles`, `c=7`): `H332° S63 V57 → H002° → H018° → H035° S12 V100`.

## 2. Four Material-Specific HSV Physics Profiles (`n = 704`)
| Domain | Colors (med) | `MCR` | `V_shadow` | `V_highlight` | `S_shadow` | `S_highlight` | `ΔH/step` | Practical Rule |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Wood / Planks / Bark** | `9` | `0.23` | `26%` | **`58%`** | `44%` | `36%` | `5.0°` | Cap highlights at `V ≤ 58%` with gentle `5°` shifts — wood never flashes chalk-white. |
| **Foliage & Flora** | `9` | `0.24` | **`40%`** | `94.5%` | **`76%`** | `50%` | **`10.5°`** | Keep shadow value lifted (`V ≥ 40%`) and shift strongly from cool teal-green into warm yellow-green (`10.5°/step`). |
| **Stone, Ores & Minerals** | `11` | `0.22` | `26%` | `80%` | **`29%`** | **`27%`** | `10.0°` | Keep host rock desaturated (`S ≈ 27–29%`) so saturated ore veins (`S = 77–100%`) pop cleanly. |
| **Food & Dishes** | `14` | `0.22` | `25%` | `92.5%` | **`71%`** | `39.5%` | `7.5°` | Strongest appetizing S-inversion: caramel/berry shadow (`H007°–022°, S71%`) → creamy highlight (`H046°–055°, V95–100%`). |

## 3. Sculpted Volume & Silhouette Laws (`W6_M2..M3`)
- **3-Layer Tech Bezel Depth (`GregTech` screens):** outer light bevel → `1 px` dark recessed groove → recessed inner display/window + micro status LEDs.
- **Off-Center Core + Chromatic Rings (`Malum strange_crystal`):** shift luminous core up-left and wrap with 2–3 distinct hue-shifted rings instead of linear gradients.
- **Cylinder & Glass Rule (`Vanilla bell`, `Let's Do bottles`):** place cylindrical specular band at `1/3` from left (leaving a `1 px` reflected midtone edge); overlay glass glint as an independent `1 px` white/sky arc over liquid.
- **Internal Cutouts & Layered Thickness:** complex `16×16` items (`Malum pact_of_the_shattering`, `AE2 engineering_processor`, `AE2 item_storage_cell_256k`) rely on clean negative-space gaps and a dedicated `2 px` darkened underside lip.

## 4. Architectural `3×3` Patterns & 3D JSON+UV Discipline (`W6_M4`, `W7_3D_01..02`)
- **Strict Modular Grid Steps (`2 / 4 / 8 px`):**
  - `Create rose_quartz_tiles` (`c=7`): `8×8` sub-tiles with `1 px` light/dark bevels + subtle per-tile value offset.
  - `GregTech industrial_steam_casing` (`c=9`): double perimeter bevel + 4 corner rivets at `(3,3)` + gentle horizontal grain.
  - `Ad Astra glowing_pillar` (`c=11–12`): `4 px` dark side columns framing a `6 px` glowing core bridged every `4 px`.
  - `AE2 quartz_pillar_side` (`c=7`): `2–3 px` vertical flutes with soft cross-block value wave (`V59 → V100`).
- **3D JSON Models (`22` paired rotation-aware models):**
  - **Ultra-compact palettes even at `64×64`:** `Oritech accelerator_controller` (`20` cuboids, `64×64` UV) uses only **17 colors** across 4 clear roles; `Farmer's Delight cooking_pot` (`16×16`) uses **7 colors**.
  - **Pattern follows 3D geometry:** filigree hugs 3D petal edges (`Ars Nouveau agronomic_sourcelink`), pie crust lattice & 4-layer side slice reinforce box depth (`Let's Do apple_pie`), and shared compact UV islands enforce strict `1.00×` texel parity (`1 px = 1/16 block`).

## 5. Wave 12 Functional Props, Cutouts & 3D Pipes (`n = 476` + `7` 3D Prop Models)
- **Doors, Trapdoors & Grates (`W12_01`, `n=226`, `c=10 med`, `MCR=0.24`):**
  - Frame every transparent cutout with a `1 px` inner recessed bevel (`Create brass_door_top`, `Team Abnormals wisteria_trapdoor` `c=9` with `2×8 px` vertical louver slots and lifted pastel wood `V47–92%`).
  - Open grates (`weathered_copper_grate`, `c=8`, `opq=69%`) use a clean `4×4` repeating modular grid so `2×2` and `3×3` walls stay crisp.
- **6-Color Cylindrical Pipes (`W12_02 #10/#12 Ad Astra`, `W12_03 #03 Create`):**
  - Only **6–11 colors** needed! Build pipes with `2 px` flared end-flanges + `1 px` neck contact shadow + a **vertical/horizontal cylindrical sheen offset to `1/3` from the lit edge** (`Ad Astra desh_fluid_pipe` `H343° V40 → H047° V94`; `Create copper pipe` `32×32, c=11, el=3`).
- **Compact Multi-Cuboid 3D Props (`W12_03`):**
  - Even 10-cuboid rotated props (`Supplementaries faucet`, `el=10 [ROT]`) pack cleanly onto a **single `16×16` UV (`c=14`)**; ornate 7-cuboid brass props (`Create peculiar_bell`, `32×32`) hold strict **18-color** discipline.
