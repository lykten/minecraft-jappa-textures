# Micro-Shading & Exact HSV Material Physics (303 Pixel-Grid Masters)

Measured directly from 72 new 12× micro-anatomy masters (`DA01`–`DA08`, cumulative **~2,910 visually studied textures** & **303 pixel-grid masters**) with exact `Shadow (Sh)` → `Highlight (Hl)` HSV endpoints.

## Exact Shadow → Highlight HSV Endpoints by Material

| Material | Exemplar Masters | Shadow (`Sh`) HSV | Highlight (`Hl`) HSV | Key Micro-Shading Law |
|---|---|---|---|---|
| **Gold / Brass** | `Create Brass`, `Eidolon Gold`, `Malum Hallowed Gold`, `Oreganized Electrum` | `H349°–10°`, `S59–79%`, `V25–45%` | `H49°–60°`, `S7–22%`, `V94–100%` | **Shift shadows all the way to red/maroon-rust**, never grey-brown; highlights go pale creamy ivory-yellow. |
| **Steel / Silver** | `GregTech Steel`, `Create Industrial Iron`, `Ad Astra` | `H186°–240°`, `S15–25%`, `V15–29%` | `H208°–240°`, `S1–11%`, `V88–96%` | Cool blue-cyan shadow base; highlights drop saturation to crisp icy mist (`S < 12%`). |
| **Gems / Crystals** | `Ars Source Gem`, `Eidolon Soul`, `Galosphere Pink Salt`, `AE2 Certus` | `S52–86%`, `V34–65%` | `H17°–50°`, `S0–10%`, `V99–100%` | **Extreme saturation drop** from shadow (`S60–85%`) to highlight (`S0–10%`); shift shadow hue cool, highlight warm-white. |
| **Gourmet Food** | `Farmer's Delight Bacon Sandwich`, `Cookie`, `Let's Do Pasta` | `H0°–10°`, `S52–96%`, `V28–50%` | `H28°–42°`, `S12–44%`, `V87–100%` | **Never use grey-brown for food shadows** — shift shadows to rich roasted crimson-umber (`H0°–10°`, high sat) for appetizing warmth. |
| **Glass & Drinks** | `Create Builder's Tea`, `Let's Do Beer/Wine`, `Botania Flask` | Cool tint (`H210°–276°`, `S20–36%`) | Pale sky-blue rim (`H210° S14% V90%`) | Pale sky-blue `1 px` glass rim wraps vivid warm/emerald liquid; zero black outline on glass lips. |
| **Carved Stone / Pillars** | `Quark Limestone Pillar`, `Create Ochrum`, `Team Abnormals Chiseled` | `S22–52%`, `V21–45%` | `S14–42%`, `V67–88%` | Recessed carvings put a `1 px` dark shadow along the **top-left** inner edge of the groove and a `1 px` bright catch-light along the **bottom-right** lip of the recess. |
| **Leather & Cloth** | `Alex's Caves Book`, `Let's Do Hat`, `Eidolon Cloak`, `Malum Pouch` | `H320°–10°`, `S40–70%`, `V12–25%` | Warm tan/crimson (`S25–45%`, `V60–80%`) | Break flat leather with diagonal shading + `2 px` folds/stitching + contrasting brass/silver clasps or buckles. |

## User-Calibrated Pastel Metallic Brass vs Copper (`exp009` v6–v8)

- **Never darken shadows straight toward black** — always rotate hue along the color wheel while preserving saturation!
- **Brass vs Copper vs Muddy Olive:**
  - Stopping brass shadows at `H23°` looks **muddy/olive**.
  - Pushing brass shadows all the way to `H5°` reads as **red copper**, not brass.
  - **Exact Pastel Metallic Brass Sweet Spot:** `H50°` ivory (`#FCF4CA`) → `H43°` (`#EDCE82`) → `H35°` (`#D6A054`) → `H25°` (`#B36E3B`) → **`H14°` warm bronze-red shadow (`#87412B`)**.
- **Measured Golden Hue-Shift Band (`DS02` 12× Masters):** High-craft modded items (`Create copper_diving_helmet +25°`, `Ars shapers_focus +28°`, `AE2 calculation_processor -28°`, `Galosphere opal_flakes -27°`, `Create blaze_cake +34°`) consistently rotate **`|ΔH| = 24°–35°`** from shadow to highlight.
- **Seamless `3×3` Forged Metal Blocks (`DS01`):** Use **vertical or horizontal brushed grain** (`Create zinc_block`, `andesite_block`, `Ad Astra steel_block`, `ad_astra: 3`) rather than edge-breaking diagonals, and keep outer borders calm mid-dark (`ΔV ≈ 20–30%`, never near-black) so 4-block corners fuse cleanly into unified architectural studs.
