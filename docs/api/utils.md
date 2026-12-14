# Utils

Helpers to load images from the web and to run blocking code in a thread.

## load_image

```py
load_image(link: str, *, raw: bool = False) -> PIL.Image.Image | PIL.GifImagePlugin.GifImageFile
```

Load image from link.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `link` | `str` | — | Image link. |
| `raw` | `bool` | `False` | If you want the raw image without any conversion. |

Returns `PIL.Image.Image`: The loaded image.

## load_image_async

```py
async load_image_async(link: str, session: aiohttp.client.ClientSession | None = None, *, raw: bool = False) -> PIL.Image.Image | PIL.GifImagePlugin.GifImageFile
```

Load image from link (async).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `link` | `str` | — | URL of the image. |
| `session` | `aiohttp.client.ClientSession \| None` | `None` | ClientSession for making requests, defaults to None. |
| `raw` | `bool` | `False` | If you want the raw image without any conversion. |

Returns `PIL.Image.Image`: The loaded image.

## run_in_executor

```py
async run_in_executor(func: collections.abc.Callable[..., typing.Any], **kwargs: Any) -> Any
```

Run function in executor.
