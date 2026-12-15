# Craft Nuances: Color Ramp Rhythm, S-Curve Saturation, Diagonal AA & Sel-Out

Distilled from visually studying **391 fresh unseen textures** (`N01`–`N04`) and dissecting **50 12× masters with full sorted HSV color-ramp bars** (`NA01`–`NA06`, `NA08`).

---

## 1. Color Ramp Rhythm & S-Curve Saturation

Every cohesive material ramp uses **4–6 steps per material** (a 2-material 16×16 item totals **10–14 colors**):

- **Value Step Rhythm:**
  - Shadow → midtone steps rise evenly (`+12–18% V` per step).
  - **Specular Jump (Metals, Crystals, Glass):** Final highlight makes a crisp jump to **`V = 92–100%`, `S = 0–17%`** (near-white cool/creamy glint).
  - **Matte Cap (Leather, Wood, Cloth, Stone):** Brightest pixel **STOPS at `V = 67–85%`, `S = 27–40%`** — never pure white!
- **S-Curve Saturation:** Saturation **peaks in the midtone / upper-shadow (`60–90%`)**, drops sharply in the bright specular (`0–17%`), and shifts hue into deep shadow (`45–85%`). Never keep flat saturation across all ramp steps.

---

## 2. Diagonal Blades, Tools & Zero-Jaggy Anti-Aliasing

Observed on `AE2 certus_quartz_sword`, `Farmer's Delight golden_knife`, `BetterEnd thallasium_sword`, `Naturalist tooth_dagger`, `Vanilla golden_axe`:

- **Asymmetric Blade Lighting (Razor Sharpness):** Paint the **top-left cutting edge** with the brightest 1–2 tones running cleanly along the 45° diagonal; drop the **bottom-right spine** 2–3 steps darker to give instant bevel depth.
- **Internal Anti-Aliasing (AA):** Place **1–2 midtone bridge pixels** inside concave junctions (blade-to-crossguard crooks, axe curves) to eliminate jagged black notches without blurring the outer silhouette.
- **16×16 Handle-to-Head Proportion:** Keep wooden/metal handles compact (**4–5 diagonal pixels** at bottom-left with a 2-tone diagonal wrap/rib), dedicating **9–11 diagonal pixels** to the hero blade or tool head.

---

## 3. Selective Colored Outlines (`Sel-Out`) & Glass Rim Rules

Observed on `Create goggles`, `Malum strange_crystal`, `Supplementaries lime`, `GregTechCEu invar_lighter`, `BetterEnd thallasium_spear`:

- **Lit vs Shadow Outline Split:** Never wrap an item in uniform dark/black pixels. Make the **top-left lit outline 2–3 steps lighter** (warm mid-dark tone matching the surface) and drop the **bottom-right shadow outline** to the deepest hue-shifted shadow (`V = 9–25%`, `S = 44–92%`).
- **Glass & Vials (Zero Black Outline):** Wrap glass bottles/flasks in a **pale sky-blue rim (`H210° S14% V95%`)** on top-left and **medium steel-blue (`H210° S50% V60%`)** on bottom-right, with crisp white 1–2 px internal speculars.

---

## 4. Multi-Material Contact Seams

Observed on `Create goggles`, `Let's Do scarecrow`, `Biomancy acolyte_armor_boots`, `GregTechCEu iv_emitter`:

- Wherever **two distinct materials meet** (brass rim ↔ leather strap, cork ↔ glass neck, cloth ↔ armor trim), paint a **`1 px` darker contact-shadow seam** on the recessed/lower material so bright midtones never bleed together.
