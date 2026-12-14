# Quick start

This page shows the basic flow: make an image, edit it, and save it.

## Your first image

A [`Canvas`](/api/canvas) is a blank image. An [`Editor`](/api/editor) edits an image.

```python
from easy_pil import Canvas, Editor, Font

canvas = Canvas((600, 300), color="#121211")
editor = Editor(canvas)

editor.text((40, 110), "Hello, easy-pil", font=Font.poppins("bold", size=52), color="white")
editor.save("hello.png")
```

`hello.png` is a 600 × 300 image with white text.

::: tip Try it
Run code like this in the [playground](/playground). It runs in your browser.
:::

## Open an existing image

Pass a file path to `Editor`:

```python
from easy_pil import Editor

editor = Editor("photo.png")
print(editor.image.size)
```

`editor.image` is the Pillow image. You can use any Pillow method on it.

## Chain calls

Most Editor methods return the Editor, so you can chain them:

```python
from easy_pil import Editor

Editor("avatar.png").resize((128, 128)).circle_image().save("round.png")
```

## Save or get bytes

Use [`save`](/api/editor#save) to write a file. The format comes from the file extension.

Use [`to_bytes`](/api/editor#to-bytes) to get encoded bytes, for example to send the image over the network:

```python
from easy_pil import Editor

editor = Editor("photo.png")
editor.save("photo.jpg")
png_bytes = editor.to_bytes()
jpeg_bytes = editor.to_bytes("JPEG")
print(len(png_bytes), len(jpeg_bytes))
```

## Next steps

- [Editor basics](/guide/editor-basics): resize, crop, paste and adjust images.
- [Text and fonts](/guide/text-and-fonts): draw and lay out text.
- [Shapes](/guide/shapes): rectangles, bars, stars and more.
