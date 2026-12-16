# 16×16 Form, Silhouette & 3/4 Perspective Blueprints (Wave 10)

Distilled from **36 `0..F` coordinate-grid masters** (`W10_01..W10_03`) and quantitative silhouette geometry across **800 `research` items** (`bbox_med = 14×14`, `fill_med = 46.1%`, `centroid = (7.50, 7.56)`).

## 1. Universal 16×16 Form Laws
- **Fill the `14×14` Footprint:** Never cramp an item into an 8×8 blob. Target `12–16 px` along the primary axis and center mass near `(7.5, 7.5)`.
- **No Choking Dark Top-Left Outlines:** Top-left edges of cupcakes, pies, ingots, and circuits (`W10_01 #09–11`, `W10_03 #05, #08–09`) use **light/midtone colored borders** — reserve dark contact shadows strictly for the **bottom & bottom-right**. Wrapping a 16×16 food item in a dark outline steals `2 px` on both sides and flattens it into a sticker.
- **Monotonic Pixel Curves (Zero Jaggies):** Smooth ovals and domes strictly follow decreasing-then-increasing pixel runs (`4 → 2 → 1 → 1 → 2 → 4`), never irregular `2 → 1 → 2` steps.
- **Strict 2:1 Isometric Stairs (`W10_03 #05 Create integrated_circuit`, `#09 Malum ingot`):** Use clean `2 px horizontal : 1 px vertical` steps for isometric top faces + a dedicated `3–4 px` vertical thickness skirt underneath.

## 2. Proven Multi-Part Silhouette Ratios (`0..F` Coordinates)
- **Cupcake / Tall Pastry (`12×15`, `W10_01 #09–10`):**
  - `y=0..3`: Asymmetric garnish (berry + leaf / drizzle) breaking the top silhouette.
  - `y=3..8`: Fluffy overhanging frosting dome (`w=12`, `2 px` wider than the cup!).
  - `y=9..E`: Tapered ribbed pastry cup (`w=10 → 8`, curved bottom).
- **Whole Pie / Bowl / Salad (`14–16 × 11–12`, `W10_01 #11–12`):**
  - `y=3..8`: Wide **2:1 perspective top ellipse** (`14–16 px` wide × `6–7 px` tall) with light rim and clustered toppings.
  - `y=8..E`: Tapered curved pan/bowl belly (`w=14 → 10 → 6`) shaded smoothly top-to-bottom.
- **Bottles & Flasks (`9–11 × 14–16`, `W10_02 #04, #06, #08, #12`):**
  - 3-tier vertical silhouette: `y=0..2` cork (`w=3–4`), `y=3..5` narrow neck (`w=3–5` with `1 px` flared lip), `y=6..E` broad shouldered body (`w=9–11`) with independent `1 px` left glass glint.
- **3/4 Isometric Ingots & Tech Modules (`14–16 × 12`, `W10_03 #01, #05, #09–10`):**
  - Top face occupies ~55% of height with `2:1` stepped edges and a diagonal specular gleam; front-left and front-right vertical walls (`3–4 px` tall) establish unmistakable 3D thickness.

## 3. Wave 11 Form & Ornate Pattern Blueprints (`n = 672` Analyzed)
- **Weapons & Tools (`W11_01`, `n=250`, `fill=33.6%`, `gC=172`, `MCR=0.31`):**
  - **1-px Central Spine Ridge (`diamond_spear`, `terminite_spear`):** A bright `1 px` diagonal ridge splits blades/spearheads into a sunlit top-left bevel and shaded bottom-right bevel.
  - **Curved Outer Specular Edge (`Malum soul_stained_steel_scythe`):** Sweeping scythe/axe blades place a continuous `1 px` pale-bright cutting edge (`V100, S≤25`) along the outer arc + a counterweight pommel at the handle base.
- **3/4 Perspective Rings & Spherical Relics (`W11_02`, `n=172`, `c=15`, `dH=29°`):**
  - **Ring Blueprint (`Let's Do gold_ring`, `Botania odin_ring`):** Draw an angled `11×11`–`12×12` oval band with a clear `3–4 px` inner hole, `2 px` front rim thickness (specular on outer top-left AND inner bottom-right!), and a `4×4` mounted gem breaking the upper-left outline.
  - **Spherical Volume without Dithering (`Team Abnormals shimmering_passion_fruit`):** Build round fruit/orbs using clean **stepped diagonal specular crescents** (`H044° V99 → H034° V73 → H010° V38`).
- **Carved, Gilded & Cathedral-Glass `3×3` Blocks (`W11_03`, `n=250`, `c=8 med`):**
  - **5% Gold Inlay Accent (`Ars Nouveau gilded_sourcestone`):** Muted noble plum/slate masonry (`V23–62%`) + tiny `1×4` vertical pastel-gold inlay bars (~5% of area) gives maximum architectural elegance with zero clutter.
  - **Crimson-to-Ivory Thermal Glow (`Ad Astra glowing_calorite_pillar`, `c=10`):** Full 70° Hue sweep (`H338° V42 → H000° V67 → H025° V85 → H047° V100`).
  - **Cross-Tile Diagonal Lattice (`Quark framed_glass`, `c=8`):** `45°` corner chamfers meet across `3×3` block borders to form continuous diamond cathedral windows.
