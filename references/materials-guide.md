# Material Rendering Guide (Mojang / Jappa Style)

Synthesized from BB Academy Lesson #7 (Basic Materials), Plantkillable's Block/Item guides, and Jappa's vanilla Minecraft material language.

---

## 1. Wood (Planks & Logs)
- **Planks**:
  - Divide 16px height into 4 horizontal planks (4px each, or 3–5px varied).
  - Separate planks with a 1px dark groove, **softened** by placing a 1px lit bevel pixel immediately below the groove (catches top-down light).
  - Add staggered vertical joints (never aligned across adjacent rows).
  - Interior grain: elongated horizontal 2–5px streaks using midtone and lit-midtone shades; avoid noisy 1px dots.
- **Bark / Logs**:
  - Vertical chunky ridges (2–3px wide columns), alternating shaded grooves and highlighted crests.
  - Break vertical lines intermittently so bark feels gnarled and organic, not like straight vertical stripes.

## 2. Stone, Cobblestone & Bricks
- **Smooth Stone**:
  - Low-contrast neutral-cool base with soft horizontal/slightly diagonal 2×2 to 4×2 mineral clusters. Avoid harsh seams or dark single pixels.
- **Cobblestone**:
  - Draw 5–7 distinct rounded/angular stone shapes across the 16×16 tile (wrapping seamlessly across edges!).
  - Each individual stone gets **top-left lighting** (bright top-left edge, midtone center, dark bottom-right edge).
  - Separate stones with dark mortar/crevices, varying crevice thickness naturally.
- **Bricks / Stone Bricks**:
  - Classic running-bond offset (half-brick shift per row).
  - Top edge of each brick catches highlight; bottom & right edges drop into shadow; mortar stays recessed.
  - Vary 2–3 subtle shades per brick so walls don't look sterile.

## 3. Metal (Iron, Gold, Copper, Netherite)
- **High Contrast & Sharp Transitions**:
  - Metals reflect the environment, so value jumps between shadow and highlight are much steeper than on wood or stone.
  - Use **clean diagonal specular bands** (bottom-left to top-right or top-left to bottom-right) with a crisp 1–2px brightest glint.
  - **Secondary bounce light**: On curved or beveled metal (like swords, ingots, buckets), place a thin 1px midtone reflection along the far shadow edge to sell metallic sheen.
  - Solid metal blocks use subtle beveled plate frames or brushed diagonal sheen — never chaotic gravel-like noise.

## 4. Gems, Crystals & Ores
- **Gems / Crystals**:
  - Think in **sharp geometric facets** rather than smooth gradients.
  - Saturated dark rim, vibrant midtone core, razor-sharp near-white glint on the top-left facet.
- **Ores (1.17+ Jappa Accessibility Standard)**:
  - Host rock must match standard stone/deepslate/netherrack.
  - Each ore has a **unique cluster silhouette** (e.g., diamond = scattered sharp shards, gold = chunky nuggets, iron = streaky veins, emerald = tall faceted crystals, lapis = rounded speckles).
  - Add 1px dark ambient shadow directly under each ore chunk so it looks embedded in the rock, and bright specular pixels on the top-left of each chunk.

## 5. Organic, Food & Fruits (4-Step SirIkaros / Jappa Method)
- **Step 1 (Shape)**: Plump, appealing, slightly asymmetric silhouette in flat base color.
- **Step 2 (Outline)**: Saturated darker color around perimeter.
- **Step 3 (Shading)**: Curved volume shading with top-left light source + a small soft highlight cluster on the upper-left curve.
- **Step 4 ("Dirty" Cluster Blending + Sel-Out)**:
  - Let neighboring shades interlock slightly (2–3px organic clusters) to avoid plastic smoothness.
  - Lighten the top-left outline by 1–2 shades; add a deeper accent shade along the bottom-right outline.

## 6. Foliage & Leaves
- **Fluffy Clumping**: Build 3–5 overlapping leafy clusters per 16×16 block.
- Top of each cluster gets bright yellow-green highlights; underside shifts into cool blue-green shadows.
- Leave small intentional transparent gaps (for fancy leaves) or deep dark-green gaps (for fast/opaque leaves) between clusters so the block breathes.

## 7. Glass
- Minimalist and clean: mostly transparent interior (`#00000000`).
- Thin 1px light-tinted border around edges (brighter on top/left, fainter on bottom/right).
- 2–3 crisp diagonal 45° white/cyan reflection streaks (2–4px long) near the top-left and bottom-right corners.

## 8. Fabric, Wool & Leather
- Soft, low-to-medium contrast.
- Use gentle interwoven clusters (staggered 2×1 / 1×2 dashes) to imply textile weave without rigid checkerboard dithering.
- Fold shadows follow curved contours smoothly with warm/cool hue shifts.

---

## 9. Additions from the full source study
- **Reflectiveness scale (Plantkillable):** gold = reflective (big value jumps, bright glints),
  andesite = glossy (a few soft highlights), cobblestone = matte (light only on rock tops/edges).
- **Cobblestone / blackstone:** start from *clumps of light* (rock tops hit first); rock edges catch
  light, so the light direction is readable. Bricks made from cobble get a sparse dithered surface.
- **Stone family:** horizontal striations (stone, stone bricks).
- **Metal sheet (BB Academy):** flat midtone, lit top edge + shine, shadow at bottom, a couple of
  accent pixels on the sides so it is not monotone; worn metal = sparse consistent dithering;
  bolts/rivets = 1 px light top-left + shadow pixel bottom-right each.
- **Gems (Plantkillable):** block facets as flat planes first, light each plane by its angle, high
  contrast, prominent glint, plus a few lighter pixels on the **bottom-right rim** (bounce light /
  refraction). Never a rim light all the way around.
- **Glass:** near-monotone (or translucent fill) + a few opaque glints; don't overload.
- **Fabric:** crumpled cloth = creases drawn like wood cracks with shadows built from them; plain cloth
  may use light dithering.
- **Connected surfaces:** where one surface continues onto a higher face, use one shade brighter there.
- **Rods / handles (Pixel Bleed):** dark band on the shadow side; under a heavy tool head thicken the
  shadow at the top (cast shadow); bottom end always dark; avoid identical lines on opposite faces.
