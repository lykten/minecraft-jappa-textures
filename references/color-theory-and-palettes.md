# Color Theory & Hue-Shifted Palettes (Mojang / Jappa Style)

Synthesized from the Blockbench Minecraft Style Guide, BB Academy Lesson #6 (Color Theory), and Jappa's vanilla 1.14–1.21 palette conventions.

---

## 1. The HSV Shifting Rule

In HSV (Hue 0°–360°, Saturation 0–100%, Value 0–100%), **never shade by only changing Value**. Straight value darkening produces muddy, lifeless shadows; straight value lightening produces chalky highlights.

### How to Shift a Color Ramp (Midtone-Out)
1. **Pick the Midtone first** — the true recognizable color of the material under neutral light.
2. **Moving to Shadows (Darker)**:
   - **Value**: Decrease by ~12–20% per step.
   - **Hue**: Shift **toward Purple/Blue (240°–270°)** along the shortest path on the color wheel (typically 6°–15° per step):
     - Yellow → Orange → Red → Magenta/Purple
     - Green → Teal → Cyan → Blue
     - Red → Crimson → Plum/Purple
     - Blue → Indigo/Deep Purple (or slightly toward teal for icy/aquatic materials)
   - **Saturation**: Usually **increase** slightly (+5–15%) in shadows to keep them rich and vibrant (especially on organic, wood, metal, and gem textures). Exception: matte dusty materials (stone, gravel, ash) stay low-saturation.
3. **Moving to Highlights (Lighter)**:
   - **Value**: Increase by ~10–18% per step.
   - **Hue**: Shift **toward Yellow (60°)** along the shortest path (typically 5°–12° per step):
     - Green → Yellow-Green
     - Red → Warm Coral / Orange-Red
     - Blue → Cyan / Pale Sky
     - Purple → Warm Lavender / Pink
   - **Saturation**: **Decrease** slightly (-8–20%) as value approaches bright highlights so light feels natural, not neon.

---

## 2. Value Contrast & Readability

Always verify your texture in **grayscale (luminance)**:
- **High-contrast materials** (metals, gems, ores, cobblestone, items): Wide value spread (darkest ~15–25% V, lightest ~88–98% V).
- **Medium-contrast materials** (wood planks, bricks, foliage, mobs): Moderate spread (darkest ~22–35% V, lightest ~70–85% V).
- **Low-contrast / smooth materials** (smooth stone, terracotta, sand, clay, cloth): Tight spread so large walls remain calm and readable from afar.

### Forbidden Extremes
- Avoid `#000000` (pure black) — even deep obsidian/netherite uses tinted darks like `#14121D` or `#272228`.
- Avoid `#FFFFFF` (pure white) — use tinted near-whites (`#F4F8FF`, `#FFF8E7`, `#E8FFF9`) only for tiny 1–2px specular glints.

---

## 3. Vanilla-Faithful Jappa Reference Palettes (5–6 Shades Each)

Each ramp is ordered **Darkest Shadow → Deep Shadow → Base Midtone → Lit Midtone → Highlight → Specular** (where applicable).

### Oak Wood
- `#4F381E` (deep crevice / outline)
- `#6B4E2A` (shadow)
- `#8F6D3F` (midtone shadow)
- `#AD8952` (base midtone)
- `#C29D62` (lit grain)
- `#D4B47A` (edge highlight)

### Spruce / Dark Wood
- `#2B1B10`, `#422B19`, `#5E3E24`, `#755031`, `#8D6440`

### Stone (Vanilla Neutral Cool)
- `#4A4C52` (deep crack)
- `#63666D` (shadow)
- `#7C8086` (base midtone)
- `#94989E` (lit cluster)
- `#AEB2B8` (top bevel highlight)

### Deepslate
- `#25262E`, `#373942`, `#4B4D57`, `#616470`, `#7A7E8C`

### Iron / Steel (Cool Reflective)
- `#363A47` (outline / dark bevel)
- `#596070` (shadow)
- `#868E9E` (midtone)
- `#B8C0CC` (lit plane)
- `#DCE3EB` (highlight)
- `#F5F8FC` (specular glint)

### Gold (Warm Rich Reflective)
- `#5E3410` (outline / deep shadow)
- `#995A14` (shadow)
- `#D48E1C` (base midtone)
- `#F2BE2E` (lit gold)
- `#FCE268` (highlight)
- `#FFF8B8` (specular glint)

### Diamond / Crystal (Vibrant Cyan-Blue)
- `#134A5E` (outline / deep facet)
- `#1E7A8F` (shadow facet)
- `#31B8C2` (base midtone)
- `#66E2E0` (lit facet)
- `#AEF7F2` (highlight)
- `#ECFFFE` (specular glint)

### Emerald (Lush Green Gem)
- `#0B4227`, `#126E3C`, `#1CA854`, `#4CD97B`, `#99F5B1`, `#E5FFEB`

### Red Organic / Apple / Ruby
- `#4A0D19` (bottom outline)
- `#7D1422` (top outline / deep shadow)
- `#B31D29` (shadow)
- `#DF2C32` (base midtone)
- `#F25C54` (lit area)
- `#FF9E8A` (highlight)
- `#FFD9CC` (glint)

### Foliage / Lush Leaves
- `#1B3B22`, `#2A592C`, `#427D36`, `#63A341`, `#8AC44F`

### Copper (Fresh → Oxidized)
- Fresh: `#5C2A1E`, `#8C412B`, `#BA5E3E`, `#DE845B`, `#F2B088`
- Oxidized: `#1D4A47`, `#2E6E66`, `#459686`, `#69BDAA`, `#99DEC9`
