# GIFs

[`GifEditor`](/api/gif-editor) applies Editor calls to every frame of an animated GIF.

## Edit every frame

Call an Editor method that edits the image on a `GifEditor`. The call is stored and runs on each frame when you save. Methods that return something else, such as `to_bytes()` or `copy()`, raise `AttributeError`.

```python
from PIL import Image

from easy_pil import Font, GifEditor

# Make a small 3-frame GIF to edit.
frames = [Image.new("RGB", (240, 120), color) for color in ("#121211", "#3a3936", "#6f6c66")]
frames[0].save("input.gif", save_all=True, append_images=frames[1:], duration=300, loop=0)

gif = GifEditor("input.gif")
gif.text((24, 36), "easy-pil", font=Font.poppins("bold", size=36), color="white")
gif.rounded_corners(16)
gif.save("output.gif")
```

`GifEditor` accepts a file path, a `Path`, a `BytesIO` or an open Pillow GIF.

## Save or get bytes

- [`save(path)`](/api/gif-editor#save) writes the GIF. Extra keyword arguments go to Pillow's `save`.
- [`image_bytes`](/api/gif-editor#image-bytes) returns a `BytesIO` with the GIF data.

```python
from PIL import Image

from easy_pil import GifEditor

frames = [Image.new("RGB", (120, 120), color) for color in ("black", "white")]
frames[0].save("blink.gif", save_all=True, append_images=frames[1:], duration=500, loop=0)

with GifEditor("blink.gif") as gif:
    gif.resize((60, 60))
    data = gif.image_bytes.getvalue()
print(len(data))
```

Using `GifEditor` in a `with` block closes the source file at the end.

## Timing and loops

Each output frame keeps the duration of its source frame. The loop setting is kept too. To change them, pass Pillow options to `save`, for example `gif.save("out.gif", duration=100, loop=0)`.

## Memory

Frames are decoded one at a time while the stored calls run. Saving still needs every output frame in memory at once, because Pillow writes all frames in one call.

## Return values

Calls on `GifEditor` return `None`, so they do not chain. Write one call per line. For an awaitable version that chains, see [`AsyncGifEditor`](/guide/async#asyncgifeditor).
