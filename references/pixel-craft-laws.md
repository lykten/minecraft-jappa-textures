# Pixel-Level Craft Laws (Anti-Programmer-Art Guide)

Distilled from 12× pixel-grid anatomy study of master textures (`GregTech Refreshed`, `Malum`, `Supplementaries`, `Quark`, `Oreganized`, `Create`, `Farmer's Delight`) and verified via `v1 → v2 → v3` drawing iterations.

## 1. Anti-CSS-Box Law (Industrial & Tech Casings)
- **Mistake:** Drawing a uniform 1-px bright line around a flat square with a centered pillow-shaded glowing box.
- **Master Craft (`GregTech Refreshed`, `Ad Astra`, `Create`):**
  - Use **horizontal rolled-plate seam channels** (1 px deep dark groove at row 2 and row 13) with a subtle highlight lip directly above/below.
  - Give metal panels a **brushed directional sheen** (vertical or horizontal light falloff across the plate — never a flat solid rectangle).
  - Place **corner rivets/bolts** (1 px highlight + 1 px dark shadow) and frame recessed windows/cores with a **1 px dark contact-shadow lip (AO)**.
  - Inside glowing cores/viewports, offset the brightest specular **1 px toward top-left** to read as 3D glass/crystal rather than a flat pill.

## 2. Angular Plane Law (Crystals, Gems & Magic Items)
- **Mistake:** Marching 5 parallel smooth gradient stripes along the outline (airbrush/teardrop look) inside a harsh near-black ring.
- **Master Craft (`Malum`, `Galosphere`, `AE2`):**
  - Build **bold, distinct angular facets**: one large confident luminous top-left plane (`3–4 px` wide), dropping across a sharp diagonal facet edge directly into a cool shadow plane.
  - Add a **2 px bounce-light sliver** along the bottom-right inner rim.
  - Use a **soft, color-integrated outline** — medium-bright violet/indigo on the lit top-left edge, deep plum-indigo only on the bottom-right.

## 3. Anti-Copy-Paste Masonry Law (Bricks, Stone & Moss)
- **Mistake:** Repeating identical linear gradients (`4443332 / 3332221 / 2221111`) on every brick over a uniform single-color dark mortar grid.
- **Master Craft (`Supplementaries`, `Quark`, `Botania`, `Team Abnormals`):**
  - Every brick gets **unique interlocking horizontal grain clusters** (2–4 px wide flat patches of 2–3 close midtones) and a broken top-edge highlight.
  - Use **2-tone mortar**: darker charcoal directly beneath overhanging brick lips, softer mid-tone on vertical joints.
  - Tuck moss/cracks organically into mortar intersections with a **1 px dark contact shadow** directly underneath overhanging moss; keep moss highlight luminance **≤ the brightest stone tone** to prevent polka-dot tiling on 3×3 walls.

## 4. Modernization Recipe (Legacy → Modern JAPPA+)
Confirmed across paired deltas (`GregTechCEu → GregTech Refreshed`, `Actually Additions 1.12 → 1.21`):
1. **Cut palette size 2–3×** (from `30–46` noisy colors down to `8–13` deliberate colors).
2. **Eliminate pure `#000000`** (replace with deep color-shifted slate/indigo/plum).
3. **Collapse pixel-confetti into cohesive clusters** (especially crushed ores, dusts, foliage, and small items).
4. **Add 3D recessed depth** (outer bevel + `1 px` inner contact shadow AO + directional top-left specular).

## 5. Additional Pixel-Exact Techniques (50-Master 12× Anatomy Study)
- **Diagonal Brushed Steel (`Actually Additions 1.21`):** Split flat metal plates with a clean 45° diagonal value break (brighter top-left triangle, darker bottom-right) + `2×2` corner rivets.
- **Warm-Orange → Magenta Inner Shadow (`Oritech`):** Shift warm bronze/orange frame shadows toward rich magenta-rose (`#C22C5B`) before dropping to dark steel — never muddy orange with grey.
- **2-Pixel Razor Blade (`GregTech Refreshed`, `Oreganized`):** On 16×16 swords/axes, `1 px` bright cutting edge directly beside `1 px` darker spine reads as crisp forged metal in as few as 7 colors.
- **Wood Planks (`Team Abnormals`):** 4 equal `4 px` courses, soft `1 px` seams broken subtly at vertical joints, only 3 close tones in `2–5 px` horizontal grain streaks.
- **Ore Vein Embedding (`Oreganized`):** Cradle the bottom-right of every `2–3 px` metallic ore cluster with a `1 px` cool transition rim so veins sit *inside* the rock rather than pasted on top.
- **Glowing Rune on Dark Stone (`Malum`):** Keep the dark stone tablet in 5 very close plum-charcoal tones (zero `#000000`) so a 3-color `1 px` fiery/cyan glyph pops cleanly.
- **Bottle & Label Cylinder (`Let's Do`):** `6 px` vertical cylinder with a `1 px` vertical glass highlight at `x = left+1` and a `2 px` horizontal label darkening 1 step at its left/right edges.
- **Soft Top-Edge Outline (`Farmer's Delight`, `Naturalist`, `Thaum Pack`):** On soft food, eggs, and antique-gold goggles, omit dark outline pixels along the lit top-left edge — let the midtone/highlight form the silhouette and darken only toward the bottom-right.
