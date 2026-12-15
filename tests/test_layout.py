"""Check layout coordinates, nesting and compositing."""

import pytest
from PIL import Image

from easy_pil import Canvas, Column, Editor, Font, Grid, Row, Text


def test_nested_layout():
    avatar = Editor(Canvas((10, 10), color="red"))
    labels = Column(
        Canvas((4, 3), color="blue"),
        Image.new("RGB", (2, 2), "green"),
        align="end",
        gap=1,
    )
    row = Row(avatar, labels, gap=2, padding=1, align="center")
    assert row.size == (18, 12)
    assert row.image.getpixel((0, 0))[3] == 0
    assert row.image.getpixel((13, 3)) == (0, 0, 255, 255)
    assert row.image.getpixel((15, 7)) == (0, 128, 0, 255)
    editor = Editor(Canvas((40, 40))).paste(row, "center")
    assert editor.image.getbbox() == (12, 15, 28, 25)
    assert avatar.image.size == (10, 10)


def test_grid_sizes_each_column_and_row():
    child = Canvas((4, 6), color=(255, 0, 0, 128))
    grid = Grid(
        child,
        Canvas((8, 3)),
        Canvas((6, 8), color="green"),
        columns=2,
        padding=2,
        gap=3,
        align="end",
        color="white",
    )
    assert grid.size == (21, 21)
    assert grid.image.getpixel((2, 2)) == (255, 255, 255, 255)
    assert grid.image.getpixel((4, 2)) == (255, 127, 127, 255)
    assert grid.image.getpixel((2, 11)) == (0, 128, 0, 255)


def test_layout_text_uses_smart_bounds():
    label = Text(
        "An unusually long name",
        Font.poppins("italic", 24),
        max_width=105,
        overflow="ellipsis",
    )
    icon = Text(
        "🔥", Font.poppins(size=24), emoji={"🔥": Image.new("RGB", (10, 10), "red")}
    )
    row = Row(label, icon, gap=5)
    assert row.size == (label.getsize()[0] + 29, max(label.getsize()[1], 24))
    assert row.size[0] <= 134
    assert row.image.getpixel((row.size[0] - 1, 0)) == (255, 0, 0, 255)


def test_layout_validation():
    with pytest.raises(ValueError):
        Row()
    with pytest.raises(ValueError):
        Column(Canvas((2, 2)), gap=-1)
    with pytest.raises(ValueError):
        Grid(Canvas((2, 2)), columns=0)
    with pytest.raises(TypeError):
        Row("plain string")
