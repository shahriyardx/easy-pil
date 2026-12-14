# Install

easy-pil is a Python library built on [Pillow](https://python-pillow.org). It needs Python 3.11 or newer.

## Install the package

With pip:

```bash
pip install easy-pil
```

With uv:

```bash
uv add easy-pil
```

This also installs Pillow, numpy, requests and aiohttp.

## Check the install

```bash
python -c "import easy_pil; print(easy_pil.__version__)"
```

The command prints the installed version, for example `0.8.0`.

## Import it

The package name on PyPI is `easy-pil`. In Python, import `easy_pil`:

```python
from easy_pil import Canvas, Editor, Font

editor = Editor(Canvas((200, 100), color="white"))
editor.text((20, 35), "It works", font=Font.poppins(size=24), color="black")
editor.save("check.png")
```

## Next steps

- [Quick start](/guide/quick-start): make your first image.
- [Playground](/playground): try easy-pil in the browser, with nothing to install.
- [Examples](/examples/): complete cards and banners with their source code.
