#!/usr/bin/env python3
"""Sum up 29 November 2026's world news in one image.

Entry for the make.fun bounty "Sum up 29 November's world news in one image"
(https://make.fun/bounty/news-image-20261129).

Reads the day's news from news.json (bundled in this repo, no network),
draws a 1024x1024 infographic with Pillow and writes it to
/output/entry.png (or $OUTPUT_PATH, falling back to ./output/entry.png
when /output is not writable).

Deterministic: fixed data, fixed fonts, fixed layout, no randomness,
no clock, no network. Running it twice produces byte-identical output.
"""

import json
import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- constants

WIDTH, HEIGHT = 1024, 1024

NAVY = (16, 42, 67)        # header band
AMBER = (242, 169, 0)      # accent / date line
INK = (31, 41, 55)         # headline text
MUTED = (107, 114, 128)    # footer / divider text
DIVIDER = (229, 231, 235)  # hairline between stories
WHITE = (255, 255, 255)
BG = (255, 255, 255)

HEADER_H = 176
FOOTER_H = 46
ITEM_TOP = HEADER_H + 14
ITEM_AREA_H = HEIGHT - FOOTER_H - ITEM_TOP

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def load_font(bold: bool, size: int) -> ImageFont.FreeTypeFont:
    """Load DejaVu Sans (bold or regular) at a fixed size."""
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for path in (
        f"/usr/share/fonts/truetype/dejavu/{name}",
        f"/usr/share/fonts/{name}",
        name,
    ):
        try:
            return ImageFont.truetype(path, size)
        except (OSError, IOError):
            continue
    return ImageFont.load_default(size=size)


def hex_to_rgb(value: str) -> tuple:
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font, max_width: int):
    """Wrap text into at most two lines that fit max_width, by words.

    Lines are balanced: after a greedy wrap, words move from the end of
    line 1 to the start of line 2 while both lines still fit and the two
    lines get closer in length, so a single short word never dangles
    alone on line 2.
    """
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    # Headlines are short; if a third line ever appears, merge the tail
    # into line 2 with an ellipsis so the layout never overflows.
    while len(lines) > 2:
        lines[1] = lines[1] + " " + lines.pop(2)
    if len(lines) == 2 and draw.textlength(lines[1], font=font) > max_width:
        while lines[1] and draw.textlength(lines[1] + "...", font=font) > max_width:
            lines[1] = lines[1][:-1].rstrip()
        lines[1] += "..."
    # Balance the two lines, unless line 2 was already cut with "...".
    if len(lines) == 2 and not lines[1].endswith("..."):

        def gap(a, b):
            return abs(draw.textlength(a, font=font) - draw.textlength(b, font=font))

        while " " in lines[0]:
            head, _, tail = lines[0].rpartition(" ")
            moved = tail + " " + lines[1]
            if draw.textlength(moved, font=font) > max_width:
                break
            if gap(head, moved) >= gap(lines[0], lines[1]):
                break
            lines[0], lines[1] = head, moved
    return lines


def draw_news_image(data: dict) -> Image.Image:
    img = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(img)

    title_font = load_font(bold=True, size=68)
    date_font = load_font(bold=True, size=30)
    sub_font = load_font(bold=False, size=24)
    tag_font = load_font(bold=True, size=21)
    headline_font = load_font(bold=False, size=29)
    number_font = load_font(bold=True, size=28)
    footer_font = load_font(bold=False, size=20)

    # ---------------------------------------------------------- header band
    draw.rectangle([0, 0, WIDTH, HEADER_H], fill=NAVY)
    draw.rectangle([0, HEADER_H - 6, WIDTH, HEADER_H], fill=AMBER)
    draw.text((56, 26), data["title"], font=title_font, fill=WHITE)
    draw.text((58, 108), data["date"].upper(), font=date_font, fill=AMBER)
    # subtitle, right-aligned on the date line
    sub = data["subtitle"]
    sub_w = draw.textlength(sub, font=sub_font)
    draw.text((WIDTH - 56 - sub_w, 112), sub, font=sub_font, fill=(203, 213, 225))

    # ---------------------------------------------------------- news items
    items = data["items"]
    row_h = ITEM_AREA_H // len(items)
    text_x = 152
    text_w = WIDTH - 56 - text_x
    for i, item in enumerate(items):
        top = ITEM_TOP + i * row_h
        if i:
            draw.line([56, top, WIDTH - 56, top], fill=DIVIDER, width=2)

        # numbered circle
        cx, cy, r = 84, top + row_h // 2, 30
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY)
        num = str(i + 1)
        nw = draw.textlength(num, font=number_font)
        nh = number_font.getbbox(num)[3]
        draw.text((cx - nw / 2, cy - nh / 2 - 2), num, font=number_font, fill=WHITE)

        # tag chip: light tint of the tag color behind the tag text
        tag_color = hex_to_rgb(item["color"])
        tag_y = top + 18
        tag_w = draw.textlength(item["tag"], font=tag_font)
        tint = tuple(int(0.12 * c + 0.88 * 255) for c in tag_color)
        draw.rounded_rectangle(
            [text_x - 10, tag_y - 3, text_x + tag_w + 10, tag_y + 26],
            radius=8,
            fill=tint,
        )
        draw.text((text_x, tag_y), item["tag"], font=tag_font, fill=tag_color)
        lines = wrap_text(draw, item["headline"], headline_font, text_w)
        line_h = 38
        for j, line in enumerate(lines):
            draw.text(
                (text_x, tag_y + 30 + j * line_h),
                line,
                font=headline_font,
                fill=INK,
            )

    # ---------------------------------------------------------- footer
    footer = data["footer"]
    fw = draw.textlength(footer, font=footer_font)
    draw.text(
        ((WIDTH - fw) / 2, HEIGHT - FOOTER_H + 10),
        footer,
        font=footer_font,
        fill=MUTED,
    )

    return img


def output_path() -> Path:
    """Bounty path first, then a local fallback if /output is not writable."""
    candidates = []
    if os.environ.get("OUTPUT_PATH"):
        candidates.append(Path(os.environ["OUTPUT_PATH"]))
    candidates.append(Path("/output/entry.png"))
    candidates.append(Path(__file__).resolve().parent / "output" / "entry.png")
    for path in candidates:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            probe = path.parent / ".write_test"
            probe.write_bytes(b"")
            probe.unlink()
            return path
        except OSError:
            continue
    return candidates[-1]


def main() -> int:
    here = Path(__file__).resolve().parent
    with open(here / "news.json", encoding="utf-8") as fh:
        data = json.load(fh)

    img = draw_news_image(data)
    out = output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, format="PNG")
    print(f"Wrote {out} ({img.width}x{img.height}, {out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
