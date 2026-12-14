# Text

`Text` is one part of a [`rich_text`](/api/editor#rich-text) line: a string with its own font and color.

## Text

A piece of text with a font and a color.

```py
Text(text: str, font: PIL.ImageFont.FreeTypeFont | easy_pil.font.Font, color: int | str | tuple[int, int, int] | tuple[int, int, int, int] = "black", anchor: str | None = None)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `text` | `str` | — | Text. |
| `font` | `PIL.ImageFont.FreeTypeFont \| easy_pil.font.Font` | — | Font for text. |
| `color` | `int \| str \| tuple[int, int, int] \| tuple[int, int, int, int]` | `"black"` | Font color. |

### getsize

```py
getsize() -> tuple[float, float]
```

Get the width and height of the text.

Returns `tuple[float, float]`: Width and height of the text bounding box.
