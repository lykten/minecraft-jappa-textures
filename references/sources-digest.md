# Sources digest (what each source actually teaches)

## 1. Blockbench Wiki — Minecraft Style Guide (MasterianoX)
- **Modelling:** keep element count low; shape from the model, detail from the texture. No staircase
  slants/curves — rotate one element instead; a round object = one element (barrel, cake, log,
  pumpkin...). Use planes + transparent pixels instead of many tiny elements.
- **UV:** 1 texture px = 1 model px; never stretch/squash. North = front.
- **Mixels:** no elements < 1 px, no over-inflation (slight inflation is the only exception); on
  textures, never upscale and paint finer detail. If detail doesn't fit 16×16, re-evaluate or drop it.
- **Scale:** block = 16 px = 1 m (1 px = 6.25 cm), but recognisability beats scale (a bee would be
  < 1 px). The player is bulky — interactive objects scale to the player. Proportions communicate
  (big head = cute, big torso/arms = strong).
- **HSV & ramps:** ramp = one colour's shades by value; palette = all ramps of a file. Start from the
  midtone, add one shadow and one highlight, shade, then add more. Hue/saturation/value shifting with
  balanced steps. Straight ramps are dull but valid for some materials.
- **Shading:** deliberate pixels, restricted palette, hard tools only. Clearly define material
  properties. AA = manual edge smoothing; dithering = checkered intersect transition.
  Avoid: noise (brush), banding (fat lines, staircase banding, hugging corners), pillow shading,
  pancake shading, unnecessary/inconsistent dithering, mixels. Lines: consistent steps (no jaggies),
  curves without corners.
- **Items:** fit 16×16. Midtone shape → significantly darker outline → one highlight + one shadow
  (light top-left; shade the outline accordingly) → rest of the palette → surface properties
  (translucent/smooth, rough, cracks, folds, dirt).
- **Blocks:** good alone and tiled. Tiling artifact = visibly repeating portion. Preview a 3×3 wall;
  check tiling at 2–3 shades before heavy shading, then keep checking.
- **Entities:** Box UV; top & front brighter than bottom & back, per face and between faces. Template →
  sketch colour distribution + shadow + highlight → more shades → define material by moving clusters →
  remove banding/artifacts.

## 2. Plantkillable — How to Texture a Minecraft Item
- Work on a sprite sheet with references; start where others started — study similar vanilla items.
- Study reference palettes: hue/brightness/saturation differences and colour count. **Items are higher
  contrast and saturation than blocks, ~7 colours.** Build a gradient dark → mid → light. The outline
  almost always uses the **two darkest colours**. Darks bluer, lights yellower.
- Orientation categories: **rising diagonal, front-facing, other**.
- Size: typically large, a pixel or two from the edge — with exceptions (open bundle, gold nugget).
  (User addition, now a core rule: size by detail need; compact sprites are often neater.)
- Iconic shape = readable at distance & distinct (diamond vs lapis). Look at real objects.
- Split into parts/planes (materials, or gem facets — even flat-colour blocking per facet) to decide
  where the light hits.
- Light top-left almost always. **Don't put a highlight line around the item** unless it's flat
  (pottery sherd). Place the outline early — it is part of the shape; outline is brighter where lit.
- Surface: bumpy → dots of light/shadow; shiny → prominent highlights, high contrast; translucent →
  bounce/refraction light on the bottom-right rim. Final check: convert to black & white.

## 3. Plantkillable — Block Texturing 101
- References (material, shape, palette) + a real photo for vibe.
- Preliminary palette = mixing tray. Most important: value contrast — terracotta low, bedrock extreme,
  cobblestone standard.
- Block out: uniform patches per material / height level; shape matters most (e.g. ashlar bricks).
  Check tiling (tile mode both axes) back and forth.
- No pillow shading unless light emanates from the centre. Four factors: **light (top-left),
  shape (what is hit first — clumps of light on cobble; blackstone rock edges catch light),
  texture (stone striations; dithered bricks to look made from cobble), reflectiveness (gold
  reflective, andesite glossy, cobble matte)**. Bounce light exists sometimes. Study Jappa's textures.

## 4. Plantkillable — Do's and Don'ts of Texturing a Mob
- References with relevant materials (zombie, ravager: cloth, metal). Demarcate materials with flat
  colours first (Blockbench paint + fill), then preliminary colours & shapes — nothing finished yet.
- **Shade the sides of every cube; shade the areas that will be covered** (consistent in vanilla).
- Refine palette: value most important; darker colder, lighter warmer; **4–7 colours per material**.
- Side faces: light top-left. Top faces uniformly brighter, bottom uniformly darker.
- Consider the shape of the material (wrinkled, bloated skin) and its properties (metal = strong
  highlights). Blotches (groups of one colour) follow the light + shape; **highlights and darks group
  into horizontal striations**. Intentionality everywhere (except legacy creeper) — skin drapes, think
  about what is underneath.

## 5. The Pixel Bleed — Tips on Texturing Cubes
- Separate UV faces per side (or mirror) for full control over edges.
- **Avoid pixel bleed**: identical lines/colour runs continuing across a cube edge onto the next face
  look static/inorganic. Start lines at different positions on neighbouring faces; break continuous
  lines with a darker/lighter pixel; make the dark band longer on one side.
- Tiny cubes (2×2, 4×4): bead-like shading, a single bright dot adds depth/roundness.
- Line direction is an optical illusion: vertical dark streaks stretch, horizontal widen
  (mushroom-cap shape, elongated rods). Choose by the object's shape (a tall rod → vertical lines).
- Asymmetry with top-left light: 3 dark px right side, 2 on the left.
- Bricks: same technique in the seams — disrupt bleed, no lonely pixel creating a line cut by another.
- Tool handles under a big head: thicker shadow at the top (cast shadow), bottom always dark.
- "Every pixel needs to mean something — it can mean noise, but never a tossed gradient."

## 6. Scuttle Crab timelapse (Captain Atlas, frames analysed)
Concept art as background → low-element blocky model → 64×64 texture, faces filled with flat colours
per material → hue-shifted palette (deep teal `#1C2E2D` → green → moss yellow-green `#A9C23A`) →
chunky, mostly horizontal clusters per face; tops lighter with yellow-green moss accents, undersides
and back darker; separate pale-grey belly material → animation.

## 7. BB Academy #6 — Color theory (RU)
Three ramps compared: value-only (dull), value + saturation loss toward light (better), + hue shift
(best: darker → bluer/purple and more saturated; lighter → yellow/orange, less saturated). Shift is
gradual, not landing on a target hue. Red/orange/yellow are hardest; gold: minimal value deviation,
saturated, add brighter shiny tones. Palettes are tuned by eye; study Lospec palettes. No gradient
tool, no soft brush (opacity/softness) in pixel art.

## 8. BB Academy #7 — Base materials (RU)
Base colour first, then light/shadow; light falls from above (lower = darker). Avoid pillow shading.
Gradients → stepped ramps or careful dithering (only with close values; overuse = noise).
- **Metal:** smooth, shiny. Sheet: edge highlight, a few accent pixels at the sides, shine on top;
  worn metal = dithering. Bolts each get a shadow. Shadow at bottom, shine at top.
- **Planks:** rectangles separated by the darkest colour; groove shadow; scratch streaks; light areas.
- **Wood:** fibres/cracks in a dark tone that join up; shadows from cracks; light patches.
- **Fabric:** uneven, often dithered; crumpled cloth is built around creases like wood cracks.
- **Glass:** nearly monotone + glints (also for metal/gems); or translucent fill + opaque glints.
  Don't overload.
- **Connected faces:** a surface continuing from a lower face to an upper face uses one shade
  brighter on the upper face. Disable Blockbench shading while painting to see true colours.

## 9. SirIkaros — How to texture like Minecraft (apple / pear)
1 Shape in one colour (a good shape looks good early). 2 Outline darker and more saturated than base.
3 Shade: darker colours more saturated, lighter less. 4 Make it dirty: let colours flow into each
other; **top outline gets 2 lighter colours, bottom outline gets a second dark colour.**

## 10. Jappa's 1.14 texture update (context)
Coherence (everything in one visual family), reduced high-frequency noise vs programmer art,
material legibility, outlines on items, silhouettes of classic items preserved.
