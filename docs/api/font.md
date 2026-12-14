# Font

Load fonts for text methods. The static methods return bundled fonts as Pillow `FreeTypeFont` objects. See [Text and fonts](/guide/text-and-fonts).

## Font

A font loaded from a `.ttf` or `.otf` file.

```py
Font(path: str, size: int = 10, **kwargs: Any)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `path` | `str` | — | Path of font. |
| `size` | `int` | `10` | Size of font. |

### poppins

```py
Font.poppins(variant: Literal['regular', 'bold', 'italic', 'light'] = "regular", size: int = 10) -> PIL.ImageFont.FreeTypeFont
```

Poppins font. (staticmethod)

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `variant` | `Literal['regular', 'bold', 'italic', 'light']` | `"regular"` | Font variant. |
| `size` | `int` | `10` | Font size. |

### montserrat

```py
Font.montserrat(variant: Literal['regular', 'bold', 'italic', 'light'] = "regular", size: int = 10) -> PIL.ImageFont.FreeTypeFont
```

Montserrat font. (staticmethod)

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `variant` | `Literal['regular', 'bold', 'italic', 'light']` | `"regular"` | Font variant. |
| `size` | `int` | `10` | Font size. |

### caveat

```py
Font.caveat(variant: Literal['regular', 'bold', 'italic', 'light'] = "regular", size: int = 10) -> PIL.ImageFont.FreeTypeFont
```

Caveat font. (staticmethod)

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `variant` | `Literal['regular', 'bold', 'italic', 'light']` | `"regular"` | Font variant. |
| `size` | `int` | `10` | Font size. |

### getsize

```py
getsize(text: str) -> tuple[float, float]
```

Get the width and height of the text.

Returns `tuple[float, float]`: Width and height of the text bounding box.
