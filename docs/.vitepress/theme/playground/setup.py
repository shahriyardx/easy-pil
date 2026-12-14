"""Playground runtime helpers, executed once inside Pyodide."""

import ast
import io
import linecache
import traceback

import _playground
from easy_pil import AsyncEditor, Editor, GifEditor
from PIL import Image
from pyodide.ffi import to_js

_shown = 0


def _send(data: bytes, mime: str) -> None:
    global _shown
    _shown += 1
    _playground.show(mime, to_js(data))


def _editor_show(self: Editor) -> None:
    _send(self.to_bytes("PNG"), "image/png")


def _image_show(self: Image.Image, *_: object, **__: object) -> None:
    buf = io.BytesIO()
    self.save(buf, "PNG")
    _send(buf.getvalue(), "image/png")


def _gif_show(self: GifEditor) -> None:
    _send(self.image_bytes.getvalue(), "image/gif")


Editor.show = _editor_show
Image.Image.show = _image_show
GifEditor.show = _gif_show


def _format_error(exc: BaseException) -> str:
    """Format a traceback that starts at the user's code."""
    frames = traceback.extract_tb(exc.__traceback__)
    first = next(
        (i for i, f in enumerate(frames) if f.filename == "<playground>"), len(frames)
    )
    text = "".join(traceback.format_list(frames[first:]))
    head = "Traceback (most recent call last):\n" if text else ""
    return head + text + "".join(traceback.format_exception_only(exc))


async def _run(code: str) -> str | None:
    """Run user code; return a clean traceback on error, else None.

    Top-level ``await`` is allowed. If nothing was shown, a global ``editor``
    is shown.
    """
    global _shown
    _shown = 0
    linecache.cache["<playground>"] = (
        len(code),
        None,
        code.splitlines(True),
        "<playground>",
    )
    ns: dict[str, object] = {"__name__": "__main__"}
    try:
        flags = ast.PyCF_ALLOW_TOP_LEVEL_AWAIT
        compiled = compile(code, "<playground>", "exec", flags=flags)
        pending = eval(compiled, ns)  # noqa: S307 - returns a coroutine when the code uses await
        if pending is not None:
            await pending
    except BaseException as exc:  # noqa: BLE001 - every user error is reported
        return _format_error(exc)
    if _shown == 0:
        ed = ns.get("editor")
        if isinstance(ed, AsyncEditor):
            ed = ed.editor
        if isinstance(ed, Editor):
            _editor_show(ed)
    return None
