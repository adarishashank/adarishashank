"""Regenerates the profile README images: the masthead (wide and phone, light
and dark), the link buttons and the share card.

Text is shaped with HarfBuzz and drawn as outlines, so the images look the same
on every device and need no badge or font service. Needs fonttools, uharfbuzz
and three open-licence variable fonts from github.com/google/fonts:
ofl/cormorantgaramond (roman and italic) and ofl/hankengrotesk.

    python assets/build.py <CormorantGaramond.ttf> <CormorantGaramond-Italic.ttf> <HankenGrotesk.ttf>
"""
import io
import re
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).parent
NAVY, IVORY, BRASS = "#10233F", "#F4EFE4", "#B08D57"
THEMES = {
    "light": dict(paper="#F8F5EE", edge="#E4DCCB", ink=NAVY, soft="#3A4B66", muted="#5B6A80", accent="#8A6A36"),
    "dark": dict(paper="#0F1D33", edge="#263A58", ink=IVORY, soft="#C9D2DF", muted="#9DABC0", accent="#C8A96E"),
}
NAME, ROLE, PLACE = "Shashank Adari", "Lead Data Engineer", "Hyderabad, India"
STATEMENT = "I move enterprise data platforms to the cloud and prove the numbers still match."
FIGURES = [
    ("51B", "rows in the largest table I have built a loader for"),
    ("4", "regions migrated from Teradata to Databricks"),
    ("35%", "less material waste in the program my pipelines fed"),
    ("20%", "lower Azure cost from an optimization I led"),
]
LINKS = [("Download CV", True), ("Portfolio", False), ("LinkedIn", False), ("Email", False)]


class Face:
    def __init__(self, path, wght, **features):
        font = instantiateVariableFont(TTFont(path), {"wght": wght})
        buf = io.BytesIO()
        font.save(buf)
        self.hb = hb.Font(hb.Face(buf.getvalue()))
        self.glyphs, self.order, self.upm, self.features = font.getGlyphSet(), font.getGlyphOrder(), font["head"].unitsPerEm, features

    def _shape(self, text):
        b = hb.Buffer()
        b.add_str(text)
        b.guess_segment_properties()
        hb.shape(self.hb, b, self.features)
        return zip(b.glyph_infos, b.glyph_positions)

    def width(self, text, size, track=0):
        return sum(p.x_advance for _, p in self._shape(text)) * size / self.upm + track * max(len(text) - 1, 0)

    def path(self, text, size, x, y, fill, track=0, anchor="start"):
        if anchor == "end":
            x -= self.width(text, size, track)
        k, pen, adv = size / self.upm, SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip(".")), 0
        for info, pos in self._shape(text):
            glyph = self.glyphs[self.order[info.codepoint]]
            glyph.draw(TransformPen(pen, (k, 0, 0, -k, x + adv + pos.x_offset * k, y - pos.y_offset * k)))
            adv += pos.x_advance * k + track
        return f'<path fill="{fill}" d="{pen.getCommands()}"/>'

    def wrap(self, text, size, max_width):
        lines, line = [], ""
        for word in text.split():
            trial = f"{line} {word}".strip()
            if line and self.width(trial, size) > max_width:
                lines.append(line)
                line = word
            else:
                line = trial
        return lines + [line]


def svg(name, w, h, body, label, px=None):
    pw, ph = px or (w, h)
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{pw:g}" height="{ph:g}" viewBox="0 0 {w:g} {h:g}" '
        f'role="img" aria-label="{label}"><title>{label}</title>{body}</svg>\n')


ALT = f"{NAME}, {ROLE}, {PLACE}. {STATEMENT} " + " ".join(f"{n} {t}." for n, t in FIGURES)


def figure(f, t, x, y, col, number, text, num_size, text_size):
    out = [f["figure"].path(number, num_size, x, y, t["ink"])]
    lines = f["label"].wrap(text, text_size, col - 20)
    out += [f["label"].path(line, text_size, x, y + 28 + i * (text_size + 6), t["muted"]) for i, line in enumerate(lines)]
    return "".join(out)


def masthead(f, theme, name, h=430, top=0, frame=True, px=None):
    """Letterhead: name, role, one statement, then four key figures under a hairline."""
    t, w, left = THEMES[theme], 880, 56
    right = w - left
    body = [f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="4" fill="{t["paper"]}" stroke="{t["edge"]}"/>' if frame
            else f'<rect width="{w}" height="{h}" fill="{t["paper"]}"/>',
            f["name"].path(NAME, 68, left - 2, top + 122, t["ink"]),
            f["role"].path(ROLE, 21, left, top + 160, t["accent"], track=2.2),
            f["label"].path(PLACE, 14, right, top + 160, t["muted"], anchor="end")]
    for i, line in enumerate(f["statement"].wrap(STATEMENT, 27, 560)):
        body.append(f["statement"].path(line, 27, left, top + 214 + i * 34, t["soft"]))
    body.append(f'<rect x="{left}" y="{top + 286}" width="{right - left}" height="1" fill="{t["edge"]}"/>')
    body.append(f'<rect x="{left}" y="{top + 285}" width="56" height="3" fill="{t["accent"]}"/>')
    col = (right - left) / len(FIGURES)
    for i, (number, text) in enumerate(FIGURES):
        body.append(figure(f, t, left + i * col, top + 348, col, number, text, 48, 13.5))
    svg(name, w, h, "".join(body), ALT, px)


def masthead_narrow(f, theme, name):
    t, w, left = THEMES[theme], 440, 32
    right = w - left
    size = min(58, int(58 * (right - left) / f["name"].width(NAME, 58)))
    body = [f'<rect x=".5" y=".5" width="{w - 1}" height="589" rx="4" fill="{t["paper"]}" stroke="{t["edge"]}"/>',
            f["name"].path(NAME, size, left - 2, 96, t["ink"]),
            f["role"].path(ROLE, 20, left, 132, t["accent"], track=2)]
    lines = f["statement"].wrap(STATEMENT, 25, right - left)
    for i, line in enumerate(lines):
        body.append(f["statement"].path(line, 25, left, 186 + i * 32, t["soft"]))
    rule = 186 + (len(lines) - 1) * 32 + 40
    body.append(f'<rect x="{left}" y="{rule}" width="{right - left}" height="1" fill="{t["edge"]}"/>')
    body.append(f'<rect x="{left}" y="{rule - 1}" width="56" height="3" fill="{t["accent"]}"/>')
    col = (right - left) / 2
    for i, (number, text) in enumerate(FIGURES):
        body.append(figure(f, t, left + (i % 2) * col, rule + 62 + (i // 2) * 126, col, number, text, 46, 14.5))
    h = rule + 62 + 126 + 86
    body[0] = f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="4" fill="{t["paper"]}" stroke="{t["edge"]}"/>'
    svg(name, w, h, "".join(body), ALT)


def button(f, label, primary):
    size, h, pad = 14.5, 40, 20
    w = round(f["button"].width(label, size, 0.3) + 2 * pad)
    fill, edge, ink = (BRASS, BRASS, NAVY) if primary else (NAVY, "#2E4670", IVORY)
    slug = re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")
    svg(f"link-{slug}.svg", w, h, f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="3" fill="{fill}" stroke="{edge}"/>'
        + f["button"].path(label, size, pad, h / 2 + size * 0.35, ink, track=0.3), label)


def main(serif, italic, sans):
    f = {"name": Face(serif, 600), "role": Face(serif, 600, smcp=True, c2sc=True), "figure": Face(serif, 600, lnum=True),
         "statement": Face(italic, 500), "label": Face(sans, 450), "button": Face(sans, 600)}
    for theme in THEMES:
        masthead(f, theme, f"masthead-{theme}.svg")
        masthead_narrow(f, theme, f"masthead-narrow-{theme}.svg")
    # Share card, 1280x640: export to PNG for the repository's social preview.
    masthead(f, "dark", "social-card.svg", h=440, top=6, frame=False, px=(1280, 640))
    for label, primary in LINKS:
        button(f, label, primary)


if __name__ == "__main__":
    main(*sys.argv[1:4])
