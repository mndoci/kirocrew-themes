#!/usr/bin/env python3
"""Generate preview.html: a static page showing every theme with its real fonts and palette."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
faces, cards = [], []
for d in sorted((ROOT / "themes").iterdir()):
    m = json.loads((d / "theme.json").read_text())
    v = json.loads((d / "variables.json").read_text())["light"]
    ov = (d / "styles" / "overrides.css").read_text()
    lh = ov.split("line-height:")[1].split(";")[0].strip()
    sans = next(f["family"] for f in m["fonts"] if f["role"] == "sans")
    mono = next(f["family"] for f in m["fonts"] if f["role"] == "mono")
    for f in m["fonts"]:
        fam = f"{m['slug']}-{f['role']}"
        faces.append(f"@font-face{{font-family:'{fam}';font-weight:{f['weight']};src:url('themes/{d.name}/styles/fonts/{f['file']}') format('woff2')}}")
    s = m["slug"]
    css = ";".join(f"{k}:{x}" for k, x in v.items() if k in ("--bg","--card","--text","--text-strong","--muted","--border","--accent","--accent-fg","--bg-hover"))
    cards.append(f"""<section style="{css};background:var(--bg);color:var(--text);font-family:'{s}-sans',sans-serif;line-height:{lh}">
<h2 style="color:var(--text-strong);font-weight:600;margin:0 0 4px">{m['name']}</h2>
<p style="color:var(--muted);margin:0 0 14px">{sans} + {mono}</p>
<div style="background:var(--card);border:1px solid var(--border);border-radius:10px;padding:14px 16px">
<p style="margin:0 0 8px">Ask the crew to review the open pull request and summarise what changed. <a style="color:var(--accent)" href="#">See the diff</a></p>
<code style="font-family:'{s}-mono',monospace;background:var(--bg-hover);padding:2px 6px;border-radius:4px;font-size:.9em">git switch -c feature/theme</code>
</div>
<p style="margin:14px 0 0"><button style="background:var(--accent);color:var(--accent-fg);border:0;border-radius:8px;padding:8px 16px;font:500 14px '{s}-sans',sans-serif">Run task</button></p>
<div style="display:flex;gap:6px;margin-top:14px">{''.join(f'<i style="width:28px;height:28px;border-radius:6px;border:1px solid var(--border);background:{v[k]}" title="{k}"></i>' for k in ("--bg","--bg-hover","--card","--border-strong","--muted","--text","--accent"))}</div>
</section>""")
(ROOT / "preview.html").write_text(f"""<!doctype html><meta charset="utf-8"><title>KiroCrew themes (light and dark)</title>
<style>{''.join(faces)}
body{{margin:0;padding:24px;background:#888;display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:16px;font-size:15px}}
section{{padding:24px;border-radius:14px}}</style>
{''.join(cards)}
""")
