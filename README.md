# KiroCrew Light and Dark Themes

Ten theme packs for the KiroCrew dashboard: five light themes and a dark companion for each. Every pack has its own font pairing, line-height and tracking, and a dark theme shares its light sibling's fonts and type scale exactly.
Of the five designs, two take their cue from Grok's crisp, high-contrast minimalism, and three from Muse's calm, paper-like warmth.
They are original palettes and do not copy either product's assets.

## Install

Requires a KiroCrew build with theme packs (`formatVersion` 1, level 1 packs).

1. Clone this repo, for example to `~/dev/kirocrew-themes`.
2. In the dashboard open **Settings → Display → Install theme**.
3. Paste the path of one theme folder, such as `/home/you/dev/kirocrew-themes/themes/paper-light` or `.../themes/paper-dark`. A `github.com` repo URL also works if the pack sits at the repo root, so for this multi-pack repo use local folder paths.
4. Select the theme in the same panel. Under **Font Family**, choose **Sans** and **Mono** to use the pack's faces. **System** always shows the OS font and cannot be themed.

Install runs KiroCrew's own validator, so a refusal names exactly what to fix. Re-installing overwrites the pack, which is the update path.

Each pack carries one palette in both its `dark` and `light` blocks, so a light pack stays light and a dark pack stays dark whichever mode the dashboard is set to. Dark packs also set both `codeTheme` entries to a dark code scheme.

## Themes

| Theme (folder) | Inspired by | Fonts (sans / mono) | Background | Text | Accent | Body line-height |
|---|---|---|---|---|---|---|
| Signal Light (`signal-light`) | Grok: crisp, neutral | Inter / JetBrains Mono | `#ffffff` | `#1c1c1f` | `#111113` ink | 1.55 |
| Paper Light (`paper-light`) | Muse: warm paper, editorial | Newsreader (serif) / IBM Plex Mono | `#faf6ee` | `#3b342a` | `#8f4a28` terracotta | 1.70 |
| Linen Light (`linen-light`) | Muse: warm greige | Source Sans 3 / Source Code Pro | `#f6f3ee` | `#34312c` | `#0b6563` teal | 1.60 |
| Fog Light (`fog-light`) | Grok: cool, technical | IBM Plex Sans / IBM Plex Mono | `#f5f7fa` | `#1f2937` | `#2150c0` cobalt | 1.58 |
| Sage Light (`sage-light`) | Muse: calm, natural | DM Sans / DM Mono | `#f3f6f0` | `#27302a` | `#2c6a3f` forest | 1.62 |
| Signal Dark (`signal-dark`) | Grok: crisp, neutral | Inter / JetBrains Mono | `#0a0a0b` | `#e4e4e7` | `#f4f4f5` white | 1.55 |
| Paper Dark (`paper-dark`) | Muse: warm paper by lamplight | Newsreader (serif) / IBM Plex Mono | `#1c1813` | `#e6dcc8` | `#e08a5c` copper | 1.70 |
| Linen Dark (`linen-dark`) | Muse: warm charcoal greige | Source Sans 3 / Source Code Pro | `#1a1917` | `#e3e0d8` | `#4cc2bd` teal | 1.60 |
| Fog Dark (`fog-dark`) | Grok: cool, technical | IBM Plex Sans / IBM Plex Mono | `#0f141b` | `#dbe2ec` | `#6b9bff` cobalt | 1.58 |
| Sage Dark (`sage-dark`) | Muse: calm, natural | DM Sans / DM Mono | `#121713` | `#dce5dc` | `#6fcb8a` leaf | 1.62 |

### Typography

- Sans faces ship at weights 400, 500 and 600, matching what the dashboard uses (its bold resolves to 600). Mono ships at 400.
- Fonts are Latin subsets in WOFF2, 20 to 40 KB each. Other scripts fall back to KiroCrew's built-in script fallbacks.
- `styles/overrides.css` applies only what the theme contract allows on `body`, `.message-bubble` and `.code-block`: line-height, letter-spacing, OpenType features (ligatures, kerning, old-style figures for Paper) and font smoothing. Packs cannot set font sizes or font families there, so the size scale is the dashboard's own.
- Paper Light and Paper Dark use a serif for the whole UI, which is a deliberate reading-first choice. Pick Signal, Linen, Fog or Sage (light or dark) if you want a sans interface.

### Contrast

Every text pair meets WCAG AA (4.5:1) and the focus ring meets 3:1. The full table of 57 pairs per theme (all ten themes) is in [CONTRAST.md](CONTRAST.md).

| Theme | Text on bg | Strong text on bg | Muted on bg | Accent link on bg | Button label on accent | Lowest text pair |
|---|---|---|---|---|---|---|
| Signal Light | 17.00 | 21.00 | 6.63 | 18.86 | 18.86 | 4.82 |
| Paper Light | 11.39 | 16.19 | 5.73 | 6.13 | 6.61 | 4.65 |
| Linen Light | 11.70 | 16.01 | 5.68 | 6.21 | 6.87 | 4.63 |
| Fog Light | 13.68 | 17.45 | 5.76 | 6.58 | 7.06 | 4.79 |
| Sage Light | 12.48 | 16.27 | 5.62 | 5.94 | 6.48 | 4.52 |
| Signal Dark | 15.60 | 19.79 | 7.71 | 18.00 | 18.00 | 4.99 |
| Paper Dark | 12.98 | 16.13 | 6.52 | 6.69 | 6.69 | 4.98 |
| Linen Dark | 13.32 | 16.55 | 6.41 | 8.16 | 7.90 | 4.88 |
| Fog Dark | 14.17 | 17.35 | 7.06 | 6.83 | 6.92 | 4.73 |
| Sage Dark | 14.07 | 17.02 | 7.13 | 9.14 | 9.04 | 4.66 |

## Preview

Open `preview.html` in a browser for a static sample of all ten themes with its real fonts and palette. It is an approximation, not the dashboard itself, so check the installed theme there as well.

## Develop

Palettes and type settings live in `tools/palettes.py`. From the repo root:

```
python3 tools/build.py     # regenerate themes/ (downloads fonts from Fontsource on first run)
python3 tools/preview.py   # regenerate preview.html
KIROCREW_SRC=/path/to/kirocrew/src python3 tools/check.py   # validate + contrast, writes CONTRAST.md
```

`check.py` imports KiroCrew's `_validate_theme_dir` (needs Python 3.10+, the version KiroCrew itself requires) and exits non-zero on any validation error or AA failure.
Format reference: `website/docs/theming-contract.md` and `src/kiro_crew/dashboard/theme_validate.py` in the KiroCrew source.

## License

- Theme files (`theme.json`, `variables.json`, `styles/overrides.css`, `readme.md`, `tools/`): MIT, Copyright (c) 2026 Deepak. See [LICENSE](LICENSE). Each pack's `LICENSE.txt` repeats this and adds the font licenses.
- Bundled fonts keep their own licenses, all SIL Open Font License 1.1: Inter, JetBrains Mono, Newsreader, IBM Plex Sans, IBM Plex Mono, Source Sans 3, Source Code Pro, DM Sans, DM Mono. Each pack's `LICENSE.txt` includes the full license text and copyright notices. Font files come from the [Fontsource](https://fontsource.org) packages.
