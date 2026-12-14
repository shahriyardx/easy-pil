# Canvas

`Canvas` makes a blank image. Pass it to [`Editor`](/api/editor) to draw on it.

## Canvas

A blank RGBA image. Give either `size` or both `width` and `height`. `color` can be a color or a [gradient](/api/gradients).

```py
Canvas(size: tuple[int, int] | None = None, width: int = 0, height: int = 0, color: int | str | tuple[int, int, int] | tuple[int, int, int, int] | easy_pil.gradient.Gradient = 0)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `size` | `tuple[int, int] \| None` | `None` | Size of image. |
| `width` | `int` | `0` | Width of image. |
| `height` | `int` | `0` | Height of image. |
| `color` | `int \| str \| tuple[int, int, int] \| tuple[int, int, int, int] \| easy_pil.gradient.Gradient` | `0` | Color or Gradient of image. |

Raises `ValueError` when no size is given.

```python
from easy_pil import Canvas, Editor, LinearGradient

plain = Canvas((400, 200), color="white")
faded = Canvas(width=400, height=200, color=LinearGradient(["#121211", "#e4e1d9"]))
Editor(faded).save("canvas.png")
```
