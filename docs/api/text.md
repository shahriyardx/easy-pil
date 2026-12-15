# Text

`Text` is one part of a [`rich_text`](/api/editor#rich-text) line: a string with its own font and color.

## Text

A piece of text with a font and a color.

```py
Text(text: str, font: PIL.ImageFont.FreeTypeFont | easy_pil.font.Font, color: int | str | tuple[int, int, int] | tuple[int, int, int, int] = "black", anchor: str | None = None, *, max_width=None, max_lines=None, overflow=None, min_size=1, emoji=False)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `text` | `str` | — | Text. |
| `font` | `PIL.ImageFont.FreeTypeFont \| easy_pil.font.Font` | — | Font for text. |
| `color` | `int \| str \| tuple[int, int, int] \| tuple[int, int, int, int]` | `"black"` | Font color. |

In [Row](/api/editor#row), [Column](/api/editor#column) and [Grid](/api/editor#grid), pass `max_width` to enable wrapping. The layout uses the same `max_lines`, `overflow` and `min_size` options as [text_box](/api/editor#text-box). The parent layout controls alignment. In `rich_text`, each part stays inline and can set its own `anchor`. Both uses accept [emoji](/guide/text-and-fonts#emoji).

### getsize

```py
getsize() -> tuple[float, float]
```

Get the width and height of the text.

Returns `tuple[float, float]`: Width and height of the text bounding box.
