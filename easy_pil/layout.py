"""Content-sized layouts that can be pasted anywhere a Canvas is accepted."""

from itertools import accumulate
from typing import Literal

from PIL import Image

from ._text_layout import dimensions
from .canvas import Canvas, Color
from .editor import Editor
from .gradient import Gradient
from .text import Text

Item = Canvas | Editor | Image.Image | Text
Alignment = Literal["start", "center", "end"]


def _image(item: Item) -> Image.Image:
    if isinstance(item, Text):
        block = item._layout()
        left, top, _, _ = block.bbox
        tile = Image.new("RGBA", dimensions(block.bbox))
        block.draw(tile, (-left, -top), item.color, "black")
        return tile
    if isinstance(item, (Editor, Canvas)):
        return item.image
    if isinstance(item, Image.Image):
        return item if item.mode == "RGBA" else item.convert("RGBA")
    raise TypeError("layout items must be Text, Canvas, Editor or Pillow images")


def _offset(extra: int, align: Alignment) -> int:
    if align == "center":
        return extra // 2
    if align == "end":
        return extra
    return 0


class Grid(Canvas):
    """Place items in row order, sizing each track to its largest child."""

    def __init__(
        self,
        *items: Item,
        columns: int,
        gap: int = 0,
        padding: int = 0,
        align: Alignment = "start",
        color: Color | Gradient = 0,
    ) -> None:
        if not items:
            raise ValueError("a layout needs at least one item")
        if columns < 1:
            raise ValueError("columns must be positive")
        if gap < 0 or padding < 0:
            raise ValueError("gap and padding must be non-negative")
        if align not in ("start", "center", "end"):
            raise ValueError("align must be start, center or end")

        images = [_image(item) for item in items]
        columns = min(columns, len(items))
        widths = [max(im.width for im in images[i::columns]) for i in range(columns)]
        heights = [
            max(im.height for im in images[i : i + columns])
            for i in range(0, len(images), columns)
        ]
        xs = list(accumulate((w + gap for w in widths), initial=padding))
        ys = list(accumulate((h + gap for h in heights), initial=padding))
        super().__init__((xs[-1] - gap + padding, ys[-1] - gap + padding), color=color)
        for index, image in enumerate(images):
            row, col = divmod(index, columns)
            x = xs[col] + _offset(widths[col] - image.width, align)
            y = ys[row] + _offset(heights[row] - image.height, align)
            if image.width and image.height:
                self.image.alpha_composite(image, (x, y))


class Row(Grid):
    """Arrange items horizontally with vertical alignment."""

    def __init__(
        self,
        *items: Item,
        gap: int = 0,
        padding: int = 0,
        align: Alignment = "start",
        color: Color | Gradient = 0,
    ) -> None:
        super().__init__(
            *items,
            columns=len(items),
            gap=gap,
            padding=padding,
            align=align,
            color=color,
        )


class Column(Grid):
    """Arrange items vertically with horizontal alignment."""

    def __init__(
        self,
        *items: Item,
        gap: int = 0,
        padding: int = 0,
        align: Alignment = "start",
        color: Color | Gradient = 0,
    ) -> None:
        super().__init__(
            *items, columns=1, gap=gap, padding=padding, align=align, color=color
        )
