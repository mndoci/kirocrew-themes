# KiroCrew Light Themes

Five light theme packs for the KiroCrew dashboard, each with its own font pairing, line-height and tracking.
Two take their cue from Grok's crisp, high-contrast minimalism, and three from Muse's calm, paper-like warmth.
They are original palettes and do not copy either product's assets.

## Install

Requires a KiroCrew build with theme packs (`formatVersion` 1, level 1 packs).

1. Clone this repo, for example to `~/dev/kirocrew-themes`.
2. In the dashboard open **Settings → Display → Install theme**.
3. Paste the path of one theme folder, such as `/home/you/dev/kirocrew-themes/themes/paper-light`. A `github.com` repo URL also works if the pack sits at the repo root, so for this multi-pack repo use local folder paths.
4. Select the theme in the same panel. Under **Font Family**, choose **Sans** and **Mono** to use the pack's faces. **System** always shows the OS font and cannot be themed.

Install runs KiroCrew's own validator, so a refusal names exactly what to fix. Re-installing overwrites the pack, which is the update path.

Each pack carries the same light palette in both its `dark` and `light` blocks, so it stays light when the dashboard is set to dark mode.

## Themes

| Theme (folder) | Inspired by | Fonts (sans / mono) | Background | Text | Accent | Body line-height |
|---|---|---|---|---|---|---|
| Signal Light (`signal-light`) | Grok: crisp, neutral | Inter / JetBrains Mono | `#ffffff` | `#1c1c1f` | `#111113` ink | 1.55 |
| Paper Light (`paper-light`) | Muse: warm paper, editorial | Newsreader (serif) / IBM Plex Mono | `#faf6ee` | `#3b342a` | `#8f4a28` terracotta | 1.70 |
| Linen Light (`linen-light`) | Muse: warm greige | Source Sans 3 / Source Code Pro | `#f6f3ee` | `#34312c` | `#0b6563` teal | 1.60 |
| Fog Light (`fog-light`) | Grok: cool, technical | IBM Plex Sans / IBM Plex Mono | `#f5f7fa` | `#1f2937` | `#2150c0` cobalt | 1.58 |
| Sage Light (`sage-light`) | Muse: calm, natural | DM Sans / DM Mono | `#f3f6f0` | `#27302a` | `#2c6a3f` forest | 1.62 |

### Typography

- Sans faces ship at weights 400, 500 and 600, matching what the dashboard uses (its bold resolves to 600). Mono ships at 400.
- Fonts are Latin subsets in WOFF2, 20 to 40 KB each. Other scripts fall back to KiroCrew's built-in script fallbacks.
- `styles/overrides.css` applies only what the theme contract allows on `body`, `.message-bubble` and `.code-block`: line-height, letter-spacing, OpenType features (ligatures, kerning, old-style figures for Paper) and font smoothing. Packs cannot set font sizes or font families there, so the size scale is the dashboard's own.
- Paper Light uses a serif for the whole UI, which is a deliberate reading-first choice. Pick Signal, Linen, Fog or Sage if you want a sans interface.

### Contrast

Every text pair meets WCAG AA (4.5:1) and the focus ring meets 3:1. The full table of 57 pairs per theme is in [CONTRAST.md](CONTRAST.md).

| Theme | Text on bg | Strong text on bg | Muted on bg | Accent link on bg | Button label on accent | Lowest text pair |
|---|---|---|---|---|---|---|
| Signal Light | 17.00 | 21.00 | 6.63 | 18.86 | 18.86 | 4.82 |
| Paper Light | 11.39 | 16.19 | 5.73 | 6.13 | 6.61 | 4.65 |
| Linen Light | 11.70 | 16.01 | 5.68 | 6.21 | 6.87 | 4.63 |
| Fog Light | 13.68 | 17.45 | 5.76 | 6.58 | 7.06 | 4.79 |
| Sage Light | 12.48 | 16.27 | 5.62 | 5.94 | 6.48 | 4.52 |

## Preview

Open `preview.html` in a browser for a static sample of each theme with its real fonts and palette. It is an approximation, not the dashboard itself, so check the installed theme there as well.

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

- Theme files (`theme.json`, `variables.json`, `styles/overrides.css`, `readme.md`, `tools/`): MIT. The repo owner may change this before publishing.
- Bundled fonts keep their own licenses, all SIL Open Font License 1.1: Inter, JetBrains Mono, Newsreader, IBM Plex Sans, IBM Plex Mono, Source Sans 3, Source Code Pro, DM Sans, DM Mono. Each pack's `LICENSE.txt` includes the full license text and copyright notices. Font files come from the [Fontsource](https://fontsource.org) packages.
