# Editor

`Editor` holds one image in RGBA mode and edits it in place. Most methods return the Editor, so calls chain. See [Editor basics](/guide/editor-basics) for a walkthrough.

## Editor

Create an Editor from a file path, bytes, a `BytesIO`, a Pillow image, a [`Canvas`](/api/canvas) or another Editor (which is copied).

```py
Editor(source: Image | str | bytes | BytesIO | Editor | Canvas | Path)
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `source` | `Image \| str \| bytes \| BytesIO \| Editor \| Canvas \| Path` | — | Image or Canvas to edit. |

### Attributes

| Name | Type | Description |
| --- | --- | --- |
| `image` | `PIL.Image.Image` | The current image (RGBA). |
| `last_text_bbox` | `tuple[int, int, int, int]` | Box of the last drawn text: left, top, right, bottom. |

## Input and output

### open

```py
Editor.open(fp: str | Path | BytesIO) -> Editor
```

Open image file as Editor. (classmethod)

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `fp` | `str \| Path \| BytesIO` | — | File path or buffer. |

### from_url

```py
Editor.from_url(url: str, **kwargs: Any) -> Editor
```

Create an Editor from an image URL. (classmethod)

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `url` | `str` | — | Image URL to load. |
| `**kwargs` | `Any` | — | Extra arguments passed to `load_image`. |

Returns `Editor`: Editor wrapping the downloaded image.

### save

```py
save(fp: str | Path | BytesIO, file_format: str | None = None, **params: Any)
```

Save the image.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `fp` | `str \| Path \| BytesIO` | — | File path or buffer. |
| `file_format` | `str \| None` | `None` | File format. |
| `**params` | `Any` | — | Additional parameters for PIL Image.save. |

### to_bytes

```py
to_bytes(fmt: str = "PNG") -> bytes
```

Return image as bytes.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `fmt` | `str` | `"PNG"` | Image format. |

### image_bytes

Property. Return image bytes.

### show

```py
show()
```

Show the image.

### close

```py
close()
```

Close the image.

### copy

```py
copy() -> Editor
```

Return a new Editor wrapping a deep copy of this image.

Returns `Editor`: New Editor with an independent copy of the image.

## Transforms

### resize

```py
resize(size: tuple[int, int], *, crop: bool = False) -> Editor
```

Resize image.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `size` | `tuple[int, int]` | — | New Size of image. |
| `crop` | `bool` | `False` | Crop the image to bypass distortion. |

### crop

```py
crop(box: tuple[int, int, int, int]) -> Editor
```

Crop image to bounding box.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `box` | `tuple[int, int, int, int]` | — | (left, upper, right, lower) pixel coordinates. |

### thumbnail

```py
thumbnail(size: tuple[int, int]) -> Editor
```

Resize image to fit within size, maintaining aspect ratio.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `size` | `tuple[int, int]` | — | Maximum (width, height). |

### rotate

```py
rotate(deg: float = 0, *, expand: bool = False) -> Editor
```

Rotate image.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `deg` | `float` | `0` | Degrees to rotate. |
| `expand` | `bool` | `False` | Expand while rotating. |

### flip

```py
flip(*, horizontal: bool = False) -> Editor
```

Flip image.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `horizontal` | `bool` | `False` | Flip horizontally (mirror). |

### rounded_corners

```py
rounded_corners(radius: int = 10, offset: int = 2) -> Editor
```

Make image rounded corners.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `radius` | `int` | `10` | Radius of roundness. |
| `offset` | `int` | `2` | Offset pixel while making rounded. |

### circle_image

```py
circle_image() -> Editor
```

Make image circle.

### mask

```py
mask(mask_image: Image | Editor, invert: bool = False) -> Editor
```

Apply external mask for transparency.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `mask_image` | `Image \| Editor` | — | Grayscale mask where white=opaque, black=transparent. |
| `invert` | `bool` | `False` | Invert mask (white=transparent, black=opaque). |

## Adjustments

### brightness

```py
brightness(factor: float = 1.0) -> Editor
```

Adjust image brightness.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `factor` | `float` | `1.0` | Brightness factor. 1.0 = original, >1 = brighter, <1 = darker. |

### contrast

```py
contrast(factor: float = 1.0) -> Editor
```

Adjust image contrast.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `factor` | `float` | `1.0` | Contrast factor. 1.0 = original, >1 = more contrast, <1 = less. |

### saturation

```py
saturation(factor: float = 1.0) -> Editor
```

Adjust image color saturation.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `factor` | `float` | `1.0` | Saturation factor. 1.0 = original, >1 = more saturated, <1 = less. |

### invert

```py
invert() -> Editor
```

Invert image colors.

### blur

```py
blur(mode: Literal['box', 'gaussian'] = "gaussian", amount: float = 1) -> Editor
```

Blur image.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `mode` | `Literal['box', 'gaussian']` | `"gaussian"` | Blur mode. |
| `amount` | `float` | `1` | Amount of blur. |

## Compositing

### paste

```py
paste(image: Image | Editor | Canvas, position: tuple[int, int] | str, opacity: float = 1.0) -> Editor
```

Paste image into editor.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `image` | `Image \| Editor \| Canvas` | — | Image to paste. |
| `position` | `tuple[int, int] \| str` | — | Position to paste. Either pixel coords, or an anchor keyword: "center", "top-left", "top-right", "bottom-left", "bottom-right", "top", "bottom", "left", "right". |
| `opacity` | `float` | `1.0` | Opacity of pasted image (0.0-1.0). |

### Row

```py
Row(*items, gap=0, padding=0, align="start", color=0)
```

Arrange items horizontally. Each item can be a `Canvas`, `Editor`, Pillow image, [Text](/api/text) label or another layout. The layout takes a snapshot of its children when constructed. Use its `size` and `image` like any other canvas, pass it to `Editor`, or paste it at an anchor.

`gap` sets the pixels between items. `padding` sets the pixels around the group. Both must be non-negative. `align` places shorter items at the top (`"start"`), middle (`"center"`) or bottom (`"end"`). The background defaults to transparent and accepts a color or gradient.

### Column

```py
Column(*items, gap=0, padding=0, align="start", color=0)
```

Stack items vertically. The arguments match [Row](#row). Alignment places narrower items at the left, center or right.

### Grid

```py
Grid(*items, columns, gap=0, padding=0, align="start", color=0)
```

Fill rows from left to right with up to `columns` items per row. Each column takes the width of its widest item and each row the height of its tallest item. Alignment applies on both axes. All layouts require at least one item.

### blend

```py
blend(image: Image | Editor | Canvas, alpha: float = 0.0, *, on_top: bool = False) -> Editor
```

Blend image into editor image.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `image` | `Image \| Editor \| Canvas` | — | Image to blend. |
| `alpha` | `float` | `0.0` | Alpha amount. |
| `on_top` | `bool` | `False` | Places image on top. |

### compose

```py
compose(editors: list[Editor], direction: Literal['horizontal', 'vertical'] = "vertical", align: Literal['start', 'center', 'end'] = "center", spacing: int = 0) -> Editor
```

Combine multiple editors into one image.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `editors` | `list[Editor]` | — | Editors to combine. |
| `direction` | `Literal['horizontal', 'vertical']` | `"vertical"` | Layout direction. |
| `align` | `Literal['start', 'center', 'end']` | `"center"` | Alignment of items in the opposite axis. |
| `spacing` | `int` | `0` | Spacing between items in pixels. |

### pattern

```py
pattern(tile: Image | Editor | Canvas, *, spacing: tuple[int, int] = (0, 0), offset: tuple[int, int] = (0, 0)) -> Editor
```

Tile an image across the whole editor image.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `tile` | `Image \| Editor \| Canvas` | — | Tile image to repeat. |
| `spacing` | `tuple[int, int]` | `(0, 0)` | Gap (x, y) between tiles. |
| `offset` | `tuple[int, int]` | `(0, 0)` | Starting offset (x, y). |

### add_border

```py
add_border(width: int = 1, color: Color = "black") -> Editor
```

Add a border around the image.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `width` | `int` | `1` | Border width in pixels. |
| `color` | `Color` | `"black"` | Border color. |

## Text

### text

```py
text(position: tuple[float, float], text: str, font: ImageFont.FreeTypeFont | Font | None = None, color: Color = "black", align: Literal['left', 'center', 'right'] = "left", anchor: str | None = None, stroke_width: int | None = None, stroke_fill: Color = "black", *, emoji=False) -> Editor
```

Draw text into image.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Position to draw text. |
| `text` | `str` | — | Text to draw. |
| `font` | `ImageFont.FreeTypeFont \| Font \| None` | `None` | Font used for text. |
| `color` | `Color` | `"black"` | Color of the font. |
| `align` | `Literal['left', 'center', 'right']` | `"left"` | Align text. |
| `anchor` | `str \| None` | `None` | Pillow text anchor (e.g. "mm" for middle-middle). Overrides align if set. |
| `stroke_width` | `int \| None` | `None` | Width of the text outline. No outline when `None`. |
| `stroke_fill` | `Color` | `"black"` | Color of the stroke, if any stroke is applied to the text. |

Set `emoji=True` to draw Unicode and Discord emoji as color images. You can also pass a mapping from complete emoji strings to Pillow images for local rendering. See [Emoji](/guide/text-and-fonts#emoji).

### measure_text

```py
measure_text(text, font=None, *, stroke_width=None, emoji=False) -> tuple[int, int]
```

Return the width and height of one line in pixels. Measurement leaves the image and the previous text bounds intact and skips emoji downloads.

### centered_text

```py
centered_text(text: str, font: ImageFont.FreeTypeFont | Font | None = None, color: Color = "black", *, y_offset: float = 0) -> Editor
```

Draw text centered horizontally on the image.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `text` | `str` | — | Text to draw. |
| `font` | `ImageFont.FreeTypeFont \| Font \| None` | `None` | Font for text. |
| `color` | `Color` | `"black"` | Text color. |
| `y_offset` | `float` | `0` | Vertical offset from center. |

### rich_text

```py
rich_text(position: tuple[float, float], texts: list[Text], *, space_separated: bool = True, align: Literal['left', 'center', 'right'] = "left", anchor: str | None = None) -> Editor
```

Draw rich text with mixed colors and fonts inline.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Position to draw text. |
| `texts` | `list[Text]` | — | List of texts. |
| `space_separated` | `bool` | `True` | Separate texts with space. |
| `align` | `Literal['left', 'center', 'right']` | `"left"` | Align texts. |
| `anchor` | `str \| None` | `None` | Pillow text anchor (e.g. "mm" for middle-middle). Defaults to align-based anchor ("lt"/"mt"/"rt"). |

### multi_text

```py
multi_text(position: tuple[float, float], texts: list[Text], *, space_separated: bool = True, align: Literal['left', 'center', 'right'] = "left", anchor: str | None = None) -> Editor
```

Backward-compatible alias for `rich_text`.

### text_box

```py
text_box(position: tuple[float, float], text: str, font: ImageFont.FreeTypeFont | Font, *, color: Color = "black", align: Literal['left', 'center', 'right'] = "left", max_width: float | None = None, line_spacing: int = 4, stroke_width: int | None = None, stroke_fill: Color = "black", max_lines=None, overflow=None, min_size=1, emoji=False) -> Editor
```

Draw text wrapped to fit inside a bounding box.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Position to draw text (top-left). |
| `text` | `str` | — | Text to draw. |
| `font` | `ImageFont.FreeTypeFont \| Font` | — | Font used for text. |
| `color` | `Color` | `"black"` | Color of the font. |
| `align` | `Literal['left', 'center', 'right']` | `"left"` | Align text. |
| `max_width` | `float \| None` | `None` | Max width before wrapping. Defaults to image width. |
| `line_spacing` | `int` | `4` | Extra spacing between lines. |
| `stroke_width` | `int \| None` | `None` | Stroke width. |
| `stroke_fill` | `Color` | `"black"` | Stroke color. |
| `max_lines` | `int` | `None` | Maximum visible lines. A line limit alone clips excess lines. |
| `overflow` | `str` | `None` | `"clip"`, `"ellipsis"` or `"shrink"`. Choosing a mode defaults to one line. |
| `min_size` | `int` | `1` | Smallest font size for shrinking. If text still overflows, use an ellipsis. |
| `emoji` | `bool` or mapping | `False` | Same emoji sources as [text](#text). |

When a line limit, an overflow mode or emoji rendering is enabled, explicit newlines start new lines. Long words can wrap between grapheme clusters. A single character or ellipsis wider than the entire box is omitted.

### measure_text_box

```py
measure_text_box(text, font, *, align="left", max_width=None, line_spacing=4, stroke_width=None, max_lines=None, overflow=None, min_size=1, emoji=False) -> tuple[int, int]
```

Return the width and height of the rendered content using the same layout as [text_box](#text-box). Like [measure_text](#measure-text), this leaves the image and previous text bounds intact.

### markdown

```py
markdown(position: tuple[float, float], text: str, font: str | dict[str, ImageFont.FreeTypeFont | Font] = "poppins", *, size: int | None = None, color: Color = "black", max_width: float | None = None, line_spacing: int = 4, align: Literal['left', 'center', 'right'] = "left") -> Editor
```

Draw markdown text, wrapped to fit a width.

Inline marks: `**bold**`, `*italic*` or `_italic_`, `~~strike~~` and `` `code` ``. Line starts: `#`, `##` and `###` for headings, `-` for a bullet and `>` for a quote. Each newline starts a new line. An empty line adds a small gap. A mark that does not close is drawn as text. Bold italic text uses the bold font. Code uses the regular font on a shaded box.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Top-left position of the text. |
| `text` | `str` | — | Markdown text. |
| `font` | `str \| dict[str, ImageFont.FreeTypeFont \| Font]` | `"poppins"` | A bundled family (`"poppins"`, `"montserrat"` or `"caveat"`), or a dict of fonts with the keys `"regular"`, `"bold"` and `"italic"`. Only `"regular"` is required. |
| `size` | `int \| None` | `None` | Base font size. Defaults to 24 for a family name, or to the size of the `"regular"` font of a dict. |
| `color` | `Color` | `"black"` | Text color. |
| `max_width` | `float \| None` | `None` | Width before wrapping. Defaults to the space right of `position`. |
| `line_spacing` | `int` | `4` | Extra space between lines. |
| `align` | `Literal['left', 'center', 'right']` | `"left"` | Align lines. |

### text_shadow

```py
text_shadow(position: tuple[float, float], text: str, font: ImageFont.FreeTypeFont | Font | None = None, *, color: Color = "white", shadow_color: Color = "black", shadow_offset: tuple[int, int] = (2, 2), align: Literal['left', 'center', 'right'] = "left", stroke_width: int | None = None, stroke_fill: Color = "black") -> Editor
```

Draw text with a drop shadow.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Position to draw text. |
| `text` | `str` | — | Text to draw. |
| `font` | `ImageFont.FreeTypeFont \| Font \| None` | `None` | Font used for text. |
| `color` | `Color` | `"white"` | Text color. |
| `shadow_color` | `Color` | `"black"` | Shadow color. |
| `shadow_offset` | `tuple[int, int]` | `(2, 2)` | Shadow offset (x, y). |
| `align` | `Literal['left', 'center', 'right']` | `"left"` | Align text. |
| `stroke_width` | `int \| None` | `None` | Stroke width. |
| `stroke_fill` | `Color` | `"black"` | Stroke color. |

### gradient_text

```py
gradient_text(position: tuple[float, float], text: str, font: ImageFont.FreeTypeFont | Font | None, gradient: Gradient, *, align: Literal['left', 'center', 'right'] = "left", anchor: str | None = None, stroke_width: int | None = None, stroke_fill: Color = "black") -> Editor
```

Draw text with glyphs filled by a gradient.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Position to draw text. |
| `text` | `str` | — | Text to draw. |
| `font` | `ImageFont.FreeTypeFont \| Font \| None` | — | Font used for text. |
| `gradient` | `Gradient` | — | Gradient used to fill the glyphs. |
| `align` | `Literal['left', 'center', 'right']` | `"left"` | Align text. |
| `anchor` | `str \| None` | `None` | Pillow text anchor. Overrides align if set. |
| `stroke_width` | `int \| None` | `None` | Stroke width. |
| `stroke_fill` | `Color` | `"black"` | Stroke color. |

### fit_text

```py
fit_text(text: str, max_width: float, font: ImageFont.FreeTypeFont | Font | str, *, max_size: int = 100, min_size: int = 1) -> ImageFont.FreeTypeFont
```

Find the largest font size that fits text within max_width.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `text` | `str` | — | Text to measure. |
| `max_width` | `float` | — | Maximum allowed width in pixels. |
| `font` | `ImageFont.FreeTypeFont \| Font \| str` | — | Font object or path to font file. |
| `max_size` | `int` | `100` | Maximum font size to try. |
| `min_size` | `int` | `1` | Minimum font size to try. |

Returns `ImageFont.FreeTypeFont`: Font at the fitted size.

### last_text_size

Property. Return (width, height) of the last drawn text.

## Shapes

### rectangle

```py
rectangle(position: tuple[float, float], width: float, height: float, fill: Color | Gradient | None = None, color: Color | Gradient | None = None, outline: Color | None = None, stroke_width: int = 1, radius: int = 0) -> Editor
```

Draw rectangle into image.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Position to draw rectangle. |
| `width` | `float` | — | Width of rectangle. |
| `height` | `float` | — | Height of rectangle. |
| `fill` | `Color \| Gradient \| None` | `None` | Fill color or gradient. |
| `color` | `Color \| Gradient \| None` | `None` | Alias of fill. |
| `outline` | `Color \| None` | `None` | Outline color. |
| `stroke_width` | `int` | `1` | Stroke width. |
| `radius` | `int` | `0` | Radius of rectangle. |

### ellipse

```py
ellipse(position: tuple[float, float], width: float, height: float, fill: Color | Gradient | None = None, color: Color | Gradient | None = None, outline: Color | None = None, stroke_width: int = 1) -> Editor
```

Draw an ellipse.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Position to draw ellipse. |
| `width` | `float` | — | Width of ellipse. |
| `height` | `float` | — | Height of ellipse. |
| `fill` | `Color \| Gradient \| None` | `None` | Fill color or gradient. |
| `color` | `Color \| Gradient \| None` | `None` | Alias of fill. |
| `outline` | `Color \| None` | `None` | Outline color. |
| `stroke_width` | `int` | `1` | Stroke width. |

### line

```py
line(start: tuple[float, float], end: tuple[float, float], width: int = 1, fill: Color = "black") -> Editor
```

Draw a line.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `start` | `tuple[float, float]` | — | Start coordinates (x, y). |
| `end` | `tuple[float, float]` | — | End coordinates (x, y). |
| `width` | `int` | `1` | Line width. |
| `fill` | `Color` | `"black"` | Line color. |

### polygon

```py
polygon(coordinates: list[tuple[int, int]], fill: Color | Gradient | None = None, color: Color | Gradient | None = None, outline: Color | None = None) -> Editor
```

Draw a polygon.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `coordinates` | `list[tuple[int, int]]` | — | Coordinates to draw. |
| `fill` | `Color \| Gradient \| None` | `None` | Fill color or gradient. |
| `color` | `Color \| Gradient \| None` | `None` | Alias of fill. |
| `outline` | `Color \| None` | `None` | Outline color. |

### regular_polygon

```py
regular_polygon(center: tuple[float, float], sides: int, radius: float, rotation: float = 0, fill: Color | Gradient | None = None, color: Color | Gradient | None = None, outline: Color | None = None, stroke_width: int = 1) -> Editor
```

Draw a regular n-sided polygon.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `center` | `tuple[float, float]` | — | Center coordinates (x, y). |
| `sides` | `int` | — | Number of sides. |
| `radius` | `float` | — | Circumscribed radius. |
| `rotation` | `float` | `0` | Rotation in degrees. |
| `fill` | `Color \| Gradient \| None` | `None` | Fill color or gradient. |
| `color` | `Color \| Gradient \| None` | `None` | Alias of fill. |
| `outline` | `Color \| None` | `None` | Outline color. |
| `stroke_width` | `int` | `1` | Stroke width. |

### star

```py
star(center: tuple[float, float], points: int, outer_radius: float, inner_radius: float, rotation: float = 0, fill: Color | Gradient | None = None, color: Color | Gradient | None = None, outline: Color | None = None, stroke_width: int = 1) -> Editor
```

Draw a star polygon.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `center` | `tuple[float, float]` | — | Center coordinates (x, y). |
| `points` | `int` | — | Number of star points. |
| `outer_radius` | `float` | — | Radius of outer vertices. |
| `inner_radius` | `float` | — | Radius of inner vertices. |
| `rotation` | `float` | `0` | Rotation in degrees. |
| `fill` | `Color \| Gradient \| None` | `None` | Fill color or gradient. |
| `color` | `Color \| Gradient \| None` | `None` | Alias of fill. |
| `outline` | `Color \| None` | `None` | Outline color. |
| `stroke_width` | `int` | `1` | Stroke width. |

### triangle

```py
triangle(position: tuple[float, float], width: float, height: float, fill: Color | Gradient | None = None, color: Color | Gradient | None = None, outline: Color | None = None, stroke_width: int = 1) -> Editor
```

Draw an upward triangle within the given bounding box.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Top-left of the bounding box. |
| `width` | `float` | — | Width of the bounding box. |
| `height` | `float` | — | Height of the bounding box. |
| `fill` | `Color \| Gradient \| None` | `None` | Fill color or gradient. |
| `color` | `Color \| Gradient \| None` | `None` | Alias of fill. |
| `outline` | `Color \| None` | `None` | Outline color. |
| `stroke_width` | `int` | `1` | Stroke width. |

### squircle

```py
squircle(position: tuple[float, float], width: float, height: float, radius_ratio: float = 0.4, fill: Color | Gradient | None = None, color: Color | Gradient | None = None, outline: Color | None = None, stroke_width: int = 1) -> Editor
```

Draw a squircle (superellipse / iOS rounded square).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Top-left of the bounding box. |
| `width` | `float` | — | Width of the bounding box. |
| `height` | `float` | — | Height of the bounding box. |
| `radius_ratio` | `float` | `0.4` | Roundness ratio (higher = rounder). |
| `fill` | `Color \| Gradient \| None` | `None` | Fill color or gradient. |
| `color` | `Color \| Gradient \| None` | `None` | Alias of fill. |
| `outline` | `Color \| None` | `None` | Outline color. |
| `stroke_width` | `int` | `1` | Stroke width. |

### arc

```py
arc(position: tuple[float, float], width: float, height: float, start: float, rotation: float, fill: Color | Gradient | None = None, color: Color | Gradient | None = None, stroke_width: int = 1) -> Editor
```

Draw arc.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Position to draw arc. |
| `width` | `float` | — | Width or arc. |
| `height` | `float` | — | Height of arch. |
| `start` | `float` | — | Start position of arch. |
| `rotation` | `float` | — | Rotation in degree. |
| `fill` | `Color \| Gradient \| None` | `None` | Fill color or gradient. |
| `color` | `Color \| Gradient \| None` | `None` | Alias of fill. |
| `stroke_width` | `int` | `1` | Stroke width. |

### donut

```py
donut(position: tuple[float, float], inner_radius: float, outer_radius: float, fill: Color | Gradient = "black", outline: Color | None = None, stroke_width: int = 0) -> Editor
```

Draw a donut (ring) shape.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Center coordinates (x, y). |
| `inner_radius` | `float` | — | Inner radius of ring. |
| `outer_radius` | `float` | — | Outer radius of ring. |
| `fill` | `Color \| Gradient` | `"black"` | Fill color or gradient. |
| `outline` | `Color \| None` | `None` | Outline color. |
| `stroke_width` | `int` | `0` | Outline stroke width. |

### bar

```py
bar(position: tuple[int, int], max_width: float, height: float, percentage: int = 1, fill: Color | Gradient | None = None, color: Color | Gradient | None = None, outline: Color | Gradient | None = None, stroke_width: int = 1, radius: int = 0, *, segments: int = 0, show_percentage: bool = False, text_font: ImageFont.FreeTypeFont | Font | None = None, text_color: Color = "white") -> Editor
```

Draw a progress bar.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[int, int]` | — | Position to draw bar. |
| `max_width` | `float` | — | Max width of the bar. |
| `height` | `float` | — | Height of the bar. |
| `percentage` | `int` | `1` | Percentage to fill of the bar. |
| `fill` | `Color \| Gradient \| None` | `None` | Fill color or gradient. |
| `color` | `Color \| Gradient \| None` | `None` | Alias of fill. |
| `outline` | `Color \| Gradient \| None` | `None` | Outline color or gradient. |
| `stroke_width` | `int` | `1` | Stroke width. |
| `radius` | `int` | `0` | Radius of the bar. |
| `segments` | `int` | `0` | When > 0, split the filled portion into this many equal chunks with a small gap between them. |
| `show_percentage` | `bool` | `False` | Draw the integer percentage centered on the bar. |
| `text_font` | `ImageFont.FreeTypeFont \| Font \| None` | `None` | Font for the percentage text. Defaults to Poppins. |
| `text_color` | `Color` | `"white"` | Color of the percentage text. |

### rounded_bar

```py
rounded_bar(position: tuple[float, float], width: float, height: float, percentage: float, fill: Color | Gradient | None = None, color: Color | Gradient | None = None, outline: Color | Gradient | None = None, stroke_width: int = 1, radius: int | None = None, *, segments: int = 0, show_percentage: bool = False, text_font: ImageFont.FreeTypeFont | Font | None = None, text_color: Color = "white") -> Editor
```

Draw a rounded bar.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Position to draw rounded bar. |
| `width` | `float` | — | Width of the bar. |
| `height` | `float` | — | Height of the bar. |
| `percentage` | `float` | — | Percentage to fill. |
| `fill` | `Color \| Gradient \| None` | `None` | Fill color or gradient. |
| `color` | `Color \| Gradient \| None` | `None` | Alias of color. |
| `outline` | `Color \| Gradient \| None` | `None` | Outline color or gradient. |
| `stroke_width` | `int` | `1` | Stroke width. |
| `radius` | `int \| None` | `None` | Corner radius. Defaults to height//2 (fully rounded). |
| `segments` | `int` | `0` | When > 0, split the filled portion into this many chunks. |
| `show_percentage` | `bool` | `False` | Draw the integer percentage centered on the bar. |
| `text_font` | `ImageFont.FreeTypeFont \| Font \| None` | `None` | Font for the percentage text. Defaults to Poppins. |
| `text_color` | `Color` | `"white"` | Color of the percentage text. |

### speech_bubble

```py
speech_bubble(position: tuple[float, float], width: float, height: float, tail: str = "bottom-left", radius: int = 12, fill: Color | Gradient | None = None, color: Color | Gradient | None = None, outline: Color | None = None, stroke_width: int = 1) -> Editor
```

Draw a rounded speech bubble with a triangular tail.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `position` | `tuple[float, float]` | — | Top-left of the bubble body. |
| `width` | `float` | — | Width of the bubble body. |
| `height` | `float` | — | Height of the bubble body. |
| `tail` | `str` | `"bottom-left"` | Side of the tail: "bottom-left", "bottom-right", "bottom", "top-left", "top-right", "top", "left", "right". |
| `radius` | `int` | `12` | Corner radius. |
| `fill` | `Color \| Gradient \| None` | `None` | Fill color or gradient. |
| `color` | `Color \| Gradient \| None` | `None` | Alias of fill. |
| `outline` | `Color \| None` | `None` | Outline color. |
| `stroke_width` | `int` | `1` | Stroke width. |

## Effects

### effect

```py
effect(effect: Effect) -> Editor
```

Apply effect to image. Accepts any Effect subclass instance.
