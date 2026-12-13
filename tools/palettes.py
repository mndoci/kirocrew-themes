"""Palette + typography source of truth for the light theme pack.

Every colour is a hex string (or rgba() for the *-subtle / diff / shadow
tokens), so KiroCrew's derivation can read --bg and --text.
"""

SHADOWS = {
    "--shadow-sm": "0 1px 2px rgba(0,0,0,.06)",
    "--shadow-md": "0 4px 12px rgba(0,0,0,.08),0 0 0 1px rgba(0,0,0,.04)",
    "--shadow-lg": "0 12px 28px rgba(0,0,0,.12)",
}


def rgba(hex_, a):
    h = hex_.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{a})"


def build(p):
    """Expand a compact palette spec into the full allowlisted variable set."""
    v = {
        "--bg": p["bg"], "--bg-accent": p["bg_accent"], "--bg-elevated": p["elevated"],
        "--bg-hover": p["hover"], "--card": p["card"], "--card-fg": p["strong"],
        "--card-hl": "rgba(0,0,0,.03)", "--panel": p["panel"], "--panel-strong": p["bg_accent"],
        "--chrome": p["panel"],
        "--text": p["text"], "--text-strong": p["strong"], "--muted": p["muted"],
        "--muted-strong": p["muted_strong"], "--muted-fg": p["card"],
        "--border": p["border"], "--border-strong": p["border_strong"],
        "--border-hover": p["border_hover"],
        "--accent": p["accent"], "--accent-fg": p.get("accent_fg", "#ffffff"),
        "--accent-hover": p["accent_hover"], "--accent-subtle": rgba(p["accent"], 0.10),
        "--accent-glow": rgba(p["accent"], 0.16), "--ring": p["accent"],
        "--ok": p["ok"], "--ok-fg": "#ffffff", "--ok-subtle": rgba(p["ok"], 0.10),
        "--warn": p["warn"], "--warn-fg": "#ffffff", "--warn-subtle": rgba(p["warn"], 0.10),
        "--danger": p["danger"], "--danger-fg": "#ffffff", "--danger-subtle": rgba(p["danger"], 0.10),
        "--info": p["info"], "--info-fg": "#ffffff",
        "--aim": p["aim"], "--aim-fg": "#ffffff", "--aim-subtle": rgba(p["aim"], 0.10),
        "--clarify": p["warn"], "--clarify-subtle": rgba(p["warn"], 0.06),
        "--json-key": p["json"][0], "--json-str": p["json"][1],
        "--json-num": p["json"][2], "--json-bool": p["json"][3],
        "--diff-add": rgba(p["ok"], 0.12), "--diff-add-text": p["ok"],
        "--diff-del": rgba(p["danger"], 0.12), "--diff-del-text": p["danger"],
        "--diff-hunk": rgba(p["accent"], 0.10), "--diff-hunk-text": p["strong"],
        "--diff-meta-text": p["strong"],
        "--term-magenta": p["aim"], "--term-cyan": p["info"],
        "--term-bg": p["card"], "--term-fg": p["text"], "--term-cursor": p["accent"],
        "--term-selection": rgba(p["accent"], 0.18),
    }
    v.update(SHADOWS)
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
