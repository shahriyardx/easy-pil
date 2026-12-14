# Async

Image work is CPU work. In an async program, such as a Discord bot or a web server, a long edit blocks the event loop and every other task waits.

easy-pil's async classes run the work in a thread, so the event loop keeps running.

## AsyncEditor

[`AsyncEditor`](/api/async#asynceditor) has every Editor method. Properties such as `last_text_size` are on `editor.editor`. Put `await` in front of a call, or in front of a chain:

```python
import asyncio

from easy_pil import AsyncEditor, Font


async def main() -> None:
    editor = AsyncEditor("avatar.png")
    await editor.resize((128, 128))
    await editor.circle_image().rotate(10).text((10, 10), "hi", font=Font.poppins(size=20))
    data = await editor.to_bytes()
    await editor.save("avatar-round.png")
    print(len(data), editor.editor.image.size)


asyncio.run(main())
```

How it works:

- Each call is stored and returns the same `AsyncEditor`, so calls chain.
- `await` runs every stored call in one background thread job.
- `await` returns the result of the last call. If that call returns the Editor, you get the `AsyncEditor` back. `to_bytes()` gives `bytes`; `save()` gives `None`.
- The image is loaded on the first `await`, also in the thread.
- `editor.editor` is the plain [`Editor`](/api/editor) inside.

### Rules

- A call that does not return the Editor, such as `to_bytes()`, `copy()` or `save()`, must be the last call in a chain. Otherwise `await` raises `TypeError`.
- If a call fails, `await` raises its error. Calls before it stay applied. The stored calls are cleared.
- Do not await the same instance from two tasks at the same time. Use one instance per task.
- Cancelling an `await` does not stop the thread. The next `await` on that instance waits for it to finish.
- Calls you make without `await` are not lost. They run on the next `await`.

### Load from a URL

```py
editor = await AsyncEditor.from_url("https://example.com/avatar.png")
```

## AsyncGifEditor

[`AsyncGifEditor`](/api/async#asyncgifeditor) does the same for [`GifEditor`](/guide/gif). Editor calls that edit the image are applied to every frame when you save.

```python
import asyncio

from PIL import Image

from easy_pil import AsyncGifEditor, Font


async def main() -> None:
    frames = [Image.new("RGB", (240, 120), color) for color in ("#121211", "#6f6c66")]
    frames[0].save("in.gif", save_all=True, append_images=frames[1:], duration=300, loop=0)

    gif = AsyncGifEditor("in.gif")
    await gif.text((24, 36), "easy-pil", font=Font.poppins("bold", size=36), color="white").save("out.gif")


asyncio.run(main())
```

## AioEditor

[`AioEditor`](/api/async#aioeditor) is the older async class. It is kept so existing code keeps working.

Calls on `AioEditor` return `None` and are stored. `await execute()` runs them in a thread and returns an `Editor`.

```python
import asyncio

from easy_pil import AioEditor, Canvas


async def main() -> None:
    editor = AioEditor(Canvas((200, 150), color="white"))
    editor.rectangle((10, 10), width=100, height=80, fill="black")
    result = await editor.execute()
    result.save("aio.png")


asyncio.run(main())
```

[`AioEditor.gather`](/api/async#gather) builds many Editors at the same time, one per source:

```python
import asyncio

from easy_pil import AioEditor


async def main() -> None:
    editors = await AioEditor.gather(["avatar.png", "photo.png"])
    print([e.image.size for e in editors])


asyncio.run(main())
```

## Load images without blocking

[`load_image_async`](/api/utils#load-image-async) downloads an image with aiohttp:

```py
from easy_pil import load_image_async

image = await load_image_async("https://example.com/avatar.png")
```

Pass your own `aiohttp.ClientSession` with `session=` to reuse connections.
