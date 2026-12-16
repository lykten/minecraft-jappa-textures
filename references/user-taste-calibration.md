# User-Calibrated Aesthetic Gold Standard (Q01 + Q02 + Q03 — 41-Texture Calibration)

Direct visual calibration from the user rating **41 diverse dataset textures** (`Q01 #01..#15` + `Q02 #01..#12` + `Q03 #01..#14`). Treat these **13 10/10 North Star exemplars** across every major category as the default standard for color harmony, form clarity, 3×3 tiling, 3D UV models, and shading polish.

---

## 1. The 10/10 North Star Exemplars by Category

| Category | Exemplar | Metrics | Why It Scored 10/10 |
|---|---|---|---|
| **Magic/Tech Core** | `Q01 #02` `AE2: formation_core` | `c=15`, `gC=177`, `MCR=0.27` | Pure cool silver + luminous ice-blue, crystal-clear 3D form, soft cool `Sel-Out` outline |
| **Iso 3/4 Tech Cube** | `Q01 #06` `AE2: spatial_storage` | `c=12`, `gC=158`, `MCR=0.25` | Crisp 3/4 planes, clean brushed silver + deliberate warm copper focal accents |
| **Iso Flat Object w/ Thickness** | `Q02 #08` `AE2: processing_pattern` | `c=14`, `gC=177`, `MCR=0.27` | **Ideal isometric rectangle with 3D thickness** (benchmark for tablets, patterns, books!), clean colors, crisp bevel shadows & subtle accents |
| **3×3 Metal Block** | `Q02 #01` `Create: zinc_block` & `Q02 #02` `Ad Astra: 3` | `c=7–9`, `gC=122–137`, `MCR=0.14–0.20` | Crisp vertical/horizontal metallic sheen, clean shadow hue, 4-block corners fusing into unified architectural studs in `3×3` |
| **3×3 Pastel Bricks/Stone** | `Q02 #04` `Galosphere: pastel_pink_salt_bricks` | `c=8`, `gC=101`, `MCR=0.26` | Refined pastel palette, varied organic brick breakup, zero harsh seams in `3×3` |
| **3×3 CTM Multiblock** | `Q03 #10` `Thaum Pack: paving_stone_barrier` | `32×32`, `c=14` | Muted warm plum-slate carved stone, rich interior texture (NOT flat single-color like `plascrete`), refined outer perimeter frame |
| **3D JSON Model + UV** | `Q03 #14` `Ad Astra: water_pump` | `64×64`, `el=5`, `c=28` | **Ideal 3D block benchmark:** asymmetric 5-cuboid silhouette (warm copper-ribbed housing + cool steel pump front + recessed glass gauge), crisp rich shading & pattern detail |
| **Weapons & Tools** | `Q03 #01` `AE2: nether_quartz_axe` | `c=17`, `gC=202`, `MCR=0.25` | Ideal silhouette, clean quartz-ivory + steel + warm wood handle harmony, razor-clean shading |
| **Armor (Chestplate)** | `Q03 #03` `Malum: malignant_stronghold_chestplate` | `c=15`, `gC=222`, `MCR=0.21` | Proof that purple works when it's **noble plum-lavender + bone/silver sculpted relief** (never flat cheap magenta!) |
| **Armor (Helmet / Boots)** | `Q03 #04` `Create: netherite_diving_helmet` & `Q03 #05` `roadrunner_boots` | `c=14–16`, `gC=154–174` | Expressive silhouettes (glowing visor / winged boots), clean material contrast & tactile shading |
| **Jewelry / Ring** | `Q03 #06` `Ars Nouveau: ring_of_lesser_discount` | `c=15`, `gC=154`, `MCR=0.42` | Clean teal metal band + crisp gem focal point, refined color pairing |
| **Complex Multi-Part Food** | `Q02 #11` `Farmer's Delight: noodle_soup` | `c=21`, `gC=220`, `MCR=0.22` | Rich multi-ingredient composition (`21` colors justified by complexity), appetizing colors & clear silhouette |
| **Organic / Drop** | `Q02 #12` `Galosphere: preserved_flesh` | `c=14`, `gC=136`, `MCR=0.25` | Pastel salmon-terracotta + soft mint-green harmony, rich readable organic pattern, zero muddy brown |

### Target Numbers & Hard Bans (41-Texture Consensus)
- **Colors:** `12–16` clean purposeful tones by default; `7–9` is great for clean metal/stone blocks (`zinc_block`, `pastel_pink_salt_bricks`); `18–22` is great for genuinely complex multi-ingredient items (`noodle_soup`).
- **Pastel / Noble Refinement:** Lean slightly **pastel and airy** on blues, pinks, coppers, and organics — keeps palettes refined and harmonious.
- **Avoid (Repeated User Rejections):**
  - Muddy dull beige/brown palettes (`Q01 #01`, `Q01 #07`, `Q02 #10`);
  - Clashing neon-pink / cheap magenta / harsh red-cross inserts (`Q01 #03`, `Q02 #03`, `Q02 #06`);
  - Oversaturated neon overload (`Q01 #05`, `Q01 #15`);
  - Excessive dithering on small surfaces (`Q02 #07`);
  - Harsh doubled dark grid seams in `3×3` tiling & plain linear gradients inside 3D glass/energy chambers;
  - Flat single-color blocks (`Q01 #10`) and mechanical vanilla recolors (`Q01 #12`, `Q01 #14`).

## 6. `exp010` Verified Shading & 3D Architectural Relief Laws (v3.8)
- **Real Block Shading ≠ Templated Linear Gradients:** On seamless `3×3` brick blocks (`pastel_travertine_bricks`), every brick needs an individual value identity, broken light-wrapped top-left bevels, micro-chips/mineral veins, and 2-tone mortar (never identical copy-paste gradients).
- **3D Machines Need Rhythmic Architectural Relief, Not Flat Walls or Random Noise:** Inspired by `Q03 #14 Ad Astra water_pump`, paint physical relief directly into UV faces using strict repeating geometry:
  - Parallel machined cooling ribs (`2 px` rhythm) on steel pump tops flowing into front bevels.
  - 3-step recessed bezels around gauges/screens (outer bevel → deep clean shadow recess → bright inner catch-light lip → luminous dial).
  - 3D-shaded louver slats (`bright top edge + dark recessed groove`), never single flat lines.
  - Modular bolted deck plates (`3–4 px` bays with corner bolts & recessed seams) on base plinths — never noisy 1-px zebra stripes.
- **Pure Material Harmony & Lifted Shadows:** Keep distinct material volumes cohesive (avoid awkward cross-material stripes/caps that break silhouette readability, e.g. blue steel straps chopping up a pastel brass boiler) and keep deep recesses luminous & Hue-shifted (`#334570` cobalt-indigo for steel, `#9E4F32` warm terracotta for brass — zero muddy charcoal/brown).

## 7. Anti-Linear-Gradient & 3D-Safe Chroma Law (`exp014` Root-Cause Fix)
- **NEVER Paint Robotic Diagonal Linear Gradients (`wTTt / TTtx / Tttx` or `4321 / 3210`) on Small Faces or Crystals:**
  - A 1-px diagonal staircase gradient looks mechanical, flat, and amateurish.
  - **Crystals / Gems:** Paint **crisp bright facet edges + deep chromatic interior core + bottom-right internal refraction bounce** (proving translucency), with a wide Hue sweep (`ΔH ≥ 50°–65°`, e.g. mint `H170° → cyan H192° → sapphire H215° → royal indigo H238°`).
  - **Stone / Metal Faces:** Separate a crisp `1 px` lit bevel edge from a **clustered midtone plane** broken by intentional architectural marks (seams, bevel notches, micro-chips, specular streaks) — never fill a square with a diagonal ramp.
- **3D-Safe Highlight Chroma (No Dead Grey under `0.74×` Shading):** On 3D model side faces, avoid desaturated near-white (`S < 15%`), which turns into flat dead grey when darkened by Minecraft's directional `0.70–0.86×` face shading. Keep side-face highlights chromatic (`S = 22–38%`).
- **MANDATORY Programmatic Soft Hue-Shift Ramps (NEVER Hand-Guess HEX):** Always compute every material ramp via exact HSV interpolation (`colorsys.hsv_to_rgb`) with **wide-spectrum per-step Hue travel (`55°–92°` across neighboring color families!)** and **luminous pastel saturation** (`S_light = 20–26%` → `S_dark = 52–64%`, lifted `V_dark = 44–64%`) so depth comes from **chromatic Hue richness rather than dark grey/brown value drops**:
  - **Wide-Spectrum Pastel Steel (`64°`):** Violet-indigo `H252° S52 V46` → Periwinkle `H226°` → Sky `H214°` → Ice-cyan `H188° S20 V96`.
  - **Wide-Spectrum Pastel Rose-Gold / Brass (`64°`):** Dusty rose-berry `H352° S56 V64` → Coral `H8°` → Apricot-gold `H24°–40°` → Butter-ivory `H56° S26 V100`.
  - **Wide-Spectrum Pastel Emerald-Aqua (`92°`):** Royal indigo `H228° S60 V52` → Teal `H205°` → Turquoise `H182°` → Mint `H159°` → Ice-lime `H136° S26 V99`.
- **Structured Relief Without Flattening (`exp014` `v5` vs `v6`/`v7` Calibration):**
  - **NEVER flatten stone/metal into uniform solid strips (`222222`, `333333`)** — that kills all 3D volume and makes blocks look like flat plastic (`v7` failure!).
  - **NEVER scatter random unmotivated pixels (`v6` failure!).**
  - **GOOD (`v5` baseline):** Build real physical depth with **clear repeating sculptural relief** (crisp Hue-shifted shadow grooves `k/0` + bright directional catch-lights `4/3` framing each carved block, flute, and overhang) and soft, clean per-step Hue-shifted ramps (`stone H285°→H222°`, `gold H52°→H12°`, `crystal H168°→H236°`).
