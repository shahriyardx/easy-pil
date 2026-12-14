# Text and fonts

easy-pil draws text with Pillow's FreeType support. It bundles three font families, so you do not need font files for most cards.

## Bundled fonts

| Family | Call | Variants |
| --- | --- | --- |
| Poppins | `Font.poppins(variant, size)` | `"regular"`, `"bold"`, `"italic"`, `"light"` |
| Montserrat | `Font.montserrat(variant, size)` | `"regular"`, `"bold"`, `"italic"`, `"light"` |
| Caveat | `Font.caveat(size=size)` | one style (handwriting); every variant uses it |

Each call returns a Pillow `FreeTypeFont`.

```python
from easy_pil import Canvas, Editor, Font

editor = Editor(Canvas((520, 200), color="white"))
editor.text((20, 20), "Poppins bold", font=Font.poppins("bold", size=36), color="black")
editor.text((20, 80), "Montserrat light", font=Font.montserrat("light", size=36), color="black")
editor.text((20, 140), "Caveat", font=Font.caveat(size=40), color="black")
editor.save("fonts.png")
```

## Your own font

Pass the path of a `.ttf` or `.otf` file to [`Font`](/api/font):

```py
from easy_pil import Font

font = Font("fonts/Inter-Bold.ttf", size=32)
```

## Draw text

[`text`](/api/editor#text) draws one line. `anchor` uses [Pillow anchors](https://pillow.readthedocs.io/en/stable/handbook/text-anchors.html): `"mm"` centers the text on the position.

```python
from easy_pil import Canvas, Editor, Font

editor = Editor(Canvas((500, 200), color="#121211"))
font = Font.poppins("bold", size=48)

editor.text((250, 100), "Centered", font=font, color="white", anchor="mm")
editor.text((20, 20), "Outline", font=font, color="white", stroke_width=3, stroke_fill="black")
editor.save("text.png")
print(editor.last_text_size)
```

After each text call, `editor.last_text_bbox` holds the drawn box and `editor.last_text_size` holds its width and height.

## Center text

[`centered_text`](/api/editor#centered-text) centers text horizontally on the whole image:

```python
from easy_pil import Canvas, Editor, Font

editor = Editor(Canvas((600, 200), color="white"))
editor.centered_text("Welcome!", font=Font.poppins("bold", size=56), color="black", y_offset=60)
editor.save("centered.png")
```

## Mix fonts and colors

[`rich_text`](/api/editor#rich-text) draws several [`Text`](/api/text) parts on one line.

```python
from easy_pil import Canvas, Editor, Font, Text

editor = Editor(Canvas((600, 120), color="white"))
editor.rich_text(
    (20, 40),
    [
        Text("Level", Font.poppins(size=32), color="gray"),
        Text("42", Font.poppins("bold", size=32), color="black"),
    ],
)
editor.save("rich.png")
```

`multi_text` is an older name for `rich_text`.

## Wrap text in a box

[`text_box`](/api/editor#text-box) breaks long text into lines that fit `max_width`:

```python
from easy_pil import Canvas, Editor, Font

quote = "Simple things should be simple, complex things should be possible."

editor = Editor(Canvas((420, 260), color="white"))
editor.text_box((20, 20), quote, Font.poppins(size=26), color="black", max_width=380, line_spacing=8)
editor.save("box.png")
```

## Markdown text

[`markdown`](/api/editor#markdown) draws text with markdown marks and wraps it to `max_width`:

```python
from easy_pil import Canvas, Editor

notes = """# Patch notes
The bot has **faster** replies and *new* `/rank` cards.
- Long lines wrap at ~~the edge~~ **max_width**
> Simple things should be simple."""

editor = Editor(Canvas((560, 300), color="white"))
editor.markdown((20, 20), notes, font="poppins", size=22, max_width=520)
editor.save("markdown.png")
```

It supports `**bold**`, `*italic*`, `~~strike~~`, `` `code` ``, `#` headings, `-` bullets and `>` quotes. For your own fonts, pass a dict: `font={"regular": regular, "bold": bold, "italic": italic}`.

## Fit text to a width

[`fit_text`](/api/editor#fit-text) returns the largest font that fits the text in `max_width`. Pass a `Font`, a `FreeTypeFont` or a font path.

```python
from easy_pil import Canvas, Editor, Font

name = "Maximilian Alexander"
editor = Editor(Canvas((400, 120), color="white"))
font = editor.fit_text(name, max_width=360, font=Font.poppins("bold"), max_size=64)
editor.text((20, 30), name, font=font, color="black")
editor.save("fit.png")
```

## Shadows and gradient text

```python
from easy_pil import Canvas, Editor, Font, LinearGradient

editor = Editor(Canvas((600, 260), color="#121211"))
font = Font.montserrat("bold", size=64)

editor.text_shadow((30, 30), "Shadow", font=font, color="white", shadow_color="black", shadow_offset=(4, 4))
editor.gradient_text((30, 140), "Gradient", font, LinearGradient(["#ffffff", "#6f6c66"]))
editor.save("styled-text.png")
```
