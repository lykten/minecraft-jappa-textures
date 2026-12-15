# Frontier Study: 32×32, Mob Box-UVs, Animations & Specialized 16×16 Craft

Distilled from visual inspection of **+569 assets** (`449` specialized 16×16 + `72` 10× pixel-grid masters + `24` 32×32 + `12` Mob Box-UVs + `12` multi-frame animation strips; cumulative total: **~2,440 visually studied textures** & **231 pixel-grid masters**).

## 1. 32×32 High-Detail Assets (`Malum`, `Create`, `Eidolon`, `Modernity`)
- **Same Palette Discipline:** Keep `10–16` crisp colors (never add smooth airbrush gradients just because you have 4× more pixels!).
- **Where to Spend the Extra Pixels:** Razor-sharp curved silhouettes, ornate filigree, layered book clasps (`mod:shared_tome`), delicate feathered wings (`eid:ebony_wings`), and curved boss-weapon geometry (`mal:edge_of_deliverance`).

## 2. Animated Textures (`.png.mcmeta` Vertical Strips)
4 canonical patterns that feel alive without noisy strobing:
1. **Sparkle / Glint Sweep (`AE2 Certus`, 16f):** Keep 75% of frames calm; sweep a bright white specular glint across facets over 2–4 frames.
2. **Rotating Energy Ring (`Galosphere`, 8f):** 100% static outer frame; rotate a bright comet tail `1 px` per frame around a dark recessed ring.
3. **Micro-Ember Pulse (`Farmer's Delight`, `Let's Do`, 4f):** Static metal grate/hearth; cycle only `2–4` inner ember pixels through orange → amber → pale-yellow.
4. **Floating / Bobbing Core (`Botania`, `GregTech`, 5–8f):** Static container/casing; shift only the inner slime/energy orb `1 px` vertically or orbit small nodes around the core.

## 3. Entity / Mob Box-UV Craft (`Alex's Mobs`, `Alex's Caves`, `Naturalist`, `Vanilla`)
- Enforce strict face value hierarchy: **top face brightest > side/front medium > bottom face darkest**.
- Use clean color-blocking per anatomical region (ears, snout, belly, paws) and **never let a 1 px stripe run straight across a cube fold** without breaking/offsetting it.

## 4. Specialized 16×16 Item & Block Recipes (72 Pixel-Grid Masters)
- **Books & Grimoires (`Alex's Caves`, `Ars Nouveau`, `Thaum Pack`, `Modernity`):** **NEVER a stiff 45° flat diamond!** Use a **2:1 isometric front-corner view** (`14×14`, top edge sloping 2 px right / 1 px up), rich 4-step diagonal leather shading across the cover, protruding `2×2` gold corner clasps (top/left/right), a **V-shaped cream page wedge** along both bottom edges (brighter left, shaded right) with `1 px` dark overhang shadow + `1 px` dark back-cover rim below, and an asymmetric hanging bookmark ribbon.
- **Rings & Amulets (`Actually Additions`, `Eidolon`, `Malum`):** Tilted elliptical band (`11×11`) with a `3–4 px` gem at `10–11 o'clock`; amulets suspend a compact pendant from a `1 px` curved chain loop.
- **Bows & Crossbows (`Thaum Pack`, `Modernity`):** Curved `2 px` limb (darker outer back, lighter inner belly) + `1 px` taut diagonal string + 45° nocked arrow.
- **Windows, Doors & Lamps (`Create`, `Let's Do`, `Galosphere`):** Transparent glass cutouts use a `1 px` pale-blue inner border + `1–2 px` diagonal `/` specular streaks; radiant lamps glow outward from a bright central cross into a `1 px` dark-framed outer rim.
- **Emissive Glow & Meters (`Ad Astra`, `GregTech Refreshed`):** Frame luminous cyan/amber cores with **dark desaturated steel margins (`2–3 px`)** so emissives pop via contrast; analog dials fit a `2 px` red needle inside a `9×9` recessed pale face.
