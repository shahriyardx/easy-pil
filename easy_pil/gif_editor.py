"""GIF image editing support."""

from __future__ import annotations

import inspect

from collections.abc import Callable, Iterator
from io import BytesIO
from pathlib import Path
from typing import Any

from PIL import Image as PilImage
from PIL import ImageSequence
from PIL.GifImagePlugin import GifImageFile
from PIL.Image import Image

from .editor import Editor


def frame_method(name: str) -> Callable[..., Any] | None:
    """Return Editor method ``name`` if it edits the image and returns the Editor."""
    attr = inspect.getattr_static(Editor, name, None)
    # copy() returns a new Editor, not the one it edits.
    if name.startswith("_") or name == "copy" or not inspect.isfunction(attr):
        return None
    returns = inspect.signature(attr).return_annotation
    return attr if returns in ("Editor", Editor) else None


class GifEditor:
    """
    Editor for GIF images, applying operations lazily across all frames.

    Operations are not applied eagerly. Instead every call to an ``Editor``
    method is queued and only replayed against one decoded frame at a time when
    the GIF is rendered (``save`` / ``image_bytes``). This keeps memory usage
    bounded to a single decoded frame rather than retaining every frame as a
    full RGBA image for the object's lifetime.
    """

    def __init__(self, image: str | BytesIO | Path | GifImageFile) -> None:
        """Initialize GifEditor with a GIF image source."""
        if isinstance(image, (str, BytesIO, Path)):
            self.image = PilImage.open(image)
        elif isinstance(image, GifImageFile):
            self.image = image
        else:
            msg = (
                "image must be a str, BytesIO, Path or GifImageFile, "
                f"got {type(image).__name__}"
            )
            raise TypeError(msg)

        # Capture animation metadata before iterating/seeking frames, since
        # seeking can mutate what ``self.image.info`` holds.
        self._info: dict[Any, Any] = dict(self.image.info)
        self._n_frames: int = getattr(self.image, "n_frames", 1)
        self.size: tuple[int, int] = self.image.size
        # Queue of (method_name, args, kwargs) replayed per frame at render time.
        self._ops: list[tuple[str, tuple, dict]] = []

    def __enter__(self) -> GifEditor:
        """Context manager entry."""
        return self

    def __exit__(self, *args: object) -> None:
        """Context manager exit — close source and clear queue."""
        self.close()

    def close(self) -> None:
        """Close the source image and drop the queued operations."""
        self.image.close()
        self._ops.clear()

    def __getattr__(self, name: str) -> Callable[..., None]:
        """
        Queue an Editor method call to be applied to every frame at render time.

        Only public ``Editor`` methods are intercepted; anything else (dunders,
        private names, unknown attributes) raises ``AttributeError`` so that
        real attribute access is not swallowed.
        """
        method = frame_method(name)
        if method is None:
            msg = f"'{type(self).__name__}' object has no attribute '{name}'"
            if hasattr(Editor, name) and not name.startswith("_"):
                msg += " (only Editor methods that return the Editor run on each frame)"
            raise AttributeError(msg)
        signature = inspect.signature(method)

        def wrapper(*args: object, **kwargs: object) -> None:
            # Check the arguments now, so a bad call fails here and not at save().
            signature.bind(None, *args, **kwargs)
            self._ops.append((name, args, kwargs))

        return wrapper

    def _render_frames(self) -> Iterator[tuple[Image, int]]:
        """
        Yield each processed frame with its original duration in milliseconds.

        Each source frame is decoded into a single ``Editor``, the queued
        operations are replayed against it, and its image is yielded. Only one
        decoded frame is alive at a time during iteration.
        """
        for frame in ImageSequence.Iterator(self.image):
            duration = frame.info.get("duration", 0)
            ed = Editor(frame)
            for name, args, kwargs in self._ops:
                getattr(ed, name)(*args, **kwargs)
            yield ed.image, duration

    @property
    def image_bytes(self) -> BytesIO:
        """
        Return image bytes.

        Returns
        -------
        BytesIO
            Bytes from the image of Editor

        """
        _bytes = BytesIO()
        self.save(_bytes)
        _bytes.seek(0)
        return _bytes

    def save(self, fp: str | Path | BytesIO, **kwargs: Any) -> None:
        """
        Save the image.

        Parameters
        ----------
        fp : str | Path | BytesIO
            File path or buffer
        **kwargs
            Additional arguments passed to PIL save. By default, each frame
            keeps its source duration.

        """
        # Rendering is lazy, but Pillow's ``save_all``/``append_images`` needs
        # every output frame at once, so save-time still materializes the list
        # of processed frames. True streaming GIF writing isn't available.
        frames, durations = zip(*self._render_frames(), strict=True)
        save_kwargs: dict[str, Any] = {"disposal": 2, "duration": durations}
        if "loop" in self._info:
            save_kwargs["loop"] = self._info["loop"]
        save_kwargs.update(kwargs)
        frames[0].save(
            fp,
            "GIF",
            save_all=True,
            append_images=frames[1:],
            **save_kwargs,
        )
