# Editor basics

The [`Editor`](/api/editor) class holds one image in RGBA mode and changes it in place. Most methods return the Editor, so calls chain.

## Create an Editor

`Editor` accepts several sources:

| Source | Example |
| --- | --- |
| File path (`str` or `Path`) | `Editor("photo.png")` |
| Bytes or `BytesIO` | `Editor(data)` |
| Pillow image | `Editor(Image.open("photo.png"))` |
| `Canvas` | `Editor(Canvas((400, 200)))` |
| Another `Editor` | `Editor(other)` (makes a copy) |

```python
from io import BytesIO
from pathlib import Path

from PIL import Image

from easy_pil import Canvas, Editor

a = Editor("photo.png")
b = Editor(Path("photo.png").read_bytes())
c = Editor(BytesIO(Path("photo.png").read_bytes()))
d = Editor(Image.open("photo.png"))
e = Editor(Canvas((400, 200), color="white"))
f = Editor(a)
print(a.image.size, e.image.size, f.image is a.image)
```

To load an image from a URL, see [`Editor.from_url`](/api/editor#from-url) or [`load_image`](/api/utils#load-image).

## Save the result

| Method | Result |
| --- | --- |
| [`save(path)`](/api/editor#save) | Writes a file. The format comes from the extension. |
| [`to_bytes(fmt="PNG")`](/api/editor#to-bytes) | Returns encoded `bytes`. |
| [`image_bytes`](/api/editor#image-bytes) | A `BytesIO` with PNG data, ready to read. |

JPEG has no transparency. When you save as JPEG, transparent areas become white.

```python
from easy_pil import Editor

editor = Editor("avatar.png")
editor.save("avatar.jpg")
buffer = editor.image_bytes
print(buffer.read(8))
```

## Resize and crop

```python
from easy_pil import Editor

Editor("photo.png").resize((320, 200)).save("small.png")

# crop=True keeps the aspect ratio: the image is cropped to fill the size.
Editor("photo.png").resize((200, 200), crop=True).save("square.png")

# Crop to a box: (left, top, right, bottom).
Editor("photo.png").crop((100, 50, 500, 350)).save("cropped.png")

# Fit inside a size and keep the aspect ratio.
Editor("photo.png").thumbnail((160, 160)).save("thumb.png")
```

## Rotate and flip

```python
from easy_pil import Editor

Editor("photo.png").rotate(15, expand=True).save("rotated.png")
Editor("photo.png").flip().save("upside-down.png")
Editor("photo.png").flip(horizontal=True).save("mirrored.png")
```

`flip()` flips top to bottom. `flip(horizontal=True)` flips left to right.

## Paste and blend

[`paste`](/api/editor#paste) puts one image on top of another. The position is either `(x, y)` or a keyword: `"center"`, `"top"`, `"bottom"`, `"left"`, `"right"`, `"top-left"`, `"top-right"`, `"bottom-left"` or `"bottom-right"`.

```python
from easy_pil import Editor

background = Editor("photo.png")
avatar = Editor("avatar.png").resize((120, 120)).circle_image()

background.paste(avatar, "center")
background.paste(avatar, (20, 20), opacity=0.5)
background.save("pasted.png")
```

[`blend`](/api/editor#blend) mixes two images of any size. `alpha=0` shows only the other image, and `alpha=1` keeps only this image. `on_top=True` swaps the two.

```python
from easy_pil import Editor

Editor("photo.png").blend(Editor("avatar.png"), alpha=0.3).save("blended.png")
```

## Round shapes and masks

```python
from easy_pil import Canvas, Editor

Editor("avatar.png").circle_image().save("circle.png")
Editor("photo.png").rounded_corners(radius=32).save("rounded.png")

# A mask is a grayscale image: white is kept, black becomes transparent.
mask = Editor(Canvas((640, 400), color="black")).ellipse((120, 0), 400, 400, fill="white")
Editor("photo.png").mask(mask).save("masked.png")
```

## Adjust colors

```python
from easy_pil import Editor

editor = Editor("photo.png")
editor.brightness(1.2).contrast(1.1).saturation(0.8)
editor.blur(amount=2)
editor.save("adjusted.png")

Editor("photo.png").invert().save("inverted.png")
```

A factor of `1.0` leaves the image unchanged. Lower values reduce the effect, higher values increase it.

For filters such as sepia, glow or halftone, see [Effects](/guide/effects).

## Copy and combine

[`copy`](/api/editor#copy) returns an independent Editor. [`compose`](/api/editor#compose) puts several Editors next to each other or below each other, and replaces this Editor's image with the result.

```python
from easy_pil import Canvas, Editor

original = Editor("avatar.png")
gray = original.copy().saturation(0)

strip = Editor(Canvas((1, 1)))
strip.compose([original, gray], direction="horizontal", spacing=16)
strip.save("strip.png")
```

## Rows, columns and grids

Group an avatar and two labels with a [Row](/api/editor#row) and [Column](/api/editor#column). The layout sizes itself to the contents. Paste the whole group at one position or use it as the source for another editor.

```python
from easy_pil import Canvas, Column, Editor, Font, Grid, Row, Text

avatar = Editor("avatar.png").resize((72, 72)).circle_image()
labels = Column(
    Text("Mina", Font.poppins("bold", 26), max_width=200, overflow="ellipsis"),
    Text("Level 18", Font.poppins(size=18), color="#555555"),
    gap=8,
)
profile = Row(avatar, labels, gap=16, padding=12, align="center")
card = Editor(Canvas((360, 140), color="white"))
card.paste(profile, "center")
sheet = Grid(card, card, card, columns=2, gap=12, padding=12, color="#eeeeee")
Editor(sheet).save("profiles.png")
```
