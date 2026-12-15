"""Regression checks for text fitting, measurement, and inline images."""

import asyncio

import pytest
from PIL import Image, ImageChops

from easy_pil import AsyncEditor, Canvas, Editor, Font, Text, _emoji

FONT = Font.poppins(size=28)


def card():
    return Editor(Canvas((500, 200)))


@pytest.mark.parametrize("align", ["left", "center", "right"])
@pytest.mark.parametrize("mode", ["ellipsis", "shrink", "clip"])
def test_measure_then_draw(align, mode):
    editor = card()
    text = "A long user name with a verylongword"
    opts = dict(max_width=142, max_lines=2, align=align, overflow=mode, stroke_width=2)
    width, height = editor.measure_text_box(text, FONT, **opts)
    assert editor.last_text_bbox == (0, 0, 0, 0)
    assert editor.image.getbbox() is None
    assert editor.text_box((20, 2), text, FONT, **opts) is editor
    assert editor.last_text_size == (width, height)
    left, _, right, _ = editor.image.getbbox()
    assert 20 <= left < right <= 162
    assert 0 < width <= 142 and height > 0


def test_ellipsis_and_clip():
    for mode, expected in (("ellipsis", "First…"), ("clip", "First")):
        actual = card().text_box(
            (0, 0), "First\nSecond", FONT, max_width=180, overflow=mode
        )
        reference = card().text_box((0, 0), expected, FONT, max_width=180, max_lines=1)
        assert actual.image.tobytes() == reference.image.tobytes()
    assert card().text_box(
        (0, 0), "Too wide", FONT, max_width=1, overflow="ellipsis"
    ).last_text_size == (0, 0)


def test_shrink_largest_fit_and_minimum():
    text = "Welcome"
    original_size = FONT.size
    width = 90
    size = max(
        i
        for i in range(1, original_size + 1)
        if card().measure_text(text, FONT.font_variant(size=i))[0] <= width
    )
    editor = card().text_box((0, 0), text, FONT, max_width=width, overflow="shrink")
    assert editor.last_text_size == editor.measure_text(
        text, FONT.font_variant(size=size)
    )
    assert FONT.size == original_size
    opts = dict(max_width=width, max_lines=1, min_size=25)
    actual = card().text_box((0, 0), text, FONT, overflow="shrink", **opts)
    expected = card().text_box(
        (0, 0), text, FONT.font_variant(size=25), overflow="ellipsis", **opts
    )
    assert actual.image.tobytes() == expected.image.tobytes()


@pytest.mark.parametrize(
    "opts",
    [
        {"max_lines": 0},
        {"overflow": "cut"},
        {"max_width": -1},
        {"overflow": "shrink", "min_size": 40},
    ],
)
def test_invalid_limits(opts):
    with pytest.raises(ValueError):
        card().text_box((0, 0), "Name", FONT, **opts)


def test_emoji_mapping_and_alignment(monkeypatch):
    def no_download(url):
        pytest.fail(url)

    monkeypatch.setattr(_emoji, "_download", no_download)
    icon = Image.new("RGBA", (30, 30), "red")
    icons = {"👩🏾‍💻": icon, "<:badge:123>": icon, "🇧🇩": icon}
    editor = card()
    text = "".join(icons)
    assert editor.measure_text(text, FONT, emoji=icons) == (84, 28)
    editor.text((100, 50), text, FONT, emoji=icons, anchor="mt")
    assert editor.last_text_bbox == editor.image.getbbox() == (58, 50, 142, 78)
    assert icon.size == (30, 30)
    editor = card().text_box((0, 0), text, FONT, max_width=28, max_lines=2, emoji=icons)
    assert editor.last_text_size[0] == 28
    assert editor.last_text_size[1] > 56
    editor = card().rich_text((100, 0), [Text(text, FONT, emoji=icons)], align="right")
    assert editor.image.getbbox() == (16, 0, 100, 28)


def test_emoji_sources_cache_and_fallback(monkeypatch):
    urls = []

    def fetch(url):
        urls.append(url)
        if "discordapp" in url:
            raise OSError("offline")
        return Image.new("RGBA", (72, 72), "red")

    monkeypatch.setattr(_emoji, "load_image", fetch)
    _emoji._download.cache_clear()
    try:
        text = "Hi ❤️❤️<a:party:123456>"
        editor = card()
        size = editor.measure_text(text, FONT, emoji=True)
        assert not urls
        editor.text((0, 0), text, FONT, emoji=True)
        assert editor.last_text_size == size
        assert len(urls) == 2
        assert urls[0].endswith("/2764.png")
        assert urls[1] == "https://cdn.discordapp.com/emojis/123456.png"
        assert editor.image.getpixel((size[0] - 1, 1))[3] > 0
    finally:
        _emoji._download.cache_clear()


def test_ellipsis_preserves_graphemes():
    unit = "e\u0301"
    editor = card()
    width = editor.measure_text(unit + "…", FONT)[0]
    editor.text_box((0, 0), unit * 8, FONT, max_width=width, overflow="ellipsis")
    expected = card().text_box((0, 0), unit + "…", FONT, max_width=width, max_lines=1)
    assert (
        ImageChops.difference(editor.image, expected.image).getbbox(alpha_only=False)
        is None
    )


def test_async_measurement():
    async def render():
        editor = AsyncEditor(Canvas((200, 100)))
        opts = dict(max_width=100, overflow="ellipsis")
        size = await editor.measure_text_box("A long name", FONT, **opts)
        await editor.text_box((5, 5), "A long name", FONT, **opts)
        assert editor.editor.last_text_size == size

    asyncio.run(render())
