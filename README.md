# Minecraft Jappa-Style Texture Artist Skill

An AI agent skill + zero-dependency Python pixel-art toolkit for drawing authentic **Mojang / Jappa-style (vanilla 1.14+)** and **mod-grade** Minecraft textures — items, seamless blocks, framed tech machines, and Box-UV mob sheets.

## Showcase Examples

### Latest v3.15 Showcase (3 Original 3D JSON Models + `1.00×` UV Atlases & Rotation Support)
| Arcane Astrolabe Pedestal (`32×32` UV, `45°` Crystal) | Brass Steam Lantern Stand (`32×32` UV, `10` Cuboids) | Alchemical Alembic Rig (`64×64` UV, Twin-Vessel) |
| :---: | :---: | :---: |
| ![Arcane Pedestal 3D](examples/previews/arcane_pedestal_3d_preview.png) | ![Brass Lantern 3D](examples/previews/brass_lantern_3d_preview.png) | ![Alchemical Alembic 3D](examples/previews/alchemical_alembic_3d_preview.png) |
| [`arcane_pedestal.json`](examples/arcane_pedestal.json) · [`UV`](examples/arcane_pedestal_uv.png) | [`brass_lantern.json`](examples/brass_lantern.json) · [`UV`](examples/brass_lantern_uv.png) | [`alchemical_alembic.json`](examples/alchemical_alembic.json) · [`UV`](examples/alchemical_alembic_uv.png) |

### v3.11 Showcase (Multi-Face Machine w/ Glow Spill & Live 3D Animated Block)
| Aetherial Kiln (`Top / Side / Front Off & On` + `1 px` Glow Spill) | Runic Prism Relay (8-Frame `.mcmeta` Animated 3D Block) |
| :---: | :---: |
| ![Aetherial Kiln 3D](examples/previews/aetherial_kiln_3d_preview.png) | ![Runic Prism Relay 3D GIF](examples/previews/runic_prism_relay_3d.gif) |
| [`top`](examples/aetherial_kiln_top.png) · [`side`](examples/aetherial_kiln_side.png) · [`front`](examples/aetherial_kiln_front.png) · [`front_on`](examples/aetherial_kiln_front_on.png) | [`runic_prism_relay.png`](examples/runic_prism_relay.png) · [`.mcmeta`](examples/runic_prism_relay.png.mcmeta) |

### v3.8 Showcase (Weapons, Armor, Seamless `3×3` Bricks & 3D Asymmetric Machine)
| Froststeel Halberd (`16×16`) | Starlight Ward Chestplate (`16×16`) | Pastel Travertine Bricks (`3×3` Seamless) | Steam Extractor (3D JSON + `64×64` UV) |
| :---: | :---: | :---: | :---: |
| ![Froststeel Halberd](examples/previews/froststeel_halberd_preview.png) | ![Starlight Ward Chestplate](examples/previews/starlight_ward_chestplate_preview.png) | ![Pastel Travertine Bricks 3x3](examples/previews/pastel_travertine_bricks_preview.png) | ![Steam Extractor 3D](examples/previews/steam_extractor_3d_preview.png) |
| [`froststeel_halberd.png`](examples/froststeel_halberd.png) | [`starlight_ward_chestplate.png`](examples/starlight_ward_chestplate.png) | [`pastel_travertine_bricks.png`](examples/pastel_travertine_bricks.png) | [`steam_extractor.json`](examples/steam_extractor.json) · [`UV`](examples/steam_extractor_uv.png) |

### v3.3 Gold Standard Showcase (`16×16` Items & 9-Cuboid 3D JSON Model + `32×32` `1.00×` UV)
| Cryo Resonator Core (`16×16`) | Chronicle of Frost (`16×16` Book) | Aether Condenser (3D JSON + `32×32` UV) |
| :---: | :---: | :---: |
| ![Cryo Resonator Core](examples/previews/cryo_resonator_core_preview.png) | ![Chronicle of Frost](examples/previews/chronicle_of_frost_preview.png) | ![Aether Condenser 3D](examples/previews/aether_condenser_3d_preview.png) |
| [`cryo_resonator_core.png`](examples/cryo_resonator_core.png) | [`chronicle_of_frost.png`](examples/chronicle_of_frost.png) | [`aether_condenser.json`](examples/aether_condenser.json) · [`UV`](examples/aether_condenser_uv.png) |

### Items (Gems, Tools, Magic, Tech & Organic)
![Item Textures Showcase](examples/showcase_items.png)

### Blocks, Tech Machines & Box-UV Mobs
![Blocks & Mobs Showcase](examples/showcase_blocks_mobs.png)

### Inspection Previews (Inventory Slot / 3×3 Tiling / 3D Isometric / Grayscale Value Check)
| Crimson Arcane Solar Panel (Top + Side) | Astral Decanter (v2.3) | 32×32 Astral Reaper Scythe (v2.4) |
| :---: | :---: | :---: |
| ![Crimson Solar Panel Preview](examples/previews/crimson_solar_panel_preview.png) | ![Astral Decanter Preview](examples/previews/astral_decanter_preview.png) | ![Astral Reaper Scythe 32x Preview](examples/previews/astral_reaper_scythe_32x_preview.png) |

| Void Flamberge (v2.3) | Tome of Embers (v2.4) | Create-Style Brass Gearbox |
| :---: | :---: | :---: |
| ![Void Flamberge Preview](examples/previews/void_flamberge_preview.png) | ![Tome of Embers Preview](examples/previews/tome_of_embers_preview.png) | ![Brass Gearbox Preview](examples/previews/create_brass_gearbox_preview.png) |

### 8-Frame Animated Block (`16×128` + `.png.mcmeta`)
| Live Animation (8× nearest) | 8-Frame Strip Preview |
| :---: | :---: |
| ![Arcane Flux Core Live Animation](examples/previews/arcane_flux_core_anim.gif) | ![Arcane Flux Core 8-Frame Animation Preview](examples/previews/arcane_flux_core_anim_preview.png) |

## What's Inside

- [`SKILL.md`](SKILL.md) — Compact v2.1 Progressive Disclosure router + core JAPPA+ pixel-craft laws, empirical rules, and mandatory visual critique loop.
- [`references/category-anatomy-500.md`](references/category-anatomy-500.md) — Category-by-category silhouette, outline, perspective, and shading recipes distilled from visual study of **500 modded textures** + **16 pixel-by-pixel 12× masters**.
- [`references/pixel-craft-laws.md`](references/pixel-craft-laws.md) — Concrete anti-programmer-art craft laws (Anti-CSS-Box casings, Angular Crystal Planes, Anti-Copy-Paste Masonry, Modernization recipe).
- [`references/empirical-rules.md`](references/empirical-rules.md) — Validated H1–H6 quantitative rules from **53,237 indexed mod textures** (independently checked on an untouched `holdout` split).
- [`references/art-directions-guide.md`](references/art-directions-guide.md) — Measured color/contrast/HueShift targets for 10 art directions (`Vanilla+`, `Industrial`, `Technology`, `Magic`, `Organic`, `Nature`, `Food`, `Minerals`, `Decorative`, `Modernization`).
- [`scripts/ref_search.py`](scripts/ref_search.py) — Local SQLite reference search engine (set `MC_TEX_DB` or `--db` to your local index) with 4× contact sheet & palette export.
- [`CHANGELOG.md`](CHANGELOG.md) — Full v1 → v2.1 evolution log.
- [`references/sources-digest.md`](references/sources-digest.md) — Synthesized notes from the Blockbench Style Guide, Plantkillable's item/block/mob guides, The Pixel Bleed, BB Academy, Scuttle Crab timelapse, and SirIkaros.
- [`references/color-theory-and-palettes.md`](references/color-theory-and-palettes.md) — HSV hue-shifting math and ready-to-use vanilla Jappa ramps.
- [`references/materials-guide.md`](references/materials-guide.md) — Rendering recipes for wood, stone, metal, gems/ores, organic/food, foliage, glass, and fabric.
- [`references/asset-types.md`](references/asset-types.md) — Rules for 16×16 items, seamless blocks, and Box-UV entity textures.
- [`references/modded-tech-styles.md`](references/modded-tech-styles.md) — Quantitative & visual study of real textures from **Create**, **Applied Energistics 2**, **Oritech**, and **Modern Industrialization / Industrial Upgrade**.
- [`scripts/mc_tex.py`](scripts/mc_tex.py) — Zero-dependency pure Python 3 CLI toolkit:
  - `ramp` — generate hue-shifted Jappa ramps (`--metal`, `--matte`)
  - `render` — compile JSON pixel grids to native RGBA PNGs + inspection preview sheets + automated style audit
  - `analyze` — inspect any reference PNG (palette, color count, luminance spread, HSV saturation curve, light direction)
  - `template` — generate face-marked Box-UV mob grids
  - `sheet` — combine multiple textures into an upscaled showcase sheet
- [`examples/`](examples/) — 18 ready-to-use PNG textures, JSON specs, and inspection previews.

## Quick Start

```bash
# Generate a hue-shifted starting palette
python scripts/mc_tex.py ramp --hex "#D69C40" --steps 5 --metal

# Render a JSON texture spec to PNG + inspection preview + style audit
python scripts/mc_tex.py render examples/specs/create_brass_gearbox.json \
  --out out/create_brass_gearbox.png \
  --preview out/create_brass_gearbox_preview.png

# Analyze any vanilla or modded reference PNG
python scripts/mc_tex.py analyze examples/textures/create_brass_gearbox.png
```

## Installing as an Agent Skill

Copy this folder into your agent's skills directory (for example `~/.gemini/config/skills/minecraft-jappa-textures/` or `.claude/skills/minecraft-jappa-textures/`).

## License

MIT
