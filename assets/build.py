"""Regenerates the profile README images (hero, link buttons, stack pills).

Text is drawn as outlines, so the images look the same on every device and
need no badge service. Needs fonttools plus two open-licence (OFL) fonts from
github.com/google/fonts: Source Serif 4 and IBM Plex Sans (variable .ttf).

    python assets/build.py <SourceSerif4.ttf> <IBMPlexSans.ttf>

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
INK, INK_EDGE, PAPER, MUTED, MATCH, SOURCE = "#0F2B3C", "#2C4A5A", "#F4F7F5", "#A9C0C8", "#6FD3A8", "#5E7F8C"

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
LINKS = ["LinkedIn", "Email", "Portfolio"]


class Face:
    def __init__(self, path, **axes):
        font = instantiateVariableFont(TTFont(path), axes)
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


def svg(name, w, h, body, label):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}" '
        f'role="img" aria-label="{label}"><title>{label}</title>{body}</svg>\n')


def slug(label):
    return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def pill(face, label, name, fill, edge, ink, size=13, h=30, pad=12):
    w = round(face.width(label, size) + 2 * pad)
    svg(name, w, h, f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="6" fill="{fill}" stroke="{edge}"/>'
        + face.path(label, size, pad, h / 2 + size * 0.36, ink), label)
    return w


def hero(serif, sans):
    w, h, left = 880, 280, 48
    name, role = "Adari Durga Sai Shashank", "Lead Data Engineer"
    lines = ["Azure lakehouse, real-time streaming", "and AI-augmented data platforms"]
    assert left + serif.width(name, 44) < 600, "name runs into the parity mark"
    body = [f'<rect width="{w}" height="{h}" rx="14" fill="{INK}"/>',
            serif.path(name, 44, left, 112, PAPER), sans.path(role, 20, left, 156, MATCH)]
    body += [sans.path(t, 16, left, 192 + 24 * i, MUTED) for i, t in enumerate(lines)]
    # Parity mark: the same rows on both sides of an equals sign, the job in one picture.
    rows, bar, gap, x0, y0 = [78, 56, 70, 44, 78, 62, 50], 8, 11, 628, 80
    x1 = x0 + 78 + 22 + 22 + 22
    for i, length in enumerate(rows):
        y = y0 + i * (bar + gap)
        body.append(f'<rect x="{x0}" y="{y}" width="{length}" height="{bar}" rx="2" fill="{SOURCE}"/>')
        body.append(f'<rect x="{x1}" y="{y}" width="{length}" height="{bar}" rx="2" fill="{MATCH}"/>')
    mid = y0 + (len(rows) * (bar + gap) - gap) / 2
    body += [f'<rect x="{x0 + 100}" y="{mid + dy}" width="22" height="4" rx="2" fill="{PAPER}"/>' for dy in (-8, 4)]
    body += [sans.path("source", 13, x0, 232, MUTED), sans.path("target", 13, x1, 232, MUTED)]
    svg("hero.svg", w, h, "".join(body), f"{name}, {role}. {' '.join(lines)}.")


def main(serif_path, sans_path):
    serif = Face(serif_path, wght=600, opsz=48)
    sans = Face(sans_path, wght=500, wdth=100)
    (OUT / "stack").mkdir(exist_ok=True)
    hero(serif, sans)
    for label in LINKS:
        pill(sans, label, f"link-{slug(label)}.svg", MATCH, MATCH, INK, size=15, h=38, pad=18)
    for area, tools in STACK:
        cells = []
        for t in tools:
            w = pill(sans, t, f"stack/{slug(t)}.svg", INK, INK_EDGE, PAPER)
            cells.append(f'<img src="assets/stack/{slug(t)}.svg" width="{w}" height="30" alt="{t}">')
        print(f"| **{area}** | {' '.join(cells)} |")


if __name__ == "__main__":
    main(*sys.argv[1:3])
