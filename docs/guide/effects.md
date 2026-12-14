# Effects

An effect is an object that changes the whole image. Create it, then pass it to [`Editor.effect`](/api/editor#effect).

```python
from easy_pil import Editor, Sepia, Vignette

editor = Editor("photo.png")
editor.effect(Sepia()).effect(Vignette())
editor.save("vintage.png")
```

Effects return a new image internally, and `effect()` returns the Editor, so you can chain them.

## Pick an effect

Choose an effect to see it on the sample photo and the code that makes it.

<ClientOnly><EffectPicker /></ClientOnly>

## Settings

Most effects have settings with good defaults. See each one in the [effects API](/api/effects).

```python
from easy_pil import Duotone, Editor, Glow, Pixelate

Editor("photo.png").effect(Duotone(dark_color="#121211", light_color="#e4e1d9")).save("duotone.png")
Editor("photo.png").effect(Pixelate(pixel_size=16)).save("pixelate.png")
Editor("photo.png").effect(Glow()).save("glow.png")
```

## Write your own effect

Subclass [`Effect`](/api/effects#effect) and implement `apply`. It gets a Pillow image and returns a new one.

```python
from PIL import Image, ImageOps

from easy_pil import Editor, Effect


class Mirror(Effect):
    """Mirror the image left to right."""

    def apply(self, image: Image.Image) -> Image.Image:
        return ImageOps.mirror(image)


Editor("photo.png").effect(Mirror()).save("mirror.png")
```

## All effects

Each image is the sample photo with one effect and its default settings.

<EffectGallery />
