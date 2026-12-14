"""Tests for async_editor."""

import asyncio
import tempfile
import threading
import unittest
from io import BytesIO
from pathlib import Path

from PIL import Image

from easy_pil import AsyncEditor, AsyncGifEditor, Canvas, Editor, GifEditor


class TestAsyncEditor(unittest.IsolatedAsyncioTestCase):
    """Tests for the AsyncEditor class."""

    def setUp(self) -> None:
        self.aio = AsyncEditor(Canvas((50, 50), color="black"))

    def test_target_not_built_in_init(self) -> None:
        """Editor is built lazily, not in __init__."""
        self.assertIsNone(self.aio._target)

    async def test_single_await_applies_op(self) -> None:
        result = await self.aio.resize((20, 10))
        self.assertIs(result, self.aio)
        self.assertEqual(self.aio.editor.image.size, (20, 10))

    async def test_chain_applies_all_ops_in_order(self) -> None:
        await self.aio.resize((40, 40)).crop((0, 0, 10, 20))
        self.assertEqual(self.aio.editor.image.size, (10, 20))

    async def test_to_bytes_returns_png_bytes(self) -> None:
        data = await self.aio.to_bytes()
        self.assertIsInstance(data, bytes)
        self.assertEqual(Image.open(BytesIO(data)).format, "PNG")

    async def test_save_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "out.png"
            result = await self.aio.save(path)
            self.assertIsNone(result)
            self.assertTrue(path.exists())

    async def test_empty_await_returns_self(self) -> None:
        self.assertIs(await self.aio, self.aio)
        self.assertIs(await self.aio, self.aio)
        self.assertEqual(self.aio._queue, [])

    async def test_queue_empty_after_await(self) -> None:
        await self.aio.invert().rotate(10)
        self.assertEqual(self.aio._queue, [])

    async def test_unawaited_calls_run_on_next_await(self) -> None:
        self.aio.resize((30, 30))  # no await
        await self.aio.crop((0, 0, 5, 5))
        self.assertEqual(self.aio.editor.image.size, (5, 5))

    def test_unknown_name_raises(self) -> None:
        with self.assertRaises(AttributeError):
            _ = self.aio.nonexistent_method  # type: ignore[attr-defined]

    def test_private_name_raises(self) -> None:
        with self.assertRaises(AttributeError):
            _ = self.aio._replace  # type: ignore[attr-defined]

    def test_property_name_raises(self) -> None:
        with self.assertRaises(AttributeError):
            _ = self.aio.image_bytes  # type: ignore[attr-defined]

    def test_classmethod_name_raises(self) -> None:
        with self.assertRaises(AttributeError):
            _ = self.aio.open  # type: ignore[attr-defined]

    async def test_error_clears_queue_and_keeps_earlier_ops(self) -> None:
        with self.assertRaises(ValueError):
            await self.aio.resize((20, 20)).resize((-1, -1)).invert()
        self.assertEqual(self.aio._queue, [])
        self.assertEqual(self.aio.editor.image.size, (20, 20))
        await self.aio.resize((5, 5))
        self.assertEqual(self.aio.editor.image.size, (5, 5))

    async def test_bad_source_raises_on_first_await(self) -> None:
        aio = AsyncEditor("does/not/exist.png")  # must not raise here
        with self.assertRaises(FileNotFoundError):
            await aio.invert()

    async def test_editor_property_returns_editor(self) -> None:
        self.assertIsInstance(self.aio.editor, Editor)
        self.assertIs(self.aio.editor, self.aio.editor)

    async def test_gather_many_instances(self) -> None:
        sizes = [(10, 10), (20, 15), (30, 5)]
        objs = [AsyncEditor(Canvas((50, 50))) for _ in sizes]
        await asyncio.gather(*(o.resize(s) for o, s in zip(objs, sizes)))
        self.assertEqual([o.editor.image.size for o in objs], sizes)

    async def test_value_mid_chain_raises_and_leaves_original(self) -> None:
        with self.assertRaises(TypeError):
            await self.aio.copy().resize((10, 10))
        self.assertEqual(self.aio._queue, [])
        self.assertEqual(self.aio.editor.image.size, (50, 50))

    async def test_cancelled_await_does_not_overlap_next_await(self) -> None:
        release = threading.Event()
        ran: list[str] = []

        class SlowEditor(Editor):
            def wait(self, event: threading.Event) -> "SlowEditor":
                event.wait(5)
                return self

            def mark(self, log: list[str]) -> "SlowEditor":
                log.append("mark")
                return self

        class SlowAsync(AsyncEditor):
            _targets = (SlowEditor,)

        aio = SlowAsync(Canvas((5, 5)))
        with self.assertRaises(TimeoutError):
            await asyncio.wait_for(aio.wait(release), 0.05)
        second = asyncio.ensure_future(aio.mark(ran))
        await asyncio.sleep(0.2)
        self.assertEqual(ran, [], "second job ran while first was still running")
        release.set()
        await second
        self.assertEqual(ran, ["mark"])


def _make_gif_bytes() -> bytes:
    """Create a simple 2-frame GIF in memory."""
    frames = [
        Image.new("RGBA", (10, 10), (255, 0, 0, 255)),
        Image.new("RGBA", (10, 10), (0, 0, 255, 255)),
    ]
    buf = BytesIO()
    frames[0].save(buf, "GIF", save_all=True, append_images=frames[1:])
    buf.seek(0)
    return buf.getvalue()


class TestAsyncGifEditor(unittest.IsolatedAsyncioTestCase):
    """Tests for the AsyncGifEditor class."""

    def setUp(self) -> None:
        self.gif = AsyncGifEditor(BytesIO(_make_gif_bytes()))

    def test_target_not_built_in_init(self) -> None:
        self.assertIsNone(self.gif._target)

    async def test_editor_op_then_save_keeps_frames(self) -> None:
        out = BytesIO()
        result = await self.gif.resize((20, 20)).save(out)
        self.assertIsNone(result)
        out.seek(0)
        img = Image.open(out)
        self.assertEqual(getattr(img, "n_frames", 1), 2)
        self.assertEqual(img.size, (20, 20))

    async def test_editor_op_returns_wrapper(self) -> None:
        self.assertIs(await self.gif.resize((20, 20)), self.gif)

    async def test_editor_property_is_gif_editor(self) -> None:
        self.assertIsInstance(self.gif.editor, GifEditor)

    def test_gif_and_editor_methods_allowed(self) -> None:
        self.assertTrue(callable(self.gif.save))
        self.assertTrue(callable(self.gif.close))
        self.assertTrue(callable(self.gif.text))

    def test_gif_property_raises(self) -> None:
        with self.assertRaises(AttributeError):
            _ = self.gif.image_bytes  # type: ignore[attr-defined]


class TestAsyncSourceAndGifChecks(unittest.IsolatedAsyncioTestCase):
    """Clear errors for bad sources and for GIF calls that cannot run per frame."""

    async def test_bad_source_raises_type_error_on_await(self) -> None:
        with self.assertRaises(TypeError):
            await AsyncEditor(None).blur()  # pyright: ignore[reportArgumentType]

    def test_gif_value_methods_are_not_available(self) -> None:
        gif = AsyncGifEditor(BytesIO(_make_gif_bytes()))
        for name in ("to_bytes", "copy", "show", "fit_text"):
            with self.assertRaises(AttributeError, msg=name):
                getattr(gif, name)

    def test_gif_bad_arguments_fail_at_call(self) -> None:
        gif = AsyncGifEditor(BytesIO(_make_gif_bytes()))
        with self.assertRaises(TypeError):
            gif.resize(1, 2, 3, 4)
        self.assertEqual(gif._queue, [])
