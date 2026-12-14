# Gradients

Gradients can be used as a `Canvas` color, as the `fill` of shapes, and with [`gradient_text`](/api/editor#gradient-text). See [Colors and gradients](/guide/colors-and-gradients).

## LinearGradient

Blend colors along a line: `"horizontal"`, `"vertical"` or `"diagonal"`.

```py
LinearGradient(colors: Sequence[ColorRGB | ColorRGBA | str], direction: str = "horizontal")
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `colors` | `Sequence[ColorRGB \| ColorRGBA \| str]` | — | Two or more colors to interpolate between. |
| `direction` | `str` | `"horizontal"` | Gradient direction: "horizontal", "vertical", or "diagonal". |

### render

```py
render(width: int, height: int) -> PilImage.Image
```



## RadialGradient

Blend colors outwards from `center`, given as fractions of the width and height.

```py
RadialGradient(colors: Sequence[ColorRGB | ColorRGBA | str], center: tuple[float, float] = (0.5, 0.5))
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `colors` | `Sequence[ColorRGB \| ColorRGBA \| str]` | — | Two or more colors, outermost last. |
| `center` | `tuple[float, float]` | `(0.5, 0.5)` | Center as ratio of width/height (0-1). |

### render

```py
render(width: int, height: int) -> PilImage.Image
```


