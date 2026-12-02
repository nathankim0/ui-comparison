#!/usr/bin/env python3
"""Arrange two ordered groups of local screenshots in a single PNG."""

import argparse
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


MARGIN = 42
GAP = 24
GROUP_GAP = 44
IMAGE_TOP = 210
MAX_PIXELS = 40_000_000


def get_frame(path, width, max_height):
    with Image.open(path) as source:
        frame = ImageOps.exif_transpose(source)
        height = max(1, round(width * frame.height / frame.width))
        if height > max_height:
            raise ValueError(f"{path} is too tall for this canvas. Use a smaller --panel-width.")
        return frame.convert("RGBA").resize((width, height), Image.Resampling.LANCZOS)


def draw_label(draw, position, text, size, limit, color, font_path, anchor="lm"):
    if font_path is None and not text.isascii():
        raise ValueError("Pass --font with a local font that covers non-ASCII text.")
    for point_size in range(size, 15, -1):
        font = ImageFont.truetype(str(font_path), point_size) if font_path else ImageFont.load_default(point_size)
        if "\n" not in text and draw.textlength(text, font=font) <= limit:
            draw.text(position, text, font=font, fill=color, anchor=anchor)
            return
    raise ValueError(f"Use a shorter single-line label: {text!r}")


def compose(args):
    groups = []
    for title, color, ink, entries in (
        ("AS-IS", "#69717E", "#FFFFFF", args.before),
        ("TO-BE", "#F1AD25", "#271E12", args.after),
    ):
        group_width = len(entries) * (args.panel_width + GAP) - GAP
        groups.append((title, color, ink, group_width, entries))

    width = sum(group[3] for group in groups) + 2 * MARGIN + GROUP_GAP
    footer = 76 if args.note else 40
    max_height = MAX_PIXELS // width - IMAGE_TOP - footer
    if max_height < 1:
        raise ValueError("Use fewer screenshots or a smaller --panel-width.")

    frames = []
    for _, _, _, _, entries in groups:
        frames.append([(label, get_frame(path, args.panel_width, max_height)) for label, path in entries])
    bottom = IMAGE_TOP + max(frame.height for group in frames for _, frame in group)

    canvas = Image.new("RGB", (width, bottom + footer), "#F2F3F5")
    draw = ImageDraw.Draw(canvas)
    draw_label(draw, (MARGIN, 51), args.title, 40, width - 2 * MARGIN, "#20242B", args.font)

    x = MARGIN
    for (title, color, ink, group_width, _), group in zip(groups, frames):
        draw.rounded_rectangle((x, 99, x + group_width - 1, 148), radius=12, fill=color)
        draw_label(draw, (x + group_width / 2, 123), title, 27, group_width, ink, args.font, "mm")
        for index, (label, frame) in enumerate(group):
            left = x + index * (args.panel_width + GAP)
            draw_label(draw, (left + frame.width / 2, 179), label, 24, frame.width, "#252A31", args.font, "mm")
            if index:
                arrow = left - GAP // 2
                draw.line((arrow - 6, 179, arrow + 6, 179), fill="#69717E", width=2)
                draw.line((arrow + 2, 175, arrow + 6, 179, arrow + 2, 183), fill="#69717E", width=2)
            canvas.paste(frame, (left, IMAGE_TOP), frame)
            draw.rectangle(
                (left - 1, IMAGE_TOP - 1, left + frame.width, IMAGE_TOP + frame.height),
                outline="#CDD2DA",
            )
        x += group_width + GROUP_GAP

    if args.note:
        draw_label(draw, (MARGIN, bottom + 35), args.note, 19, width - 2 * MARGIN, "#535D68", args.font)
    return canvas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for side in ("--before", "--after"):
        parser.add_argument(side, nargs=2, metavar=("LABEL", "IMAGE"), action="append", required=True)
    parser.add_argument("--title", default="UI comparison")
    parser.add_argument("--note", help="One line of capture provenance")
    parser.add_argument("--font", type=Path, help="TTF, OTF or TTC with the required glyphs")
    parser.add_argument("--panel-width", type=int, default=520)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 240 <= args.panel_width <= 1800:
        parser.error("--panel-width must be between 240 and 1800")
    if args.output.suffix.lower() != ".png":
        parser.error("--output must end in .png")

    try:
        with BytesIO() as encoded:
            compose(args).save(encoded, "PNG", optimize=True)
            with args.output.open("xb") as output:
                output.write(encoded.getvalue())
    except (OSError, ValueError, Image.DecompressionBombError) as error:
        parser.exit(1, f"Could not make comparison: {error}\n")
    print(args.output)


if __name__ == "__main__":
    main()
