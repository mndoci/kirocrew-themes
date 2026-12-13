#!/usr/bin/env python3
"""Generate every theme pack under themes/ from tools/palettes.py.

Downloads the OFL font faces (Latin subset, woff2) from the Fontsource CDN on
first run and caches them in tools/.cache. Stdlib only.
"""
import json, sys, urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from palettes import THEMES, build  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "tools" / ".cache"
CDN = "https://cdn.jsdelivr.net/fontsource/fonts/{fid}@latest/latin-{w}-normal.woff2"
LIC = "https://cdn.jsdelivr.net/npm/@fontsource/{fid}/LICENSE"


def fetch(url, dest):
    if dest.exists():
        return dest.read_bytes()
    dest.parent.mkdir(parents=True, exist_ok=True)
    data = urllib.request.urlopen(url, timeout=30).read()
    dest.write_bytes(data)
    return data


def overrides(css):
    lh, clh, tr, ft = css["line_height"], css["code_line_height"], css["tracking"], css["features"]
    return f"""/* Typography only. Fonts come from theme.json; they are never set here. */
body {{
  line-height: {lh};
  letter-spacing: {tr};
  font-feature-settings: {ft};
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
}}

.message-bubble {{
  line-height: {lh};
}}

.code-block {{
  line-height: {clh};
  letter-spacing: 0;
}}
"""


def main():
    for t in THEMES:
        d = ROOT / "themes" / t["slug"]
        (d / "styles" / "fonts").mkdir(parents=True, exist_ok=True)
        faces = []
        lic_parts = []
        for role in ("sans", "mono"):
            fam, fid, lic = t["fonts"][role]
            weights = t[f"{role}_weights"]
            for w in weights:
                fname = f"{fid}-{w}.woff2"
                (d / "styles" / "fonts" / fname).write_bytes(fetch(CDN.format(fid=fid, w=w), CACHE / fname))
                faces.append(dict(family=fam, file=fname, weight=w, role=role))
            lic_parts.append(f"=== {fam} ({lic}) ===\n"
                             + fetch(LIC.format(fid=fid), CACHE / f"{fid}.LICENSE").decode("utf-8"))
        manifest = dict(slug=t["slug"], name=t["name"], emoji=t["emoji"], level=1, formatVersion=1,
                        codeTheme=t["codeTheme"], fonts=faces)
        (d / "theme.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        vars_ = build(t["pal"])
        # Both blocks carry the same light palette so the pack stays light in either mode.
        (d / "variables.json").write_text(json.dumps(dict(dark=vars_, light=vars_), indent=2) + "\n")
        (d / "styles" / "overrides.css").write_text(overrides(t["css"]))
        (d / "readme.md").write_text(f"# {t['name']}\n\n{t['blurb']}\n\nInspired by: {t['inspired']}.\n")
        (d / "LICENSE.txt").write_text(
            f"Theme files (theme.json, variables.json, styles/overrides.css, readme.md):\n"
            f"MIT License, Copyright (c) 2026 Deepak. Full text: LICENSE at the repository root.\n\n"
            f"Bundled fonts are licensed separately under the SIL Open Font License 1.1:\n\n"
            + "\n\n".join(lic_parts))
        print("built", t["slug"])


if __name__ == "__main__":
    main()
