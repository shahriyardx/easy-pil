"""Tests for utils."""

import unittest
from threading import get_ident
from unittest.mock import patch

import aiohttp
from aiohttp import web
from aiohttp.test_utils import TestServer
from PIL import Image

from easy_pil import AioEditor, Canvas, Editor, load_image, load_image_async
from easy_pil.utils import run_in_executor

_TEST_URL = "http://httpbin.org/image/png"


class TestUtils(unittest.IsolatedAsyncioTestCase):
    """Tests for utility functions."""

    def test_load_image(self) -> None:
        """Test loading an image from a URL."""
        try:
            img = load_image(_TEST_URL)
        except (OSError, aiohttp.ClientError):
            self.skipTest("network unavailable")
        assert isinstance(img, Image.Image)

    async def test_load_image_async(self) -> None:
        """Test loading an image asynchronously."""
        try:
            img = await load_image_async(_TEST_URL)
        except (OSError, aiohttp.ClientError):
            self.skipTest("network unavailable")
        assert isinstance(img, Image.Image)

    async def test_aio_editor(self) -> None:
        """Test AioEditor execution."""
        canvas = Canvas((100, 100), color="black")
        aio = AioEditor(canvas)
        editor = await aio.execute()

        assert isinstance(editor, Editor)

    async def test_load_image_async_no_session(self) -> None:
        """Test load_image_async without existing session."""
        try:
            img = await load_image_async(_TEST_URL)
        except (OSError, aiohttp.ClientError):
            self.skipTest("network unavailable")
        assert isinstance(img, Image.Image)

    async def test_load_image_async_with_session(self) -> None:
        """Test load_image_async with aiohttp session."""
        try:
            async with aiohttp.ClientSession() as session:
                img = await load_image_async(_TEST_URL, session=session)
        except (OSError, aiohttp.ClientError):
            self.skipTest("network unavailable")
        assert isinstance(img, Image.Image)

    async def test_load_image_async_decodes_in_worker(self) -> None:
        """Decode the network response off the event-loop thread."""
        png = Editor(Canvas((4, 3), color="red")).to_bytes()
        loop_thread = get_ident()
        convert = Image.Image.convert

        async def serve_image(request: web.Request) -> web.Response:
            return web.Response(body=png, content_type="image/png")

        def convert_off_loop(image: Image.Image, mode: str) -> Image.Image:
            self.assertNotEqual(get_ident(), loop_thread)
            return convert(image, mode)

        app = web.Application()
        app.router.add_get("/image.png", serve_image)
        async with TestServer(app) as server:
            with patch.object(Image.Image, "convert", convert_off_loop):
                with await load_image_async(
                    str(server.make_url("/image.png"))
                ) as image:
                    self.assertEqual(image.getpixel((0, 0)), (255, 0, 0, 255))

    async def test_run_in_executor(self) -> None:
        """Test run_in_executor utility."""
        result = await run_in_executor(Image.new, mode="RGBA", size=(10, 10))
        self.assertIsInstance(result, Image.Image)


if __name__ == "__main__":
    unittest.main()
