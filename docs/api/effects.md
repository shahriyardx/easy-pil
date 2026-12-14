# Effects

Effects change the whole image. Pass an instance to [`Editor.effect`](/api/editor#effect). Every effect has an image on the [Effects guide](/guide/effects#all-effects).

## Effect

Base class for all effects. Subclass it and implement `apply` to make your own.

### apply

```py
apply(image: PilImage.Image) -> PilImage.Image
```

Apply effect to image, return modified copy.

## Built-in effects

### Bloom

Make bright areas glow outward.

```py
Bloom(threshold: int = 200, radius: int = 15, intensity: float = 0.4)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `threshold` | `int` | `200` | Brightness threshold 0-255. |
| `radius` | `int` | `15` | Glow spread radius. |
| `intensity` | `float` | `0.4` | Glow strength 0-1. |

[See the Bloom image](/guide/effects#bloom).

### Blur

Apply box or gaussian blur.

```py
Blur(amount: float = 1, *, mode: str = "gaussian")
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `amount` | `float` | `1` | Blur radius. |
| `mode` | `str` | `"gaussian"` | Blur type. |

[See the Blur image](/guide/effects#blur).

### Cartoon

Cartoon effect with quantized colors and bold edges.

```py
Cartoon(colors: int = 5, edge_thickness: int = 1)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `colors` | `int` | `5` | Bits per channel 1-8. |
| `edge_thickness` | `int` | `1` | Edge line width. |

[See the Cartoon image](/guide/effects#cartoon).

### ChromaticAberration

RGB channel offset for glitch/aberration effect.

```py
ChromaticAberration(offset: int = 4)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `offset` | `int` | `4` | Pixel offset between channels. |

[See the ChromaticAberration image](/guide/effects#chromaticaberration).

### ColorOverlay

Overlay solid color with transparency over image.

```py
ColorOverlay(color: Color, alpha: float = 0.5)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `color` | `Color` | — | Overlay color. |
| `alpha` | `float` | `0.5` | Opacity 0-1. |

[See the ColorOverlay image](/guide/effects#coloroverlay).

### Contour

Find image contours. Built-in Pillow filter.

```py
Contour(*args, **kwargs)
```

[See the Contour image](/guide/effects#contour).

### Dither

Ordered Bayer dithering for retro 1-bit look.

```py
Dither(threshold: int = 128)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `threshold` | `int` | `128` | Brightness threshold 0-255. |

[See the Dither image](/guide/effects#dither).

### DropShadow

Add drop shadow behind image content.

```py
DropShadow(offset: tuple[int, int] = (5, 5), blur_radius: int = 10, color: Color = (0, 0, 0), alpha: float = 0.5)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `offset` | `tuple[int, int]` | `(5, 5)` | Shadow offset (x, y). |
| `blur_radius` | `int` | `10` | Blur radius for shadow softness. |
| `color` | `Color` | `(0, 0, 0)` | Shadow color. |
| `alpha` | `float` | `0.5` | Shadow opacity 0-1. |

[See the DropShadow image](/guide/effects#dropshadow).

### Duotone

Map shadows to one color and highlights to another.

```py
Duotone(dark_color: Color = (10, 10, 50), light_color: Color = (255, 240, 200))
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `dark_color` | `Color` | `(10, 10, 50)` | Color for shadows. |
| `light_color` | `Color` | `(255, 240, 200)` | Color for highlights. |

[See the Duotone image](/guide/effects#duotone).

### EdgeEnhance

Enhance image edges.

```py
EdgeEnhance(amount: int = 1)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `amount` | `int` | `1` | Number of enhancement passes. |

[See the EdgeEnhance image](/guide/effects#edgeenhance).

### EdgeGlow

Neon-like edge highlight.

```py
EdgeGlow(color: Color = "cyan", intensity: float = 0.8)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `color` | `Color` | `"cyan"` | Edge glow color. |
| `intensity` | `float` | `0.8` | Glow strength 0-1. |

[See the EdgeGlow image](/guide/effects#edgeglow).

### Emboss

Emboss effect. Built-in Pillow filter.

```py
Emboss(*args, **kwargs)
```

[See the Emboss image](/guide/effects#emboss).

### Glitch

VHS-style glitch effect with strip offsets and channel bleed.

```py
Glitch(amount: float = 0.5, seed: int | None = None)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `amount` | `float` | `0.5` | Glitch intensity 0-1. |
| `seed` | `int \| None` | `None` | Seed for reproducible output. If None (default), output is random. |

[See the Glitch image](/guide/effects#glitch).

### Glow

Add outer glow behind image content.

```py
Glow(radius: int = 10, color: Color = "white", alpha: float = 0.5)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `radius` | `int` | `10` | Glow spread radius. |
| `color` | `Color` | `"white"` | Glow color. |
| `alpha` | `float` | `0.5` | Glow opacity 0-1. |

[See the Glow image](/guide/effects#glow).

### Gradient

Fill image with linear gradient.

```py
Gradient(colors: list[Color], direction: str = "horizontal")
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `colors` | `list[Color]` | — | List of colors for gradient stops. Must be at least 2. |
| `direction` | `str` | `"horizontal"` | Gradient direction: "horizontal", "vertical", or "diagonal". |

[See the Gradient image](/guide/effects#gradient).

### Grayscale

Convert image to grayscale.

```py
Grayscale(*args, **kwargs)
```

[See the Grayscale image](/guide/effects#grayscale).

### Halftone

Comic-book dot pattern effect.

```py
Halftone(dot_size: int = 8, angle: float = 45.0)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `dot_size` | `int` | `8` | Size of halftone dots. |
| `angle` | `float` | `45.0` | Screen angle in degrees. |

[See the Halftone image](/guide/effects#halftone).

### Invert

Invert image colors.

```py
Invert(*args, **kwargs)
```

[See the Invert image](/guide/effects#invert).

### Kaleidoscope

Mirror-tile symmetry effect.

```py
Kaleidoscope(segments: int = 8)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `segments` | `int` | `8` | Number of reflective segments. |

[See the Kaleidoscope image](/guide/effects#kaleidoscope).

### Neon

Cyberpunk neon edge glow on dark background.

```py
Neon(color: Color = "cyan", glow_radius: int = 5)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `color` | `Color` | `"cyan"` | Glow color. |
| `glow_radius` | `int` | `5` | Glow spread. |

[See the Neon image](/guide/effects#neon).

### Noise

Add film grain / noise overlay.

```py
Noise(intensity: float = 0.15, monochrome: bool = True)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `intensity` | `float` | `0.15` | Noise strength 0-1. |
| `monochrome` | `bool` | `True` | Single-channel noise vs color noise. |

[See the Noise image](/guide/effects#noise).

### OilPaint

Simulate oil painting effect.

```py
OilPaint(radius: int = 3)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `radius` | `int` | `3` | Brush size. |

[See the OilPaint image](/guide/effects#oilpaint).

### Pixelate

Pixelate entire image.

```py
Pixelate(pixel_size: int = 8)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `pixel_size` | `int` | `8` | Size of pixel blocks. |

[See the Pixelate image](/guide/effects#pixelate).

### PixelateRegion

Pixelate a specific region of the image.

```py
PixelateRegion(box: tuple[int, int, int, int], pixel_size: int = 8)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `box` | `tuple[int, int, int, int]` | — | Region to pixelate (left, top, right, bottom). |
| `pixel_size` | `int` | `8` | Size of each pixel block. |

[See the PixelateRegion image](/guide/effects#pixelateregion).

### PixelSort

Glitch-art pixel sorting effect.

```py
PixelSort(direction: str = "horizontal")
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `direction` | `str` | `"horizontal"` | Sort direction: "horizontal" or "vertical". |

[See the PixelSort image](/guide/effects#pixelsort).

### Posterize

Reduce color levels (posterization effect).

```py
Posterize(bits: int = 4)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `bits` | `int` | `4` | Bits per channel (1-8), lower = more posterized. |

[See the Posterize image](/guide/effects#posterize).

### Ripple

Water-like wave distortion.

```py
Ripple(amplitude: int = 5, period: int = 50)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `amplitude` | `int` | `5` | Wave height in pixels. |
| `period` | `int` | `50` | Wave length in pixels. |

[See the Ripple image](/guide/effects#ripple).

### Scanlines

CRT scanline overlay.

```py
Scanlines(size: int = 3, opacity: float = 0.3)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `size` | `int` | `3` | Scanline thickness. |
| `opacity` | `float` | `0.3` | Darkness 0-1. |

[See the Scanlines image](/guide/effects#scanlines).

### Sepia

Apply sepia tone effect.

```py
Sepia(*args, **kwargs)
```

[See the Sepia image](/guide/effects#sepia).

### Sharpen

Sharpen image.

```py
Sharpen(amount: int = 1)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `amount` | `int` | `1` | Number of sharpen passes. |

[See the Sharpen image](/guide/effects#sharpen).

### Sketch

Pencil drawing effect using dodge blend.

```py
Sketch(blur: int = 5)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `blur` | `int` | `5` | Stroke softness. |

[See the Sketch image](/guide/effects#sketch).

### Smooth

Smooth image.

```py
Smooth(amount: int = 1)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `amount` | `int` | `1` | Number of smoothing passes. |

[See the Smooth image](/guide/effects#smooth).

### Solarize

Invert pixels above brightness threshold.

```py
Solarize(threshold: int = 128)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `threshold` | `int` | `128` | Brightness cutoff 0-255. |

[See the Solarize image](/guide/effects#solarize).

### Thermal

Map brightness to thermal/infrared color ramp.

```py
Thermal(*args, **kwargs)
```

[See the Thermal image](/guide/effects#thermal).

### Threshold

Convert image to pure black and white at cutoff.

```py
Threshold(cutoff: int = 128)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `cutoff` | `int` | `128` | Brightness cutoff 0-255. |

[See the Threshold image](/guide/effects#threshold).

### TiltShift

Gradient blur simulating shallow depth of field.

```py
TiltShift(blur_strength: int = 10, focus_center: float = 0.5, focus_width: float = 0.3)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `blur_strength` | `int` | `10` | Blur amount at edges. |
| `focus_center` | `float` | `0.5` | Vertical center of focus 0-1. |
| `focus_width` | `float` | `0.3` | Height of sharp zone 0-1. |

[See the TiltShift image](/guide/effects#tiltshift).

### Vignette

Darken edges of image with radial gradient.

```py
Vignette(radius: float = 100, color: Color = (0, 0, 0), feather: float = 50)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `radius` | `float` | `100` | Radius of protected center area. |
| `color` | `Color` | `(0, 0, 0)` | Vignette color. |
| `feather` | `float` | `50` | Blur radius for edge softness. |

[See the Vignette image](/guide/effects#vignette).

### Vortex

Swirl distortion effect.

```py
Vortex(strength: float = 3.0, radius: float | None = None)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `strength` | `float` | `3.0` | Swirl intensity. |
| `radius` | `float \| None` | `None` | Swirl radius in pixels. Defaults to half the image. |

[See the Vortex image](/guide/effects#vortex).
