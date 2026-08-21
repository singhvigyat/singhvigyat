"""Render a Cursor/VS Code screenshot of a polyglot workspace."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent

W, H = 860, 560
LINE_H = 20
ACTIVITY_W = 36
SIDE_W = 152
EDITOR_X = ACTIVITY_W + SIDE_W  # 188
GUTTER_X = EDITOR_X + 32
CODE_X = EDITOR_X + 44
CODE_Y0 = 92
TAB_Y = 36
TAB_H = 32

THEMES = {
    "dark": {
        "frame": "#1f1f1f",
        "border": "#323232",
        "title": "#181818",
        "title_fg": "#cccccc",
        "activity": "#181818",
        "side": "#181818",
        "side_fg": "#cccccc",
        "side_dim": "#6e7681",
        "side_sel": "#37373d",
        "tab_bar": "#181818",
        "tab_active": "#1f1f1f",
        "tab_fg": "#ffffff",
        "tab_muted": "#9d9d9d",
        "ln": "#6e7681",
        "ln_active": "#cccccc",
        "code_bg": "#1f1f1f",
        "current": "#282828",
        "kw": "#569cd6",
        "str": "#ce9178",
        "cmt": "#6a9955",
        "name": "#9cdcfe",
        "plain": "#d4d4d4",
        "term_bar": "#181818",
        "term_fg": "#cccccc",
        "term_dim": "#6a9955",
        "term_acc": "#ce9178",
        "ps": "#4ec9b0",
        "status": "#007acc",
        "status_fg": "#ffffff",
        "icon_on": "#ffffff",
    },
    "light": {
        "frame": "#ffffff",
        "border": "#d4d4d4",
        "title": "#f3f3f3",
        "title_fg": "#3b3b3b",
        "activity": "#f3f3f3",
        "side": "#f3f3f3",
        "side_fg": "#3b3b3b",
        "side_dim": "#6e6e6e",
        "side_sel": "#e4e6f1",
        "tab_bar": "#f3f3f3",
        "tab_active": "#ffffff",
        "tab_fg": "#3b3b3b",
        "tab_muted": "#6e6e6e",
        "ln": "#237893",
        "ln_active": "#0b216f",
        "code_bg": "#ffffff",
        "current": "#f0f0f0",
        "kw": "#0000ff",
        "str": "#a31515",
        "cmt": "#008000",
        "name": "#001080",
        "plain": "#000000",
        "term_bar": "#f3f3f3",
        "term_fg": "#3b3b3b",
        "term_dim": "#008000",
        "term_acc": "#a31515",
        "ps": "#267f99",
        "status": "#007acc",
        "status_fg": "#ffffff",
        "icon_on": "#005fb8",
    },
}

# JSON — keys camelCase, string values all start with a capital letter.
CODE = [
    [("{", "plain")],
    [('  "name": ', "name"), ('"Vigyat Singh"', "str"), (",", "plain")],
    [('  "role": ', "name"), ('"Final-year CSE"', "str"), (",", "plain")],
    [('  "college": ', "name"), ('"IIIT Pune"', "str"), (",", "plain")],
    [('  "now": {', "plain")],
    [('    "building": ', "name"), ('"Argus"', "str"), (",", "plain")],
    [
        ('    "learning": ', "name"),
        ("[", "plain"),
        ('"Java"', "str"),
        (", ", "plain"),
        ('"Spring Boot"', "str"),
        ("],", "plain"),
    ],
    [
        ('    "exploring": ', "name"),
        ("[", "plain"),
        ('"LLMs"', "str"),
        (", ", "plain"),
        ('"Gen AI"', "str"),
        ("],", "plain"),
    ],
    [
        ('    "seeking": ', "name"),
        ('"Internships and SWE roles"', "str"),
        (",", "plain"),
    ],
    [("  },", "plain")],
    [('  "stack": {', "plain")],
    [
        ('    "languages": ', "name"),
        ("[", "plain"),
        ('"C++"', "str"),
        (", ", "plain"),
        ('"Java"', "str"),
        (", ", "plain"),
        ('"Python"', "str"),
        (", ", "plain"),
        ('"JavaScript"', "str"),
        (", ", "plain"),
        ('"TypeScript"', "str"),
        ("],", "plain"),
    ],
    [
        ('    "tools": ', "name"),
        ("[", "plain"),
        ('"Node"', "str"),
        (", ", "plain"),
        ('"Express"', "str"),
        (", ", "plain"),
        ('"FastAPI"', "str"),
        (", ", "plain"),
        ('"Spring"', "str"),
        ("],", "plain"),
    ],
    [
        ('    "infra": ', "name"),
        ("[", "plain"),
        ('"AWS"', "str"),
        (", ", "plain"),
        ('"MongoDB"', "str"),
        (", ", "plain"),
        ('"Postgres"', "str"),
        ("]", "plain"),
    ],
    [("  }", "plain")],
    [("}", "plain")],
]

TABS = [
    ("Main.java", False, 0),
    ("app.py", False, 1),
    ("main.cpp", False, 2),
    ("profile.json", True, 3),
]

TREE = [
    ("EXPLORER", "head"),
    ("src", "folder"),
    ("  Main.java", "file"),
    ("  app.py", "file"),
    ("  main.cpp", "file"),
    ("  server.js", "file"),
    ("  profile.json", "active"),
]


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def tspan(text: str, fill: str) -> str:
    return f'<tspan fill="{fill}">{esc(text)}</tspan>'


def render(theme_name: str) -> str:
    t = THEMES[theme_name]
    parts: list[str] = []
    editor_w = W - EDITOR_X

    parts.append(
        f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Cascadia Code, Consolas, ui-monospace, monospace">
  <rect width="{W}" height="{H}" rx="10" fill="{t["frame"]}" stroke="{t["border"]}" stroke-width="1"/>
  <style>
    .caret {{ animation: caret-blink 1.05s step-end infinite; }}
    @keyframes caret-blink {{ 50% {{ opacity: 0; }} }}
  </style>
  <clipPath id="clip-{theme_name}"><rect width="{W}" height="{H}" rx="10"/></clipPath>
  <g clip-path="url(#clip-{theme_name})">'''
    )

    # title bar (full width)
    parts.append(f'<rect width="{W}" height="36" fill="{t["title"]}"/>')
    parts.append(
        f'<text x="16" y="24" font-size="12" fill="{t["title_fg"]}">profile.json — singhvigyat — Cursor</text>'
    )
    parts.append(f'<rect x="{W - 90}" y="16" width="10" height="1.5" fill="{t["tab_muted"]}"/>')
    parts.append(
        f'<rect x="{W - 60}" y="13" width="10" height="10" fill="none" stroke="{t["tab_muted"]}" stroke-width="1.2"/>'
    )
    parts.append(
        f'<path d="M {W - 32} 13 L {W - 22} 23 M {W - 22} 13 L {W - 32} 23" stroke="{t["tab_muted"]}" stroke-width="1.2"/>'
    )

    # activity bar
    parts.append(f'<rect y="36" width="{ACTIVITY_W}" height="{H - 36}" fill="{t["activity"]}"/>')
    parts.append(
        f'<rect x="10" y="78" width="16" height="16" rx="3" fill="none" stroke="{t["icon_on"]}" stroke-width="1.5"/>'
    )
    parts.append(f'<rect x="13" y="81" width="10" height="2" fill="{t["icon_on"]}"/>')
    parts.append(f'<rect x="13" y="85" width="10" height="2" fill="{t["icon_on"]}"/>')
    parts.append(f'<rect x="13" y="89" width="6" height="2" fill="{t["icon_on"]}"/>')

    # explorer
    parts.append(
        f'<rect x="{ACTIVITY_W}" y="36" width="{SIDE_W}" height="{H - 36 - 28}" fill="{t["side"]}"/>'
    )
    for i, (label, kind) in enumerate(TREE):
        y = 56 + i * 22
        if kind == "active":
            parts.append(
                f'<rect x="{ACTIVITY_W}" y="{y - 15}" width="{SIDE_W}" height="20" fill="{t["side_sel"]}"/>'
            )
        fill = {
            "head": t["side_dim"],
            "folder": t["side_fg"],
            "file": t["side_dim"],
            "active": t["side_fg"],
        }[kind]
        size = 10 if kind == "head" else 12
        parts.append(
            f'<text x="{ACTIVITY_W + 12}" y="{y}" font-size="{size}" fill="{fill}">{esc(label)}</text>'
        )

    # tabs
    parts.append(
        f'<rect x="{EDITOR_X}" y="{TAB_Y}" width="{editor_w}" height="{TAB_H}" fill="{t["tab_bar"]}"/>'
    )
    x = EDITOR_X
    tab_widths = [88, 72, 88, 110]
    for (label, active, _), tw in zip(TABS, tab_widths):
        if active:
            parts.append(f'<rect x="{x}" y="{TAB_Y}" width="{tw}" height="{TAB_H}" fill="{t["tab_active"]}"/>')
            parts.append(f'<rect x="{x}" y="{TAB_Y + TAB_H - 2}" width="{tw}" height="2" fill="{t["kw"]}"/>')
            fill = t["tab_fg"]
        else:
            fill = t["tab_muted"]
        parts.append(
            f'<text x="{x + 12}" y="57" font-size="12" fill="{fill}">{esc(label)}</text>'
        )
        x += tw

    # editor
    parts.append(
        f'<rect x="{EDITOR_X}" y="68" width="{editor_w}" height="340" fill="{t["code_bg"]}"/>'
    )
    # current line: building
    parts.append(
        f'<rect x="{EDITOR_X}" y="{CODE_Y0 + 5 * LINE_H - 15}" width="{editor_w}" height="{LINE_H}" fill="{t["current"]}"/>'
    )

    for i, tokens in enumerate(CODE):
        y = CODE_Y0 + i * LINE_H
        ln_fill = t["ln_active"] if i == 5 else t["ln"]
        parts.append(
            f'<text x="{GUTTER_X}" y="{y}" font-size="13" text-anchor="end" fill="{ln_fill}">{i + 1}</text>'
        )
        if not tokens:
            continue
        spans = "".join(tspan(text, t.get(role, t["plain"])) for text, role in tokens)
        parts.append(f'<text x="{CODE_X}" y="{y}" font-size="13">{spans}</text>')

    caret_y = CODE_Y0 + 5 * LINE_H
    parts.append(
        f'<rect class="caret" x="{CODE_X + 168}" y="{caret_y - 12}" width="1.5" height="14" fill="{t["plain"]}"/>'
    )

    term_top = 408
    parts.append(
        f'<rect x="{EDITOR_X}" y="{term_top}" width="{editor_w}" height="24" fill="{t["term_bar"]}"/>'
    )
    parts.append(
        f'<text x="{EDITOR_X + 16}" y="{term_top + 16}" font-size="11" fill="{t["term_fg"]}">TERMINAL</text>'
    )
    parts.append(
        f'<text x="{EDITOR_X + 88}" y="{term_top + 16}" font-size="11" fill="{t["tab_muted"]}">powershell</text>'
    )
    parts.append(
        f'<rect x="{EDITOR_X}" y="{term_top + 24}" width="{editor_w}" height="100" fill="{t["code_bg"]}"/>'
    )

    term = [
        [("PS D:\\dev\\src> ", "ps"), ("Get-ChildItem -Name", "plain")],
        [("Main.java    app.py    main.cpp", "plain")],
        [("server.js    profile.json", "plain")],
        [("PS D:\\dev\\src> ", "ps")],
    ]
    for i, tokens in enumerate(term):
        y = term_top + 46 + i * 18
        spans = "".join(tspan(text, t.get(role, t["plain"])) for text, role in tokens)
        parts.append(f'<text x="{EDITOR_X + 16}" y="{y}" font-size="12">{spans}</text>')

    parts.append(f'<rect y="532" width="{W}" height="28" fill="{t["status"]}"/>')
    parts.append(f'<text x="16" y="550" font-size="11" fill="{t["status_fg"]}">main*</text>')
    parts.append(f'<text x="200" y="550" font-size="11" fill="{t["status_fg"]}">JSON</text>')
    parts.append(f'<text x="400" y="550" font-size="11" fill="{t["status_fg"]}">Ln 6, Col 18</text>')
    parts.append(f'<text x="560" y="550" font-size="11" fill="{t["status_fg"]}">UTF-8</text>')
    parts.append(f'<text x="640" y="550" font-size="11" fill="{t["status_fg"]}">CRLF</text>')
    parts.append(f'<text x="720" y="550" font-size="11" fill="{t["status_fg"]}">Spaces: 2</text>')

    parts.append("  </g>\n</svg>\n")
    return "\n".join(parts)


def main() -> None:
    (ROOT / "card.svg").write_text(render("dark"), encoding="utf-8")
    (ROOT / "card-light.svg").write_text(render("light"), encoding="utf-8")
    print("wrote card.svg and card-light.svg")


if __name__ == "__main__":
    main()
