# Color

Turn any supported color into a tuple. Supported colors: names, hex strings (with or without alpha), RGB and RGBA tuples.

## to_rgb

```py
to_rgb(color: Color) -> tuple[int, int, int]
```

Normalize any supported color into an RGB 3-tuple, dropping alpha.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `color` | `Color` | — | Color as `int` (`0xRRGGBB`), string name/hex, RGB 3-tuple, or RGBA 4-tuple. |

Returns `tuple[int, int, int]`: The color as `(r, g, b)` with every channel clamped to 0-255.

## to_rgba

```py
to_rgba(color: Color, *, alpha: int = 255) -> tuple[int, int, int, int]
```

Normalize any supported color into an RGBA 4-tuple.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `color` | `Color` | — | Color as `int` (`0xRRGGBB`), string name/hex, RGB 3-tuple, or RGBA 4-tuple. |
| `alpha` | `int` | `255` | Alpha applied when the color carries no explicit alpha channel (strings without alpha, ints, and 3-tuples). |

Returns `tuple[int, int, int, int]`: The color as `(r, g, b, a)` with every channel clamped to 0-255.

```python
from easy_pil import to_rgb, to_rgba

assert to_rgb("#ffffff") == (255, 255, 255)
assert to_rgba("black", alpha=0) == (0, 0, 0, 0)
```
