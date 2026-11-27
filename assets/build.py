"""Regenerates the profile README images (hero, link buttons, stack pills, share card).

They use the identity of adarishashank.github.io: its colours, logo mark and
typefaces (Syne, Manrope, JetBrains Mono). Text is drawn as outlines, so the
images look the same on every device and need no badge service. Needs fonttools
plus the three variable .ttf files from github.com/google/fonts (ofl/syne,
ofl/manrope, ofl/jetbrainsmono).

    python assets/build.py <Syne.ttf> <Manrope.ttf> <JetBrainsMono.ttf>

Prints the stack table rows to paste into README.md.
"""
import re
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).parent
# Same values as :root in the site's static/css/site.css.
BG, SURFACE, EDGE, INK, INK_2, MUTED, ACCENT = "#0a0a0e", "#15151d", "#33333f", "#f5f5f7", "#b9b9c6", "#8a8a9a", "#c8ff3d"
NAME, ROLE = "Shashank Adari", "Lead Data Engineer"
LEAD = ["5+ years on Microsoft Azure for PepsiCo,", "Mars and a Fortune 500 manufacturer"]

STACK = [
    ("Languages", ["Python", "PySpark", "Spark SQL", "T-SQL", "KQL", "PowerShell", "JavaScript"]),
    ("Data platforms", ["Azure Databricks", "Microsoft Fabric", "Power BI", "Delta Lake", "Unity Catalog", "ADLS Gen2",
                        "Azure Synapse Analytics", "Azure Data Explorer (Kusto)", "Teradata", "Hive Metastore"]),
    ("Processing and streaming", ["Apache Spark", "Structured Streaming", "Apache Kafka", "Azure Event Hubs",
                                  "Azure Stream Analytics", "Azure IoT Hub", "Azure Event Grid", "Azure Logic Apps"]),
    ("Orchestration and DevOps", ["Azure Data Factory", "Databricks Workflows", "Azure DevOps", "ARM templates",
                                  "Databricks Asset Bundles", "Databricks CLI", "Git"]),
    ("Observability", ["Azure Monitor", "Log Analytics", "Databricks system tables", "Grafana", "Datadog"]),
    ("AI and LLM engineering", ["LLM evaluation", "LLM agents", "Model Context Protocol", "Agentic workflows",
                                "Prompt engineering", "AI guardrails"]),
]
LINKS = [("Download CV", True), ("Portfolio", False), ("LinkedIn", False), ("Email", False)]


class Face:
    def __init__(self, path, wght):
        font = instantiateVariableFont(TTFont(path), {"wght": wght})
        self.glyphs, self.cmap, self.upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm

    def width(self, text, size):
        return sum(self.glyphs[self.cmap[ord(c)]].width for c in text) * size / self.upm

    def path(self, text, size, x, y, fill):
        # shortcut: no kerning pairs applied, switch to a shaper (uharfbuzz) if large display text looks uneven
        k, pen, adv = size / self.upm, SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip(".")), 0
        for c in text:
            g = self.glyphs[self.cmap[ord(c)]]
            g.draw(TransformPen(pen, (k, 0, 0, -k, x + adv * k, y)))
            adv += g.width
        return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def svg(name, w, h, body, label, px=None):
    pw, ph = px or (w, h)
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{pw:g}" height="{ph:g}" viewBox="0 0 {w:g} {h:g}" '
        f'role="img" aria-label="{label}"><title>{label}</title>{body}</svg>\n')


def slug(label):
    return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def pill(face, label, name, fill, edge, ink, size=13, h=30, pad=12):
    w = round(face.width(label, size) + 2 * pad)
    svg(name, w, h, f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="6" fill="{fill}" stroke="{edge}"/>'
        + face.path(label, size, pad, h / 2 + size * 0.36, ink), label)
    return w


def mark(x, y, size):
    """The site's logo mark (static/brand/adari-shashank-mark-dark.svg)."""
    return (f'<g transform="translate({x} {y}) scale({size / 64})" fill="none" stroke-linecap="round">'
            '<path d="M9 34L32 12L55 34" stroke="#F2F5F8" stroke-width="7.5" stroke-linejoin="round"/>'
            '<path d="M13 47C19.5 40 25.5 40 32 47S44.5 54 51 47" stroke="#60A5FA" stroke-width="6.5"/></g>')


def parity(mono, x0, y0, rows, labels=True, bar=8, gap=11):
    """The same rows on both sides of an equals sign: the job in one picture."""
    out, x1 = [], x0 + 78 + 66
    for i, length in enumerate(rows):
        y = y0 + i * (bar + gap)
        out.append(f'<rect x="{x0}" y="{y}" width="{length}" height="{bar}" rx="2" fill="{MUTED}"/>')
        out.append(f'<rect x="{x1}" y="{y}" width="{length}" height="{bar}" rx="2" fill="{ACCENT}"/>')
    height = len(rows) * (bar + gap) - gap
    out += [f'<rect x="{x0 + 100}" y="{y0 + height / 2 + dy}" width="22" height="4" rx="2" fill="{INK}"/>' for dy in (-8, 4)]
    if labels:
        out += [mono.path("source", 12, x0, y0 + height + 28, MUTED), mono.path("target", 12, x1, y0 + height + 28, MUTED)]
    return "".join(out)


def wide(f, name, h, top, frame=True, footer=None, px=None):
    w, left = 880, 48
    size = min(54, int(54 * 540 / f["display"].width(NAME, 54)))  # largest size that stays clear of the parity mark
    body = [f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="10" fill="{BG}" stroke="#262632"/>' if frame
            else f'<rect width="{w}" height="{h}" fill="{BG}"/>',
            mark(left, top + 36, 36), f["display"].path(NAME, size, left - 2, top + 146, INK),
            f["role"].path(ROLE, 22, left, top + 190, ACCENT)]
    body += [f["body"].path(t, 16, left, top + 228 + 24 * i, INK_2) for i, t in enumerate(LEAD)]
    body.append(parity(f["mono"], 628, top + 84, [78, 56, 70, 44, 78, 62, 50]))
    if footer:
        body.append(f["mono"].path(footer, 13, left, h - 40, MUTED))
    svg(name, w, h, "".join(body), f"{NAME}, {ROLE}. {' '.join(LEAD)}.", px)


def narrow(f):
    w, h, left = 440, 420, 32
    first, last = NAME.split()
    lead = ["5+ years on Microsoft Azure", "for PepsiCo, Mars and a", "Fortune 500 manufacturer"]
    size = min(54, int(54 * (w - 2 * left - 8) / f["display"].width(first, 54)))
    body = [f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="10" fill="{BG}" stroke="#262632"/>',
            mark(left, 30, 36), f["display"].path(first, size, left - 2, 132, INK), f["display"].path(last, size, left - 2, 132 + size * 1.04, INK),
            f["role"].path(ROLE, 22, left, 230, ACCENT)]
    body += [f["body"].path(t, 17, left, 268 + 25 * i, INK_2) for i, t in enumerate(lead)]
    body.append(parity(f["mono"], left, 350, [78, 56, 70], labels=False))
    svg("hero-narrow.svg", w, h, "".join(body), f"{NAME}, {ROLE}. {' '.join(lead)}.")


def main(syne, manrope, mono):
    f = {"display": Face(syne, 800), "role": Face(syne, 700), "body": Face(manrope, 500),
         "label": Face(manrope, 700), "pill": Face(manrope, 600), "mono": Face(mono, 500)}
    (OUT / "stack").mkdir(exist_ok=True)
    wide(f, "hero.svg", 300, 0)
    narrow(f)
    # Share card, 1280x640: export to PNG for the repo social preview and the site's og:image.
    wide(f, "social-card.svg", 440, 56, frame=False, footer="adarishashank.github.io", px=(1280, 640))
    for label, primary in LINKS:
        pill(f["label"], label, f"link-{slug(label)}.svg", *((ACCENT, ACCENT, BG) if primary else (SURFACE, EDGE, INK)),
             size=15, h=40, pad=18)
    for area, tools in STACK:
        cells = []
        for t in tools:
            w = pill(f["pill"], t, f"stack/{slug(t)}.svg", SURFACE, EDGE, INK)
            cells.append(f'<img src="assets/stack/{slug(t)}.svg" width="{w}" height="30" alt="{t}">')
        print(f"| **{area}** | {' '.join(cells)} |")


if __name__ == "__main__":
    main(*sys.argv[1:4])
