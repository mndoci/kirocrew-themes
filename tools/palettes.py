"""Palette + typography source of truth for the theme pack (five light, five dark).

Every colour is a hex string (or rgba() for the *-subtle / diff / shadow
tokens), so KiroCrew's derivation can read --bg and --text.
"""

SHADOWS_DARK = {
    "--shadow-sm": "0 1px 2px rgba(0,0,0,.4)",
    "--shadow-md": "0 4px 12px rgba(0,0,0,.45),0 0 0 1px rgba(255,255,255,.05)",
    "--shadow-lg": "0 12px 28px rgba(0,0,0,.55)",
}

SHADOWS = {
    "--shadow-sm": "0 1px 2px rgba(0,0,0,.06)",
    "--shadow-md": "0 4px 12px rgba(0,0,0,.08),0 0 0 1px rgba(0,0,0,.04)",
    "--shadow-lg": "0 12px 28px rgba(0,0,0,.12)",
}


def rgba(hex_, a):
    h = hex_.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{round(a, 3)})"


def build(p):
    """Expand a compact palette spec into the full allowlisted variable set."""
    dk = p.get("dark", False)
    fg = p.get("status_fg", "#ffffff")  # label colour on solid ok/warn/danger/info/aim fills
    sub = 1.6 if dk else 1.0  # dark surfaces need stronger tints to read
    v = {
        "--bg": p["bg"], "--bg-accent": p["bg_accent"], "--bg-elevated": p["elevated"],
        "--bg-hover": p["hover"], "--card": p["card"], "--card-fg": p["strong"],
        "--card-hl": ("rgba(255,255,255,.04)" if dk else "rgba(0,0,0,.03)"), "--panel": p["panel"], "--panel-strong": p["bg_accent"],
        "--chrome": p["panel"],
        "--text": p["text"], "--text-strong": p["strong"], "--muted": p["muted"],
        "--muted-strong": p["muted_strong"], "--muted-fg": p["card"],
        "--border": p["border"], "--border-strong": p["border_strong"],
        "--border-hover": p["border_hover"],
        "--accent": p["accent"], "--accent-fg": p.get("accent_fg", "#ffffff"),
        "--accent-hover": p["accent_hover"], "--accent-subtle": rgba(p["accent"], 0.1*sub),
        "--accent-glow": rgba(p["accent"], min(0.16*sub, 1)), "--ring": p["accent"],
        "--ok": p["ok"], "--ok-fg": fg, "--ok-subtle": rgba(p["ok"], 0.1*sub),
        "--warn": p["warn"], "--warn-fg": fg, "--warn-subtle": rgba(p["warn"], 0.1*sub),
        "--danger": p["danger"], "--danger-fg": fg, "--danger-subtle": rgba(p["danger"], 0.1*sub),
        "--info": p["info"], "--info-fg": fg,
        "--aim": p["aim"], "--aim-fg": fg, "--aim-subtle": rgba(p["aim"], 0.1*sub),
        "--clarify": p["warn"], "--clarify-subtle": rgba(p["warn"], 0.06*sub),
        "--json-key": p["json"][0], "--json-str": p["json"][1],
        "--json-num": p["json"][2], "--json-bool": p["json"][3],
        "--diff-add": rgba(p["ok"], 0.12*sub), "--diff-add-text": p["ok"],
        "--diff-del": rgba(p["danger"], 0.12*sub), "--diff-del-text": p["danger"],
        "--diff-hunk": rgba(p["accent"], 0.1*sub), "--diff-hunk-text": p["strong"],
        "--diff-meta-text": p["strong"],
        "--term-magenta": p["aim"], "--term-cyan": p["info"],
        "--term-bg": p["card"], "--term-fg": p["text"], "--term-cursor": p["accent"],
        "--term-selection": rgba(p["accent"], 0.18*sub),
    }
    v.update(SHADOWS_DARK if dk else SHADOWS)
    return v


# type: line-height / tracking applied through overrides.css; weights via fonts.
THEMES = [
    dict(
        slug="signal-light", name="Signal Light", emoji="⚪",
        blurb="Crisp, high-contrast and neutral. Pure white, ink-black text, one monochrome accent.",
        inspired="Grok-style minimalism",
        fonts=dict(sans=("Inter", "inter", "SIL OFL 1.1"), mono=("JetBrains Mono", "jetbrains-mono", "SIL OFL 1.1")),
        sans_weights=(400, 500, 600), mono_weights=(400,),
        css=dict(line_height="1.55", code_line_height="1.5", tracking="-0.006em",
                 features="'cv11','ss03'"),
        pal=dict(bg="#ffffff", bg_accent="#f6f6f7", elevated="#ffffff", hover="#efeff1",
                 card="#ffffff", panel="#fafafa", text="#1c1c1f", strong="#000000",
                 muted="#5c5c63", muted_strong="#3f3f46", border="#e4e4e7",
                 border_strong="#d0d0d5", border_hover="#8e8e96",
                 accent="#111113", accent_hover="#3a3a40",
                 ok="#126a36", warn="#92580a", danger="#c2261f", info="#0b6a8f", aim="#6d28d9",
                 json=("#1d4ed8", "#b42318", "#047857", "#6d28d9")),
        codeTheme=dict(dark="github-dark", light="github-light"),
    ),
    dict(
        slug="paper-light", name="Paper Light", emoji="📜",
        blurb="Calm, paper-like and warm. Cream page, umber ink, terracotta accent, a serif reading face.",
        inspired="Muse-style editorial calm",
        fonts=dict(sans=("Newsreader", "newsreader", "SIL OFL 1.1"), mono=("IBM Plex Mono", "ibm-plex-mono", "SIL OFL 1.1")),
        sans_weights=(400, 500, 600), mono_weights=(400,),
        css=dict(line_height="1.7", code_line_height="1.55", tracking="0.003em",
                 features="'liga','onum'"),
        pal=dict(bg="#faf6ee", bg_accent="#f2ebdc", elevated="#fffdf8", hover="#ece3d0",
                 card="#fffdf8", panel="#f6f0e3", text="#3b342a", strong="#1e1912",
                 muted="#6a604f", muted_strong="#4d4538", border="#e6dcc8",
                 border_strong="#d6c9ad", border_hover="#9a8c70",
                 accent="#8f4a28", accent_hover="#a85c37",
                 ok="#2f6b3a", warn="#8a5a00", danger="#a8321f", info="#1f6178", aim="#6b3f8f",
                 json=("#7a3b17", "#8a2d2d", "#2f6b3a", "#4a3f8f")),
        codeTheme=dict(dark="one-dark-pro", light="one-light"),
    ),
    dict(
        slug="linen-light", name="Linen Light", emoji="🧵",
        blurb="Soft greige neutrals with a deep teal accent and a friendly humanist sans.",
        inspired="Muse-style warm neutrals, sans pairing",
        fonts=dict(sans=("Source Sans 3", "source-sans-3", "SIL OFL 1.1"), mono=("Source Code Pro", "source-code-pro", "SIL OFL 1.1")),
        sans_weights=(400, 500, 600), mono_weights=(400,),
        css=dict(line_height="1.6", code_line_height="1.5", tracking="0em",
                 features="'kern','liga'"),
        pal=dict(bg="#f6f3ee", bg_accent="#eeeae2", elevated="#fdfcfa", hover="#e8e3d9",
                 card="#fdfcfa", panel="#f2eee8", text="#34312c", strong="#1a1815",
                 muted="#62605a", muted_strong="#47443f", border="#e2ddd2",
                 border_strong="#d0c9ba", border_hover="#8f8a7d",
                 accent="#0b6563", accent_hover="#0f7a77",
                 ok="#2b6a3b", warn="#8a5a00", danger="#b3261e", info="#0b6a8f", aim="#6b46a8",
                 json=("#0b5563", "#9a3412", "#2b6a3b", "#5b3fa0")),
        codeTheme=dict(dark="one-dark-pro", light="one-light"),
    ),
    dict(
        slug="fog-light", name="Fog Light", emoji="🌫️",
        blurb="Cool blue-grey, technical and clear. IBM Plex Sans and Mono with a cobalt accent.",
        inspired="Grok-style clarity, cooler palette",
        fonts=dict(sans=("IBM Plex Sans", "ibm-plex-sans", "SIL OFL 1.1"), mono=("IBM Plex Mono", "ibm-plex-mono", "SIL OFL 1.1")),
        sans_weights=(400, 500, 600), mono_weights=(400,),
        css=dict(line_height="1.58", code_line_height="1.5", tracking="0em",
                 features="'kern','liga'"),
        pal=dict(bg="#f5f7fa", bg_accent="#eceff4", elevated="#ffffff", hover="#e4e9f0",
                 card="#ffffff", panel="#f0f3f8", text="#1f2937", strong="#0b1220",
                 muted="#576273", muted_strong="#3b4657", border="#dfe4ec",
                 border_strong="#c9d1dd", border_hover="#7d8aa0",
                 accent="#2150c0", accent_hover="#2f63df",
                 ok="#16743a", warn="#8f5200", danger="#bf2a2a", info="#0b6a8f", aim="#6d3fc4",
                 json=("#1d4ed8", "#a8341f", "#0f766e", "#6d3fc4")),
        codeTheme=dict(dark="github-dark", light="github-light"),
    ),
    dict(
        slug="sage-light", name="Sage Light", emoji="🌿",
        blurb="Quiet green-tinted paper, forest accent, rounded geometric DM Sans.",
        inspired="Muse-style calm, natural palette",
        fonts=dict(sans=("DM Sans", "dm-sans", "SIL OFL 1.1"), mono=("DM Mono", "dm-mono", "SIL OFL 1.1")),
        sans_weights=(400, 500, 600), mono_weights=(400,),
        css=dict(line_height="1.62", code_line_height="1.55", tracking="0.002em",
                 features="'kern','liga'"),
        pal=dict(bg="#f3f6f0", bg_accent="#e9eee4", elevated="#fbfcfa", hover="#e1e8da",
                 card="#fbfcfa", panel="#eef2ea", text="#27302a", strong="#121a14",
                 muted="#58655b", muted_strong="#3d4a40", border="#dbe3d3",
                 border_strong="#c5d0ba", border_hover="#7f8f80",
                 accent="#2c6a3f", accent_hover="#388552",
                 ok="#2c6a3f", warn="#86580a", danger="#b3261e", info="#0b6a8f", aim="#6b46a8",
                 json=("#1f5f4a", "#9a3412", "#2c6a3f", "#5b3fa0")),
        codeTheme=dict(dark="github-dark", light="github-light"),
    ),
]


# Dark companions: same fonts, type scale and weights as the light theme, new palette.
# Not inversions: each keeps its light sibling's hue family and temperature.
# Mode: like the light packs, both variables.json blocks carry the one palette, so the
# pack keeps its polarity whichever mode the dashboard is in; codeTheme follows suit.
DARK = {
    "signal": dict(
        name="Signal Dark", emoji="⚫",
        blurb="Near-black, crisp and neutral. Ink-black page, bright white text, one monochrome accent.",
        pal=dict(bg="#0a0a0b", bg_accent="#131315", elevated="#161618", hover="#1f1f22",
                 card="#111113", panel="#0e0e10", text="#e4e4e7", strong="#ffffff",
                 muted="#a1a1a8", muted_strong="#c4c4ca", border="#232327",
                 border_strong="#34343a", border_hover="#6b6b74",
                 accent="#f4f4f5", accent_hover="#d4d4d8", accent_fg="#0a0a0b",
                 ok="#4cc27a", warn="#e0a43a", danger="#f2706a", info="#4fb3dc", aim="#a78bfa",
                 json=("#7aa2f7", "#f2877f", "#4cc27a", "#a78bfa")),
        code="github-dark"),
    "paper": dict(
        name="Paper Dark", emoji="🕯",
        blurb="Warm dark paper by lamplight. Umber page, parchment ink, copper accent, a serif reading face.",
        pal=dict(bg="#1c1813", bg_accent="#252019", elevated="#2a241c", hover="#332c22",
                 card="#231e17", panel="#201b15", text="#e6dcc8", strong="#fbf4e6",
                 muted="#a89c85", muted_strong="#c7bba3", border="#3a3228",
                 border_strong="#4d4334", border_hover="#7d6f58",
                 accent="#e08a5c", accent_hover="#eba073", accent_fg="#1c1813",
                 ok="#7fb985", warn="#e0b04a", danger="#f2907d", info="#6cb4cc", aim="#b995dc",
                 json=("#e0a070", "#e8897a", "#8fc496", "#a99be0")),
        code="one-dark-pro"),
    "linen": dict(
        name="Linen Dark", emoji="🌑",
        blurb="Soft charcoal greige with a bright teal accent and a friendly humanist sans.",
        pal=dict(bg="#1a1917", bg_accent="#232220", elevated="#292826", hover="#302e2b",
                 card="#211f1d", panel="#1e1d1b", text="#e3e0d8", strong="#faf8f3",
                 muted="#a09c92", muted_strong="#c2beb4", border="#34322e",
                 border_strong="#46433d", border_hover="#78746a",
                 accent="#4cc2bd", accent_hover="#6fd3ce", accent_fg="#0f1f1e",
                 ok="#6fbd84", warn="#deac45", danger="#f48b82", info="#5bb8dc", aim="#b497e0",
                 json=("#5fc5d4", "#e8905c", "#6fbd84", "#b497e0")),
        code="one-dark-pro"),
    "fog": dict(
        name="Fog Dark", emoji="🌃",
        blurb="Deep blue-slate, technical and clear. IBM Plex Sans and Mono with a bright cobalt accent.",
        pal=dict(bg="#0f141b", bg_accent="#161d27", elevated="#1b232e", hover="#222c39",
                 card="#131a23", panel="#111821", text="#dbe2ec", strong="#f5f8fc",
                 muted="#94a1b4", muted_strong="#b8c3d3", border="#232d3a",
                 border_strong="#344154", border_hover="#62728a",
                 accent="#6b9bff", accent_hover="#8ab0ff", accent_fg="#0b1220",
                 ok="#4fc27c", warn="#e3a94a", danger="#f27575", info="#4fb6e0", aim="#a98bf5",
                 json=("#7aa7ff", "#f08a6e", "#3fc2b0", "#a98bf5")),
        code="github-dark"),
    "sage": dict(
        name="Sage Dark", emoji="🌲",
        blurb="Dark forest-tinted paper, bright leaf accent, rounded geometric DM Sans.",
        pal=dict(bg="#121713", bg_accent="#1a211b", elevated="#1f2720", hover="#263028",
                 card="#171d18", panel="#151b16", text="#dce5dc", strong="#f4f9f4",
                 muted="#98a69a", muted_strong="#bccabd", border="#28322a",
                 border_strong="#39463b", border_hover="#667a68",
                 accent="#6fcb8a", accent_hover="#8bdba2", accent_fg="#0c1a10",
                 ok="#6fcb8a", warn="#dfaa45", danger="#ef7b72", info="#5bb8dc", aim="#b497e0",
                 json=("#6fcbb0", "#e8905c", "#6fcb8a", "#b497e0")),
        code="github-dark"),
}

for _light in list(THEMES):
    _key = _light["slug"].split("-")[0]
    _d = DARK[_key]
    THEMES.append(dict(
        _light, slug=f"{_key}-dark", name=_d["name"], emoji=_d["emoji"], blurb=_d["blurb"],
        pal=dict(_d["pal"], dark=True, status_fg="#0b0b0c"),
        codeTheme=dict(dark=_d["code"], light=_d["code"])))
