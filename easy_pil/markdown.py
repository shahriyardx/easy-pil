"""Parse a small markdown subset and draw it on an image."""

from __future__ import annotations

import re
from collections.abc import Callable
from typing import Literal

from PIL import Image as PilImage
from PIL import ImageDraw, ImageFont
from PIL.Image import Image

from .canvas import Color
from .color import to_rgba
from .font import Font, fonts_path

Style = frozenset[str]
Run = tuple[str, Style]
FontFor = Callable[[str, int], ImageFont.FreeTypeFont]

# Earlier alternatives win at the same position. A mark must touch its text
# (no space just inside it), so "a * b * c" stays plain.
_INLINE = re.compile(
    r"`(?P<code>[^`]+)`"
    r"|\*\*(?P<bold>.+?)\*\*(?!\*)"
    r"|~~(?P<strike>.+?)~~"
    r"|\*(?![*\s])(?P<italic>.+?)(?<![\s*])\*"
    r"|(?<!\w)_(?![_\s])(?P<italic_>.+?)(?<!\s)_(?!\w)"
)

HEADING_SCALE = {"h1": 1.6, "h2": 1.3, "h3": 1.15}


def parse_inline(text: str, style: Style = frozenset()) -> list[Run]:
    """
    Split text into runs of text and style.

    Styles are ``bold``, ``italic``, ``strike`` and ``code``. Marks that do
    not close are kept as text.

    Parameters
    ----------
    text : str
        One line of markdown.
    style : frozenset[str], optional
        Style that every run gets, by default none.

    Returns
    -------
    list[tuple[str, frozenset[str]]]
        Text and style of each run, in order.

    """
    runs: list[Run] = []
    pos = 0
    for match in _INLINE.finditer(text):
        if match.start() > pos:
            runs.append((text[pos : match.start()], style))
        group = match.lastgroup or ""
        inner = match.group(group)
        kind = group.rstrip("_")
        if kind == "code":
            runs.append((inner, style | {"code"}))
        else:
            runs.extend(parse_inline(inner, style | {kind}))
        pos = match.end()
    if pos < len(text):
        runs.append((text[pos:], style))
    return runs


def parse_block(line: str) -> tuple[str, str]:
    """
    Find the block kind of one line.

    Parameters
    ----------
    line : str
        One line of markdown.

    Returns
    -------
    tuple[str, str]
        Kind (``h1``, ``h2``, ``h3``, ``bullet``, ``quote``, ``blank`` or
        ``text``) and the line without its prefix.

    """
    stripped = line.strip()
    if not stripped:
        return "blank", ""
    if match := re.match(r"(#{1,3})\s+(.*)", stripped):
        return f"h{len(match[1])}", match[2]
    if match := re.match(r"[-*+]\s+(.*)", stripped):
        return "bullet", match[1]
    if match := re.match(r">\s?(.*)", stripped):
        return "quote", match[1]
    return "text", stripped


def resolve_fonts(
    font: str | dict[str, ImageFont.FreeTypeFont | Font],
    size: int | None,
) -> tuple[FontFor, int]:
    """
    Make a function that returns the font for a variant and a pixel size.

    Parameters
    ----------
    font : str | dict[str, ImageFont.FreeTypeFont | Font]
        A bundled family name, or fonts by variant. A dict needs ``regular``;
        a missing ``bold`` or ``italic`` uses ``regular``.
    size : int | None
        Base size. None means 24 for a family name, or the size of the
        ``regular`` font of a dict.

    Returns
    -------
    tuple[Callable[[str, int], ImageFont.FreeTypeFont], int]
        The font function and the base size.

    """
    if isinstance(font, str):
        if font not in fonts_path:
            msg = (
                f"unknown font family {font!r}: use one of "
                f"{sorted(fonts_path)} or a dict of fonts"
            )
            raise ValueError(msg)
        family = getattr(Font, font)
        return (lambda variant, px: family(variant, px)), size or 24

    loaded = {k: v.font if isinstance(v, Font) else v for k, v in font.items()}
    if "regular" not in loaded:
        msg = "a font dict needs a 'regular' font"
        raise ValueError(msg)
    cache: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}

    def font_for(variant: str, px: int) -> ImageFont.FreeTypeFont:
        if (variant, px) not in cache:
            base = loaded.get(variant, loaded["regular"])
            cache[variant, px] = base if base.size == px else base.font_variant(size=px)
        return cache[variant, px]

    return font_for, size or int(loaded["regular"].size)


def _variant(style: Style) -> str:
    # There is no bold-italic file, so bold wins.
    if "bold" in style:
        return "bold"
    return "italic" if "italic" in style else "regular"


def _words(runs: list[Run]) -> list[list[Run]]:
    """Group runs into words. Spaces split words; code is never split."""
    words: list[list[Run]] = [[]]
    for chunk, style in runs:
        if "code" in style:
            words[-1].append((chunk, style))
            continue
        for i, part in enumerate(chunk.split(" ")):
            if i:
                words.append([])
            if part:
                words[-1].append((part, style))
    return [word for word in words if word]


def draw_markdown(
    image: Image,
    position: tuple[float, float],
    text: str,
    font_for: FontFor,
    size: int,
    *,
    color: Color,
    max_width: float,
    line_spacing: int,
    align: Literal["left", "center", "right"],
) -> tuple[int, int, int, int] | None:
    """
    Draw markdown text on an RGBA image.

    Returns
    -------
    tuple[int, int, int, int] | None
        Box around everything drawn, or None if nothing was drawn.

    """
    draw = ImageDraw.Draw(image)
    fill = to_rgba(color)
    code_fill = (*fill[:3], round(fill[3] * 0.18))
    pad = max(2, size // 6)
    indent = round(size * 1.2)
    bar_width = max(2, size // 8)
    x0, y = float(position[0]), float(position[1])
    boxes: list[tuple[float, float, float, float]] = []

    for line in text.split("\n"):
        kind, content = parse_block(line)
        if kind == "blank":
            y += size // 2
            continue

        px = round(size * HEADING_SCALE.get(kind, 1))
        regular = font_for("regular", px)
        ascent, descent = regular.getmetrics()
        line_height = ascent + descent
        space = regular.getlength(" ")
        left = x0 + (indent if kind in ("bullet", "quote") else 0)
        avail = max_width - (left - x0)

        def width(piece: Run, px: int = px) -> float:
            chunk, style = piece
            extra = 2 * pad if "code" in style else 0
            return font_for(_variant(style), px).getlength(chunk) + extra

        base: Style = frozenset({"bold"}) if kind in HEADING_SCALE else frozenset()
        lines: list[list[list[Run]]] = [[]]
        used = 0.0
        for word in _words(parse_inline(content, base)):
            word_width = sum(width(p) for p in word)
            if lines[-1] and used + space + word_width > avail:
                lines.append([])
                used = 0.0
            used += (space if lines[-1] else 0) + word_width
            lines[-1].append(word)

        for row, words in enumerate(lines):
            baseline = y + ascent
            row_width = sum(width(p) for w in words for p in w)
            row_width += space * max(0, len(words) - 1)
            shift = {"left": 0, "center": (avail - row_width) / 2}.get(
                align, avail - row_width
            )
            x = left + shift

            if kind == "bullet" and row == 0:
                at = (x0 + indent * 0.25, baseline)
                draw.text(at, "•", fill, font=regular, anchor="ls")
                boxes.append(draw.textbbox(at, "•", font=regular, anchor="ls"))
            if kind == "quote":
                bar = (x0, y, x0 + bar_width - 1, y + line_height + line_spacing)
                draw.rectangle(bar, fill=fill)
                boxes.append(bar)

            for word in words:
                for chunk, style in word:
                    font = font_for(_variant(style), px)
                    piece_width = width((chunk, style))
                    text_x = x
                    if "code" in style:
                        _shade(
                            image, (x, y, x + piece_width, y + line_height), code_fill
                        )
                        text_x += pad
                    at = (text_x, baseline)
                    draw.text(at, chunk, fill, font=font, anchor="ls")
                    boxes.append(draw.textbbox(at, chunk, font=font, anchor="ls"))
                    if "strike" in style:
                        mid = baseline + font.getbbox("x", anchor="ls")[1] / 2
                        draw.line(
                            [(x, mid), (x + piece_width, mid)],
                            fill=fill,
                            width=max(1, px // 14),
                        )
                    x += piece_width
                x += space
            y += line_height + line_spacing

    if not boxes:
        return None
    return (
        int(min(b[0] for b in boxes)),
        int(min(b[1] for b in boxes)),
        int(max(b[2] for b in boxes)),
        int(max(b[3] for b in boxes)),
    )


def _shade(
    image: Image,
    box: tuple[float, float, float, float],
    fill: tuple[int, int, int, int],
) -> None:
    """Blend a rounded box into the image (ImageDraw would replace pixels)."""
    left, top = max(0, round(box[0])), max(0, round(box[1]))
    right, bottom = min(image.width, round(box[2])), min(image.height, round(box[3]))
    if right <= left or bottom <= top:
        return
    layer = PilImage.new("RGBA", (right - left, bottom - top))
    radius = min(layer.size) // 4
    ImageDraw.Draw(layer).rounded_rectangle(
        (0, 0, layer.width - 1, layer.height - 1), radius, fill=fill
    )
    image.alpha_composite(layer, (left, top))
