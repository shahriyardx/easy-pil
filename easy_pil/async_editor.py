"""Awaitable wrappers around Editor and GifEditor."""

from __future__ import annotations

import asyncio
import inspect
import threading
from collections.abc import Callable, Generator
from typing import TYPE_CHECKING, Any, Self

from .editor import Editor
from .gif_editor import GifEditor, frame_method
from .utils import load_image_async

if TYPE_CHECKING:
    from io import BytesIO
    from pathlib import Path

    from PIL.GifImagePlugin import GifImageFile
    from PIL.Image import Image

    from .canvas import Canvas

# (method name, args, kwargs, is the call only stored by the target?)
_Call = tuple[str, tuple[Any, ...], dict[str, Any], bool]


class _AsyncProxy:
    """
    Queue target method calls and run them in a thread on ``await``.

    Each allowed method call is queued and returns ``self`` so calls can be
    chained. ``await obj`` runs the whole queue in one executor job and returns
    the last call's result, or ``self`` when that result is the target itself.

    Awaiting the same instance from two tasks at the same time is not
    supported. A cancelled await cannot stop its thread; the next await waits
    for it to finish.
    """

    _targets: tuple[type, ...] = ()

    def __init__(self, source: Any) -> None:
        self._source = source
        self._target: Any = None
        self._queue: list[_Call] = []
        self._lock = threading.Lock()

    @property
    def editor(self) -> Any:
        """Return the underlying target, building it if needed."""
        if self._target is None:
            self._target = self._targets[0](self._source)
        return self._target

    def __getattr__(self, name: str) -> Callable[..., Self]:
        """Return a function that queues ``name`` on the target."""
        if not name.startswith("_"):
            for i, cls in enumerate(self._targets):
                attr = inspect.getattr_static(cls, name, None)
                if attr is None:
                    continue
                if i > 0:
                    # GifEditor runs Editor calls on each frame: only those that
                    # return the Editor can be stored.
                    attr = frame_method(name)
                if inspect.isfunction(attr):
                    signature = inspect.signature(attr)

                    def queue(*args: Any, **kwargs: Any) -> Self:
                        # Check the arguments now, not when the queue runs.
                        signature.bind(None, *args, **kwargs)
                        self._queue.append((name, args, kwargs, i > 0))
                        return self

                    return queue
                break
        msg = f"'{type(self).__name__}' object has no attribute '{name}'"
        raise AttributeError(msg)

    def _run(self, queue: list[_Call]) -> Any:
        with self._lock:
            target = self.editor
            result: Any = target
            prev = ""
            for name, args, kwargs, stored in queue:
                if result is not target:
                    msg = (
                        f"{prev}() returns a value, so it must be the last "
                        "call in the chain"
                    )
                    raise TypeError(msg)
                result = getattr(target, name)(*args, **kwargs)
                if stored:
                    # GifEditor stores Editor calls for each frame and returns None.
                    result = target
                prev = name
            return self if result is target else result

    async def _flush(self) -> Any:
        queue, self._queue = self._queue, []
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(None, self._run, queue)

    def __await__(self) -> Generator[Any, None, Any]:
        """Run the queued calls in a thread."""
        return self._flush().__await__()


class AsyncEditor(_AsyncProxy):
    """
    Awaitable Editor: ``await editor.resize((100, 100)).blur()``.

    The wrapped :class:`Editor` is available as :attr:`editor`.
    """

    _targets = (Editor,)

    def __init__(
        self,
        source: Image | str | bytes | BytesIO | Editor | Canvas | Path,
    ) -> None:
        """Wrap an Editor source. The image is loaded on the first await."""
        super().__init__(source)

    @classmethod
    async def from_url(cls, url: str) -> Self:
        """Load an image from ``url`` and wrap it."""
        return cls(await load_image_async(url))


class AsyncGifEditor(_AsyncProxy):
    """
    Awaitable GifEditor: ``await gif.text((0, 0), "hi").save("out.gif")``.

    Editor methods are queued on the GifEditor, which applies them to every
    frame when saving. The wrapped :class:`GifEditor` is available as
    :attr:`editor`.
    """

    _targets = (GifEditor, Editor)

    def __init__(self, source: str | BytesIO | Path | GifImageFile) -> None:
        """Wrap a GifEditor source. The GIF is opened on the first await."""
        super().__init__(source)

    @classmethod
    async def from_url(cls, url: str) -> Self:
        """Load a GIF from ``url`` and wrap it."""
        image = await load_image_async(url, raw=True)
        # GifEditor raises TypeError on first await if this is not a GIF.
        return cls(image)  # pyright: ignore[reportArgumentType]
