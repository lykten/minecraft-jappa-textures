# Modded Minecraft Tech & Magic Art Directions (Jappa-Compatible)

Distilled from quantitative HSV/contrast analysis and visual study of 32 real textures from **Create**, **Applied Energistics 2**, **Oritech**, and **Modern Industrialization** (plus Industrial Upgrade conventions).

Use these patterns when the user asks for modded-style assets that still feel native to modern vanilla Minecraft (1.14+).

---

## 1. Create Style (Artisanal Steampunk / Vanilla-Plus)
- **Visual DNA:** Warm, tactile, hand-crafted brass, copper, dark oak, and andesite. Tight palettes (9–19 colours), strong top-left lighting (`TL-BR` +39 to +76 on items).
- **Machine Casing Formula (16×16):**
  - Outer **2 px metallic trim** (andesite, brass, or copper) with **1 px darker corner accents**.
  - **1 px deep inner shadow** (`#301E0E`, `#3A2411`) immediately inside the trim — this single pixel of contact shadow creates unmistakable recessed depth.
  - Inner **12×12 wood or stone panel** (vertical or horizontal planks/striations).
- **Signature Verified Palettes:**
  - **Create Brass** (shadows shift warm terracotta/brown, NOT muddy grey; highlights drop saturation to creamy butter):
    `#76462D` → `#995A3D` → `#DCA446` → `#FBCC68` → `#FFEB94` → `#FFF9C7`
  - **Create Dark Oak / Casing Wood:** `#301E0E`, `#3A2411`, `#553A1F`, `#70522E`, `#9E6947`
  - **Create Andesite Alloy:** `#353535`, `#484A4A`, `#505351`, `#60635F`, `#828784`
  - **Create Rose Quartz / Electron Tube:** vivid magenta-rose `#C83264` with large warm-cream specular `#FFEBD1` on compact `8×14` glass dome.

---

## 2. Applied Energistics 2 Style (Clean Sci-Fi / Crystalline Minimalism)
- **Visual DNA:** Ultra-clean geometric precision, cool silver-lavender chassis, near-black trace recesses, and ultra-tight **9-colour** crystal ramps.
- **Crystal Block Formula (16×16):** Nested concentric beveled squares — outer 1 px frame bright on top-left and dark on bottom-right, stepping inward toward a luminous crystal core.
- **Controller / Circuit Pattern:** Crisp 1 px light-grey right-angle traces (`#CBCCD4`, `#9A9FB4`) over deep charcoal (`#1F1F1F`) — zero random noise.
- **3/4 Isometric IC Chips (`12×11` to `16×14`):** Dark indigo silicon body (`#0D0D14`–`#2C3142`), bright gold contact pins along the bottom-right edge, 1 px red/cyan LED specks on top.
- **Signature Verified Palettes:**
  - **AE2 Alabaster / ME Chassis:** `#1F1F1F`, `#413F54`, `#4D4D67`, `#878FA5`, `#B3B6C6`, `#CBCCD4`, `#DEDFE3`
  - **Certus Quartz (9 colours):** `#294057` → `#3C5F80` → `#54789A` → `#6C90B3` → `#8ABBEF` → `#9CD3FF` → `#ACE9FF` → `#FFFFFF` (glint)
  - **Fluix (midnight-indigo → violet → hot-pink highlight):** `#141223` → `#1A172F` → `#212040` → `#373B72` → `#6054A6` → hot magenta-pink highlights

---

## 3. Oritech Style (Modern Vibrant Sci-Fi / Punchy Low-Color)
- **Visual DNA:** Remarkably tight, deliberate palettes (**6–13 colours** — e.g. 6-colour wrench, 8-colour ingots/crystals), bold saturated outlines, and strong contrast between matte dark alloys and luminous energy cores.
- **Machine Core Formula (16×16):** Thick 3 px warm-bronze/gold beveled frame (`#67502C` → `#7E6237` → `#AF8F55` → `#C29D62`) around a recessed glowing cyan energy core with a 1 px inner shadow lip.
- **Bold Saturated Outlines on Exotic Materials:** Don't outline lavender/pink gems in grey — use deep cobalt/indigo (`#261566`) shifting through purple (`#5D22A1`, `#7E23A8`) to vibrant pink (`#D64DC8`) and pale specular (`#E5B6EF`, `#FFFFFF`).
- **Low-Contrast Natural/Raw Materials:** Raw silicon (`#212222`–`#4A544A`) and asteroid rock (`#5B5B5C`–`#706F71`, spread ~62) stay calm and low-saturation (1–11%) so energy cores pop.

---

## 4. Modern Industrialization / Industrial Upgrade Style (Heavy Industrial Tech)
- **What to Adopt (Silhouettes & Material Coding):**
  - **Corner-bolted casings:** 1 px outer bevel + 2×2 shaded corner bolt/rivet clusters.
  - **Clear tier color-coding:**
    - **Steel:** dark matte charcoal (`#2A292A`–`#413E41`, low contrast, cool neutral).
    - **Bronze:** rich warm amber-gold (`#9E6810`–`#D5BC2B`).
    - **Aluminum:** crisp bright silver-white (`#C3C1B9`–`#F3F2EB`).
    - **Advanced / Titanium-Blue:** cool cyan-sky steel (`#73BAEB`–`#9CD0F2`).
  - **Iconic component shapes:** cylindrical motors with exposed copper leads (`11×12`), vertical wrenches (`8×14`), 3/4 isometric teal-and-gold circuit boards (`13×11`), recessed copper EU ports, and yellow-black caution strips.
- **What to Avoid (The Jappa Rule):**
  - Many auto-generated/legacy industrial packs use **50–100+ colour smooth airbrush gradients** on casings and motors. Never copy smooth gradients! Translate those exact industrial silhouettes, bolt layouts, and tier colours into **hand-clustered 6–12 colour Jappa ramps** with deliberate pixel placement.

---

## Quick Decision Matrix for Framed Machine Blocks
When authoring a framed machine block (`create` casing, `ae2` block, `oritech` core, `ic`/`mi` generator), set `"framed": true` in the spec JSON so `mc_tex.py` treats the outer 1 px bevel as an intentional architectural frame instead of flagging a seamless-tiling seam warning.
