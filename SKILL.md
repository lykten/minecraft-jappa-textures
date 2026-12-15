---
name: minecraft-jappa-textures
description: >-
  Draw authentic Mojang / Jappa-style (vanilla 1.14+) Minecraft pixel-art textures:
  16x16 items, seamless 16x16 blocks, and Box-UV mob/entity textures, rendered to
  game-ready PNGs with 3D/tiling/inventory previews and an automated style audit.
  Use when the user asks to draw, design, generate, critique or fix Minecraft
  textures, resource-pack or mod assets (items, blocks, ores, tools, food, mobs),
  or pixel art "in vanilla Minecraft style".
---

# Minecraft Texture Artist — Mojang / Jappa style

Knowledge distilled (in full, transcripts + frames) from: Blockbench Wiki *Minecraft Style Guide*
(MasterianoX); Plantkillable's *How to Texture an Item*, *Block Texturing 101*, *Do's and Don'ts of
Texturing a Mob*; *The Pixel Bleed: Tips on Texturing Cubes*; Captain Atlas' *Scuttle Crab* timelapse;
BB Academy #6 (color theory) and #7 (base materials); SirIkaros' "How to texture like Minecraft" 4-step
sheet. Details and citations: [sources-digest.md](./references/sources-digest.md).

## The 12 rules (always enforce)

1. **Every pixel is a decision.** Pencil-only thinking: no brush noise, no soft gradients, no random
   speckle. Noise adds no information. Limited palette, deliberate clusters.
2. **Value first.** Value (brightness) is the most important property of a palette; verify every
   texture in grayscale. Items: high contrast. Blocks: contrast chosen by material
   (terracotta = tiny, cobblestone = standard, bedrock = extreme).
3. **Hue-shifted ramps, built from the midtone out.** Make the midtone, then ONE shadow and ONE
   highlight, shade, then add more shades. Darker = cooler (toward blue/purple) and more saturated;
   lighter = warmer (toward yellow) and less saturated. Keep steps even. Straight (value-only) ramps
   only for materials that need them. Red/orange/yellow are hardest: shift less; gold = small value
   steps, rich saturation, bright highlight. Never `#000000`; pure white only as a 1–2 px glint.
4. **Palette size:** ~4–7 colours per material (items ≈ 7 total incl. 2 outline darks; mobs 4–7 per
   material). Restrict yourself.
5. **Light from the top-left** for items, blocks and the side faces of entities. On entities, top
   faces are uniformly brighter, bottom faces uniformly darker; top & front brighter than bottom & back.
6. **Shade the FORM, not the silhouette.** Ask: where does the light hit given this shape? Split the
   object into planes (facets, sides, rods) and light each plane. Forbidden: pillow shading
   (concentric bright-centre), pancake shading (light on one side, dark on the other, ignoring form),
   a highlight line traced all around an item (only valid for genuinely flat objects like pottery
   sherds), banding (straight "fat lines", staircase diagonals, "hugging" corners), unnecessary or
   inconsistent dithering, jaggies (inconsistent line steps), mixels (no sub-pixel or upscaled detail).
7. **Surface properties are the last pass.** Bumpy → dots of light & shadow. Shiny → prominent
   highlights + high contrast (+ bounce light on the bottom-right rim for gems/glass). Matte → low
   highlights. Rough/worn → sparse, consistent dithering. Texture direction → striations (stone is
   horizontal, wood grain follows the plank/log).
8. **Item outline = part of the shape.** Draw it early with the two darkest colours, darker AND more
   saturated than the base. It brightens where light hits (top-left: outline goes 1–2 shades lighter),
   and gets a second, darker colour on the bottom/right. Then "dirty" the inside: let neighbouring
   shades flow into each other in small clusters so it does not look plastic.
9. **Size by detail need — do not fill 16×16 by default.** Small or simple objects (nuggets, seeds,
   berries, gems, keys, rings, small food) often look neater and more vanilla as compact 6–11 px
   sprites. Use the full area (within 1 px of the edge) only when the object genuinely needs the
   pixels to be readable (tools, weapons, armour, multi-part items). Consistency of pixel scale
   matters more than filling the canvas. Silhouette must be iconic: readable at distance and distinct
   from similar items (diamond vs lapis are both blue gems but read completely differently).
10. **Item orientation:** rising diagonal (tools, swords, sticks, rods), front-facing (food, gems,
    potions, ingots-ish), or other. Diagonals must keep a consistent step.
11. **Blocks must tile.** Block out with 2–3 shades and check the 3×3 tile BEFORE detailed shading,
    then keep re-checking. No lone high-contrast spot (polka-dot grid), no harsher seam at the wrap.
    Shade with four questions: light direction? shape (what does light hit first)? texture
    (striations, dithering)? reflectiveness (gold reflective, andesite glossy, cobblestone matte)?
12. **Cubes on models: no pixel bleed.** Do not let a line/row of one colour run straight around a
    cube edge onto the next face; break it with a darker or lighter pixel, offset line starts per
    face, make dark lines longer on one side. Direction of dark lines changes perceived shape
    (vertical streaks stretch tall, horizontal ones widen). Give 3 dark px on the right, 2 on the left
    (asymmetry follows the top-left light). Shade the sides of every cube and the covered areas too.

## Workflow

### 1. Plan
- Asset type (`item`/`block`/`mob`), size, material(s), orientation, **footprint** (rule 9).
- Name 1–3 vanilla or modded references and study their palette (hue/sat/value spacing, colour count)
  and cluster shapes. You can inspect any reference PNG directly with:
  ```powershell
  python "<skill-dir>/scripts/mc_tex.py" analyze reference.png
  ```
  See [materials-guide.md](./references/materials-guide.md), [asset-types.md](./references/asset-types.md),
  and [modded-tech-styles.md](./references/modded-tech-styles.md) (Create, AE2, Oritech, MI/Industrial Upgrade).

### 2. Palette
```powershell
python "<skill-dir>/scripts/mc_tex.py" ramp --hex "#2FB06A" --steps 6          # organic / gem
python "<skill-dir>/scripts/mc_tex.py" ramp --hex "#D6A33A" --steps 5 --metal  # reflective
python "<skill-dir>/scripts/mc_tex.py" ramp --hex "#7D7D80" --steps 5 --matte  # stone, dirt
```
The generator is a starting point — hand-tune by eye (see
[color-theory-and-palettes.md](./references/color-theory-and-palettes.md)). Keep keys mnemonic:
`0`/`1` = outline darks, `2..6` = ramp dark→light, `w` = glint; second material uses letters.

### 3. Draw the grid spec (JSON) in passes
Spec: `name`, `type`, `palette` (`.` = transparent), `grid` (rows of equal length),
optional `framed: true` (for beveled machine/architectural blocks), `top_grid` (block top face for
the 3D preview), `boxes` (mob Box-UV cuboids).
Mob layouts: generate a face-marked template first:
```powershell
python "<skill-dir>/scripts/mc_tex.py" template --boxes "body:0,0:8,4,6;leg:28,0:1,3,1" --size 64x32 --out crab.json
```
Passes (write the grid once per pass mentally, or iterate the file):
1. **Shape / blockout** in a single midtone (items) or flat material patches per height level
   (blocks/mobs). A good shape looks good already.
2. **Outline / crevices** (item outline with 2 darkest; mortar, plank gaps, cracks).
3. **Light planes**: one shadow + one highlight according to the form and top-left light.
4. **Full ramp + surface properties** (shine, bumps, striations, glints, bounce light).
5. **Clean-up**: kill banding, pillowing, orphans, jaggies, pixel bleed; dirty the clusters; lighten
   the lit outline, double-darken the shadow outline.

### 4. Render + audit
```powershell
python "<skill-dir>/scripts/mc_tex.py" render spec.json --out tex.png --preview tex_preview.png
```
Preview = zoom · context (inventory slot / 3×3 tiling + 3D block / 3D boxes) · grayscale value map ·
1×/2×/3× native size on light & dark backgrounds · sorted palette. The audit flags pure black/white,
low item contrast, wrong light direction, light outline, outline-hugging bands, noise, harsh tile
seams, pillowing, mob top/bottom and front/back order, pixel bleed across cube folds.

### 5. Critique (mandatory) and iterate
`read_file` the preview and judge honestly: Reads at 1×? Iconic silhouette? Light clearly top-left
and following the form? Material obvious? Tiling invisible? Then fix the grid and re-render.
Warnings are heuristics — override them only with a reason.

### 6. Deliver
Game-ready PNGs (exact size, RGBA), plus `mc_tex.py sheet a.png b.png --out showcase.png` for overview.
Resource-pack paths: `assets/minecraft/textures/item/…`, `…/block/…`, `…/entity/…`.
