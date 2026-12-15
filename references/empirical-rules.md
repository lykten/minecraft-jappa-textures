# Empirical Rules & Holdout Validation Summary (H1–H6)

Derived strictly from `research` (`42,893` analyzed textures) and independently checked on `holdout` (`4,683` unseen textures, `0` family overlap).

| Rule | Principle | Research Evidence | Holdout Check | Confidence & Exceptions |
|---|---|---|---|---|
| **H1** | Compact palette (`7–14` colors, `eff95 <= 12`), low orphans (`< 35%`), rare `#000` (`< 5%`) | Masters: `Ad Astra 8.0`, `Oreganized 8.5`, `Supplementaries 9.9`, `Malum 10.5`, `Farmer's Delight 11.0`, `GT Refreshed 11.6` | **PASS** (`N=3,033`: `12.1` colors, `eff95=10.0`, `orphans=33.0%`, `#000=2.1%`) | High. Multi-material tools/weapons & dense foliage may reach `15–18` colors. |
| **H2** | Items vs Blocks: items have much higher contrast, stronger `TL−BR` light, and dark outlines | Blocks: `ctr 95.1`, `TL−BR +5.1`; Items: `ctr 141.8`, `TL−BR +16.3`, `outline +50.9` | **Borderline PASS/Note**: Block `ctr 96.7 / TL−BR 4.1` vs Item `ctr 132.7 (+36) / TL−BR 9.1 (2.2×) / outline +40.5` | Very High. Exception: framed machine fronts (`ctr ~122–132`). |
| **H3** | Block face contrast hierarchy: `front > side > top > bottom` | `front 121.6 > side 97.2 > top 85.9 > bottom 79.5` | **PASS** (`front 131.6 > side 102.7 > top 89.1 > bottom 71.8`) | High. |
| **H4** | 3-layer tech/industrial casing (bevel + `1 px` AO recess + low-sat center + 1–2 accents) | Visual study across `Create`, `AE2`, `Ad Astra`, `GT Refreshed`, `AA 1.21` | Confirmed in Exp 001 `v3` | High. |
| **H5** | Material signatures via contrast, HueShift, and shadow-highlight saturation delta | `wood` (`ctr 82.7`, `hue 16°`), `stone` (`ctr 86.3`), `metal` (`ctr 134.2`), `crystal` (`ctr 132.1`, `sh-hl +16.9%`), `tech` (`ctr 146.2`, `hue 59.5°`) | **PASS** (`wood 74.8`, `stone 85.7`, `metal 118.0`, `tech 118.5 / hue 45°`, `crystal 126.7 / sh-hl +14.9%`) | High. |
| **H6** | Cohesive compact silhouette (`7–12 px`) for small/crushed items instead of scattered dots | `GTCEu → GT Refreshed` (`crushed`) | Confirmed in Exp 002 `v3` | High. |
