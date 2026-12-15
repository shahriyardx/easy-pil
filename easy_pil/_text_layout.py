"""Shared measurement and drawing for single lines and wrapped text."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from itertools import islice
from typing import Literal

from PIL import ImageDraw, ImageFont, ImageOps
from PIL.Image import Image, Resampling

from ._emoji import EmojiSource, artwork, clusters, runs
from .canvas import Color
from .font import Font

Overflow = Literal["clip", "ellipsis", "shrink"]
Align = Literal["left", "center", "right"]
Box = tuple[int, int, int, int]


def bounds(boxes: Iterable[Box]) -> Box:
    items = list(boxes)
    if not items:
        return (0, 0, 0, 0)
    left, top, right, bottom = zip(*items)
    return min(left), min(top), max(right), max(bottom)


def dimensions(box: Box) -> tuple[int, int]:
    left, top, right, bottom = box
    return right - left, bottom - top


@dataclass
class Line:
    """Offsets and ink bounds relative to Pillow's left ascender anchor."""

    text: str
    parts: list[tuple[int, str, bool]]
    advance: float
    bbox: Box

    @property
    def width(self) -> int:
        return self.bbox[2] - self.bbox[0]


@dataclass
class Typesetter:
    font: ImageFont.FreeTypeFont
    stroke: int
    emoji: EmojiSource

    @property
    def icon_top(self) -> int:
        # Place the lower 12% of an emoji below the text baseline.
        return self.font.getmetrics()[0] - round(self.font.size * 0.88)

    def line(self, text: str) -> Line:
        x = 0.0
        boxes = []
        parts = []
        for value, icon in runs(text, self.emoji):
            offset = round(x)
            parts.append((offset, value, icon))
            if icon:
                size = round(self.font.size)
                top = self.icon_top
                boxes.append((offset, top, offset + size, top + size))
                x += size
            else:
                left, top, right, bottom = self.font.getbbox(
                    value, stroke_width=self.stroke
                )
                boxes.append((offset + left, top, offset + right, bottom))
                x += self.font.getlength(value)
        return Line(text, parts, x, bounds(boxes))

    def draw(
        self,
        image: Image,
        line: Line,
        x: float,
        y: float,
        color: Color,
        stroke_fill: Color,
    ) -> None:
        draw = ImageDraw.Draw(image)
        for offset, value, icon in line.parts:
            if not icon:
                draw.text(
                    (x + offset, y),
                    value,
                    fill=color,
                    font=self.font,
                    stroke_width=self.stroke,
                    stroke_fill=stroke_fill,
                )
                continue
            size = round(self.font.size)
            top = int(y) + self.icon_top
            art = artwork(value, self.emoji)
            if art is None:
                # Keep the reserved space even if the CDN has no such emoji.
                draw.rectangle(
                    (x + offset, top, x + offset + size - 1, top + size - 1),
                    outline=color,
                )
                continue
            tile = ImageOps.contain(
                art.convert("RGBA"), (size, size), Resampling.LANCZOS
            )
            image.alpha_composite(
                tile,
                (
                    int(x) + offset + (size - tile.width) // 2,
                    top + (size - tile.height) // 2,
                ),
            )

    def wrap(self, text: str, width: float, constrained: bool) -> Iterator[Line]:
        # Preserve the original whitespace and advance rules for unbounded calls.
        paragraphs = text.split("\n") if constrained else [text]
        for paragraph in paragraphs:
            line = None
            for word in paragraph.split():
                candidate = self.line(f"{line.text} {word}" if line else word)
                length = candidate.width if constrained else candidate.advance
                if line and length > width:
                    yield line
                    candidate = self.line(word)
                if constrained and candidate.width > width:
                    line = None
                    for unit in clusters(word, self.emoji):
                        candidate = self.line(line.text + unit if line else unit)
                        if line and candidate.width > width:
                            yield line
                            candidate = self.line(unit)
                        line = candidate
                else:
                    line = candidate
            if line:
                yield line
            elif constrained:
                yield self.line("")

    def shorten(self, text: str, width: float, suffix: str) -> Line:
        """Fit a suffix without splitting a grapheme or a custom emoji."""
        units = list(clusters(text, self.emoji))
        while units:
            line = self.line("".join(units).rstrip() + suffix)
            if line.width <= width:
                return line
            units.pop()
        marker = self.line(suffix)
        return marker if marker.width <= width else self.line("")


@dataclass
class Block:
    style: Typesetter
    lines: list[tuple[Line, float, float]]

    @property
    def bbox(self) -> Box:
        return self._bounds_at(0, 0)

    def _bounds_at(self, left: float, top: float) -> Box:
        return bounds(
            (
                int(left + x + line.bbox[0]),
                int(top + y + line.bbox[1]),
                int(left + x + line.bbox[2]),
                int(top + y + line.bbox[3]),
            )
            for line, x, y in self.lines
            if line.text
        )

    def draw(
        self,
        image: Image,
        position: tuple[float, float],
        color: Color,
        stroke_fill: Color,
    ) -> Box:
        x, y = position
        for line, dx, dy in self.lines:
            self.style.draw(image, line, x + dx, y + dy, color, stroke_fill)
        return self._bounds_at(x, y)


def single_line(
    text: str,
    font: ImageFont.FreeTypeFont | None,
    stroke: int,
    emoji: EmojiSource,
    anchor: str,
) -> Block:
    if font is None:
        default = ImageFont.load_default()
        if not isinstance(default, ImageFont.FreeTypeFont):
            raise RuntimeError("Text layout requires Pillow with FreeType support")
        font = default
    style = Typesetter(font, stroke, emoji)
    line = style.line(text)
    ascent, descent = font.getmetrics()
    horizontal = {"l": 0, "m": line.advance / 2, "r": line.advance}
    vertical = {
        "a": 0,
        "t": line.bbox[1],
        "m": (ascent + descent) / 2,
        "s": ascent,
        "b": line.bbox[3],
        "d": ascent + descent,
    }
    if len(anchor) != 2 or anchor[0] not in horizontal or anchor[1] not in vertical:
        raise ValueError(f"invalid anchor: {anchor}")
    return Block(
        style, [(line, -round(horizontal[anchor[0]]), -round(vertical[anchor[1]]))]
    )


def text_block(
    text: str,
    font: Font | ImageFont.FreeTypeFont,
    width: float,
    *,
    align: Align = "left",
    line_spacing: int = 4,
    stroke_width: int | None = None,
    max_lines: int | None = None,
    overflow: Overflow | None = None,
    min_size: int = 1,
    emoji: EmojiSource = False,
) -> Block:
    if width <= 0:
        raise ValueError("max_width must be positive")
    if max_lines is not None and max_lines < 1:
        raise ValueError("max_lines must be positive")
    if overflow not in (None, "clip", "ellipsis", "shrink"):
        raise ValueError("overflow must be clip, ellipsis or shrink")
    if isinstance(font, Font):
        font = font.font
    if min_size < 1 or (overflow == "shrink" and min_size > font.size):
        raise ValueError("min_size must be positive and cannot exceed the font size")
    if overflow and max_lines is None:
        max_lines = 1
    constrained = max_lines is not None or bool(emoji)

    def layout(face: ImageFont.FreeTypeFont) -> tuple[Typesetter, list[Line], bool]:
        style = Typesetter(face, stroke_width or 0, emoji)
        wrapped = style.wrap(text, width, constrained)
        lines = list(islice(wrapped, max_lines + 1)) if max_lines else list(wrapped)
        fits = (max_lines is None or len(lines) <= max_lines) and all(
            line.width <= width for line in lines
        )
        return style, lines, fits

    style, lines, fits = layout(font)
    if overflow == "shrink" and not fits:
        low, high = min_size, int(font.size) - 1
        while low <= high:
            size = (low + high) // 2
            trial = layout(font.font_variant(size=size))
            if trial[2] or size == min_size:
                style, lines, fits = trial
                low = size + 1
            else:
                high = size - 1

    if max_lines and not fits:
        lines = lines[:max_lines]
        suffix = "…" if overflow in ("ellipsis", "shrink") else ""
        lines[-1] = style.shorten(lines[-1].text, width, suffix)

    placed = []
    y = 0
    for line in lines:
        if constrained and line.width > width:
            line = style.line("")
        length = line.width if constrained else line.advance
        dx = {"left": 0, "center": (width - length) / 2, "right": width - length}[align]
        x = int(dx) - line.bbox[0] if constrained else dx
        placed.append((line, x, y))
        height = (
            line.bbox[3] - style.stroke if line.text else sum(style.font.getmetrics())
        )
        if constrained:
            height = max(height + style.stroke, style.font.getmetrics()[0])
        y += height + line_spacing
    return Block(style, placed)
