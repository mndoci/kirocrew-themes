#!/usr/bin/env python3
"""Validate every pack with KiroCrew's own validator and check WCAG contrast.

Usage: KIROCREW_SRC=/path/to/kirocrew/src python3 tools/check.py
Writes CONTRAST.md. Exit 1 on any validation error or AA failure.
"""
import json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, os.environ.get("KIROCREW_SRC", "/home/ec2-user/kirocrew/src"))
from kiro_crew.dashboard.theme_validate import _validate_theme_dir  # noqa: E402


def rgb(c):
    c = c.strip()
    if c.startswith("#"):
        h = c[1:]
        return [int(h[i:i + 2], 16) for i in (0, 2, 4)] + [1.0]
    m = re.match(r"rgba?\(([^)]*)\)", c)
    p = [float(x) for x in m.group(1).split(",")]
    return p[:3] + [p[3] if len(p) > 3 else 1.0]


def over(fg, bg):  # composite fg (maybe translucent) over opaque bg
    r = rgb(fg); b = rgb(bg)
    return [r[i] * r[3] + b[i] * (1 - r[3]) for i in range(3)]


def lum(c):
    def f(x):
        x /= 255
        return x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def pairs(v):
    surf = {"bg": v["--bg"], "card": v["--card"], "hover": v["--bg-hover"], "panel": v["--panel"],
            "bg-accent": v["--bg-accent"]}
    out = []  # (label, fg, bg, min)
    for sn, sc in surf.items():
        out += [(f"text on {sn}", v["--text"], sc, 4.5), (f"text-strong on {sn}", v["--text-strong"], sc, 4.5),
                (f"muted on {sn}", v["--muted"], sc, 4.5), (f"muted-strong on {sn}", v["--muted-strong"], sc, 4.5),
                (f"accent (links) on {sn}", v["--accent"], sc, 4.5)]
    for k in ("ok", "warn", "danger", "info", "aim"):
        for sn in ("bg", "card", "hover"):
            out.append((f"{k} text on {sn}", v[f"--{k}"], surf[sn], 4.5))
    for k in ("accent", "ok", "warn", "danger", "info", "aim"):
        out.append((f"{k}-fg on {k}", v[f"--{k}-fg"], v[f"--{k}"], 4.5))
    out.append(("accent-fg on accent-hover", v["--accent-fg"], v["--accent-hover"], 4.5))
    for k in ("json-key", "json-str", "json-num", "json-bool"):
        out.append((f"{k} on card", v[f"--{k}"], v["--card"], 4.5))
    for k, bgk in (("diff-add-text", "diff-add"), ("diff-del-text", "diff-del"), ("diff-hunk-text", "diff-hunk")):
        out.append((f"{k} on {bgk} over card", v[f"--{k}"], tuple(over(v[f"--{bgk}"], v["--card"])), 4.5))
    out.append(("accent on accent-subtle over bg", v["--accent"], tuple(over(v["--accent-subtle"], v["--bg"])), 4.5))
    out.append(("focus ring vs bg (non-text)", v["--ring"], v["--bg"], 3.0))
    out.append(("border-strong vs bg (non-text)", v["--border-strong"], v["--bg"], 1.0))  # informational
    return out


def val(x):
    return x if isinstance(x, (list, tuple)) else rgb(x)[:3]


def main():
    fail = 0
    md = ["# Contrast report", "", "WCAG 2.x ratios computed by `tools/check.py`. Text needs 4.5:1 (AA); focus ring 3:1.", ""]
    for d in sorted((ROOT / "themes").iterdir()):
        summary, err = _validate_theme_dir(d, installing=True)
        print(f"{d.name}: {'VALID' if not err else 'INVALID ' + err}")
        fail += bool(err)
        v = json.loads((d / "variables.json").read_text())
        assert v["dark"] == v["light"]
        v = v["light"]
        rows = pairs(v)
        md += [f"## {d.name}", "", "| Pair | Ratio | Min | Result |", "|---|---|---|---|"]
        worst = 99
        for label, fg, bg, mn in rows:
            r = ratio(val(fg), val(bg))
            ok = r >= mn
            if mn > 1.0:
                worst = min(worst, r)
            fail += (not ok)
            md.append(f"| {label} | {r:.2f} | {mn} | {'pass' if ok else 'FAIL'} |")
            if not ok:
                print(f"  FAIL {label}: {r:.2f}")
        md.append("")
        print(f"  {len(rows)} pairs, lowest {worst:.2f}")
    (ROOT / "CONTRAST.md").write_text("\n".join(md))
    sys.exit(1 if fail else 0)


main()
