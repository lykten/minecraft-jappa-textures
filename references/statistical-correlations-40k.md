# Large-Scale Statistical Correlations & Invariants (40,067 Research Textures)

Empirical laws mined across **40,067** non-utility `research` textures (`9,751` 16×16 items, `8,325` 16×16 tileable blocks, and `1,144` multi-texture families with `>= 4` members). Strictly zero `holdout` access.

---

## 1. The Micro-Dynamics Ratio (`MCR = local_contrast / global_contrast`) — Surface Frequency Spectrum

**CRITICAL CALIBRATION:** `MCR` is **NOT a "Good vs Bad" quality score** — it is a **surface-type & detail-frequency spectrum**! Every band contains excellent textures when matched to the right artistic purpose:

| `MCR = local / global` | Surface Type & Artistic Role | Valid Exemplars (NOT "bad"!) | When it's a mistake |
|---|---|---|---|
| **`0.07 – 0.13`** | **Clean Sci-Fi / Soft-Shaded / Two-Zone** | `AE2` clean minimalist casings (subtle bevel shading + soft edge transitions), `Alex's Mobs phantom_sail` (high contrast between bone trim & soft-draped fabric with close indigo tones) | Only wrong if you want weathered/tactile metal or stone and accidentally paint a flat untextured fill |
| **`0.16 – 0.28`** *(core median `0.22–0.26`)* | **Standard Living JAPPA+ (All 12 Top Mods)** | `Create`, `Malum`, `Ad Astra`, `Supplementaries`, `GregTech Refreshed`, `Vanilla`, `Farmer's Delight` — balanced 3–6 px clusters | — (default target for standard modded blocks & items) |
| **`0.35 – 0.48`** | **Ornate Patterns, Fractures & Woven Energy** | `Botania azulejo` (ceramic mosaic), `BetterNether cincinnasite` (carved labyrinth), `blue_crying` (glowing cracks), `blaze_block` (woven glowing lattice) — high shading & intentional dithering | Only wrong if unintended high-frequency static/noise appears on a supposedly smooth metal/stone surface |

**Actionable Rule:** Choose your target `MCR` by **surface intent**:
- Clean Sci-Fi / soft fabric → `0.08–0.13` (with clean bevel/fold shading!).
- Standard JAPPA+ blocks, casings, items → `0.18–0.26`.
- Ornate tiles, carved patterns, glowing fractures, woven lattices → `0.35–0.46`.

---

## 2. Top 5 Non-Trivial Spearman Correlations

| Correlation Pair | Spearman `r` | Scope | Practical Artistic Law |
|---|---:|---|---|
| `hue_shift_abs ↔ global_contrast` | **`+0.475`** (blocks) / **`+0.360`** (items) | 18,076 tex | **Contrast demands Hue-Shift:** Pushing dark-to-light contrast without rotating hue looks harsh/dead; stronger contrast MUST pair with stronger hue rotation |
| `effective_colors_95 ↔ orphan_ratio` / `mean_cluster_size` | **`+0.572`** / **`-0.552`** | 8,325 blocks | **Color Discipline Protects Clusters:** Bloating color count directly shatters pixel clusters into noisy orphans |
| `sat_shadow_minus_hl ↔ outline_sat_delta` | **`+0.410`** | 9,751 items | **Chromatic Outlines Follow Shadow Saturation:** Saturated shadows pair with rich, hue-saturated outlines — never grey/black outlines |
| `global_contrast ↔ outline_darkness` | **`+0.440`** | 9,751 items | **Proportional Outline Weight:** Soft low-contrast items use soft outlines; dramatic high-contrast items use deep dark outlines |
| `MCR ↔ mean_cluster_size` | **`-0.398`** | 8,325 blocks | **Cluster Size Governs Micro-Dynamics:** Goldilocks `MCR = 0.18–0.26` is physically produced by **medium-large clusters (3–6 px)** |

---

## 3. Family Invariance Hierarchy (1,144 Multi-Texture Families `>= 4` Members)

When creating a **coherent family** (e.g., tool set, stone/wood architectural set, multiblock casing + controller), hold top invariants strictly constant and vary only the bottom ones:

| Metric | Within-Family Cohesion | Rule |
|---|---:|---|
| `effective_colors_95` | **95.4%** (`std ±1.3`) | **LOCK:** Keep palette size nearly identical across all members of a family |
| `dither_ratio` | **89.0%** (`std 0.00`) | **LOCK:** Never mix dithered and clean-clustered textures in one family (modern median dither is `0.0%–1.0%` across ALL materials!) |
| `orphan_ratio` | **83.5%** (`std ±0.04`) | **LOCK:** Keep identical cluster density/cleanliness across the family |
| `light_tl_br` & `hue_shift_abs` | **79.1% / 78.3%** | **LOCK:** Keep light direction and hue-shift temperature logic consistent |
| `global_contrast` & `val_mean` | **65.2% / 66.4%** | **VARY INTENTIONALLY:** Use contrast & brightness to differentiate roles (`front/controller` > `side` > `top/center` > `bottom`) |

---

## 4. Material Hue-Shift & Contrast Baselines (40,067 Textures)

| Material | Median `gCtr` | Median `MCR` | Median `Hue Shift` | Median `Dither` |
|---|---:|---:|---:|---:|
| **Wood** | 74 | 0.25 | **5.2°** (tight, warm-coherent) | 0.4% |
| **Stone** | 76 | 0.25 | **8.6°** (subtle cool-warm shift) | 0.9% |
| **Crystal / Gem** | 144 | 0.26 | **12.2°** (`Sat(Sh-HL) +0.2`) | 0.9% |
| **Glass** | 115 | 0.25 | **13.7°** | 0.0% |
| **Metal** | 136 | 0.25 | **13.9°** | 0.8% |
| **Tech / Multi-Material** | 154 | 0.24 | **42.5°** (cross-temperature casing + glowing core!) | 0.1% |
