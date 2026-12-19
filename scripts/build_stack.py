#!/usr/bin/env python3
"""Draws the README's stack as a table of logo tiles: one tile per tool in assets/stack/, and the
table itself written into README.md between the stack:start and stack:end markers.

Every tile is the same rounded square, so logos from different sets read as one row. Tiles that
come from skillicons.dev keep their logo and get the tile colour below; every other logo is set on
the same square at the size skillicons uses. The source files sit in scripts/logos/ as downloaded,
with where each came from in SOURCES, so a rebuild needs no network.

Run:  python3 scripts/build_stack.py   (standard library only)
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LOGOS = os.path.join(HERE, "logos")
OUT = os.path.join(ROOT, "assets", "stack")
README = os.path.join(ROOT, "README.md")

TILE = "#1f2246"   # --border in design-system/tokens.css, the colour of the site's node outlines
INK = "#eeedf7"    # --text, for logos that come in one colour
PER_ROW = 5

# Where each file in scripts/logos/ came from. skillicons.dev, Lobe Icons, Devicon and Tabler are
# MIT; Simple Icons is CC0. The logos are their owners' trademarks.
SOURCES = {
    "skillicons": "https://skillicons.dev/icons?i={name}",
    "lobe": "https://unpkg.com/@lobehub/icons-static-svg/icons/{name}.svg",
    "simpleicons": "https://cdn.jsdelivr.net/npm/simple-icons/icons/{name}.svg",
    "devicon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/{name}/{name}-original.svg",
    "tabler": "https://cdn.jsdelivr.net/npm/@tabler/icons/icons/outline/{name}.svg",
}

# (label, detail, logo file, source, colour for a one-colour logo or None to keep the logo's own)
STACK = [
    ("Claude Code", "", "claudecode-color", "lobe", None),
    ("Agent SDK", "", "claude-color", "lobe", None),
    ("Cursor", "", "cursor", "lobe", INK),
    ("Codex", "", "codex", "lobe", INK),
    ("Hermes Agent", "", "nousresearch", "lobe", INK),
    ("CrewAI", "", "crewai", "lobe", "#ff5a50"),
    ("Perplexity", "", "perplexity-color", "lobe", None),
    ("APIs", "", "api", "tabler", INK),
    ("MCP", "", "mcp", "lobe", INK),
    ("Python", "", "py", "skillicons", None),
    ("TypeScript", "", "ts", "skillicons", None),
    ("Next.js", "", "nextjs", "skillicons", None),
    ("LangGraph", "", "langgraph", "lobe", INK),
    ("LangSmith", "", "langsmith", "lobe", INK),
    ("OpenTelemetry", "", "opentelemetry", "devicon", None),
    ("Postgres", "", "postgres", "skillicons", None),
    ("Supabase", "", "supabase", "skillicons", None),
    ("Cloudflare", "", "cloudflare", "skillicons", None),
    ("Vercel", "", "vercel", "skillicons", None),
    ("GitHub Actions", "", "githubactions", "skillicons", None),
    ("AWS", "", "aws", "skillicons", None),
    ("GCP", "", "gcp", "skillicons", None),
    ("Obsidian", "", "obsidian", "skillicons", None),
    ("Notion", "Developer Tools, Workers, Developer Platform", "notion", "skillicons", None),
    ("Miro", "API, SDK, MCP, Developer Platform", "miro", "simpleicons", "#ffd02f"),
]


def slug(label):
    return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def clean(svg):
    """Drops anything a logo file should not carry into a README image."""
    svg = re.sub(r"<\?xml[^>]*>|<!--.*?-->|<title>.*?</title>", "", svg, flags=re.S)
    assert not re.search(r"<script|<foreignObject|<image|\son\w+\s*=|javascript:", svg, re.I), "unexpected content"
    # Only references inside the file itself (#id) are allowed: no link, href or url() leaves it.
    for ref in re.findall(r"href\s*=\s*[\"']?\s*([^\"'\s>]*)|url\(\s*[\"']?\s*([^\"')\s]*)", svg, re.I):
        target = ref[0] or ref[1]
        assert target.startswith("#"), "outside reference: %s" % target
    return svg.strip()


def skillicon(svg, label):
    """A skillicons tile as it is, in the tile colour, at its full 256 size."""
    svg = svg.replace("#242938", TILE).replace('width="48" height="48"', 'width="256" height="256"', 1)
    return svg.replace(">", "><title>%s</title>" % label, 1)


def tile(svg, label, colour):
    """Any other logo, centred on the tile at the size of a skillicons mark (about 175 of 256)."""
    open_tag = re.match(r"<svg\b[^>]*>", svg).group(0)
    body = svg[len(open_tag):svg.rindex("</svg>")]
    view = re.search(r'viewBox="([^"]+)"', open_tag).group(1)
    keep = " ".join(re.findall(r'\b(?:fill|fill-rule|stroke|stroke-width|stroke-linecap|stroke-linejoin)="[^"]*"', open_tag))
    if colour:
        keep = keep.replace("currentColor", colour)
        if "fill=" not in keep:
            keep += ' fill="%s"' % colour
    inner = '<svg x="40" y="40" width="176" height="176" viewBox="%s" %s>%s</svg>' % (view, keep.strip(), body)
    if colour:
        inner = inner.replace("currentColor", colour)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">'
        '<title>%s</title><rect width="256" height="256" rx="60" fill="%s"/>%s</svg>' % (label, TILE, inner)
    )


def cell(label, detail, name):
    sub = "<sub><b>%s</b></sub>" % label
    if detail:
        sub += "<br/><sub>%s</sub>" % detail
    return '<td align="center" width="96"><img src="assets/stack/%s.svg" height="64" alt="%s"/><br/>%s</td>' % (name, label, sub)


def table():
    rows = [STACK[i:i + PER_ROW] for i in range(0, len(STACK), PER_ROW)]
    lines = ["<table>"]
    for row in rows:
        lines.append("<tr>")
        lines += [cell(label, detail, slug(label)) for label, detail, *_ in row]
        lines.append("</tr>")
    lines.append("</table>")
    return "\n".join(lines)


def main():
    os.makedirs(OUT, exist_ok=True)
    wanted = set()
    for label, detail, logo, source, colour in STACK:
        assert source in SOURCES, source
        with open(os.path.join(LOGOS, logo + ".svg"), encoding="utf-8") as fh:
            svg = clean(fh.read())
        svg = skillicon(svg, label) if source == "skillicons" else tile(svg, label, colour)
        name = slug(label) + ".svg"
        wanted.add(name)
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write(svg + "\n")
    for old in set(os.listdir(OUT)) - wanted:
        os.remove(os.path.join(OUT, old))

    with open(README, encoding="utf-8") as fh:
        text = fh.read()
    start, end = "<!-- stack:start -->", "<!-- stack:end -->"
    assert start in text and end in text, "README.md needs the stack:start and stack:end markers"
    head, rest = text.split(start, 1)
    tail = rest.split(end, 1)[1]
    with open(README, "w", encoding="utf-8") as fh:
        fh.write(head + start + "\n" + table() + "\n" + end + tail)
    print("%d tiles in assets/stack/, table written to README.md" % len(STACK))


if __name__ == "__main__":
    main()
