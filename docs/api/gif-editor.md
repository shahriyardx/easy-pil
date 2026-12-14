# GifEditor

`GifEditor` applies Editor calls to every frame of a GIF. Calls are stored and run on each frame when the GIF is saved; they return `None`. See [GIFs](/guide/gif).

## GifEditor

Open a GIF from a path, a `BytesIO` or an open Pillow GIF. Use it as a context manager to close the source.

```py
GifEditor(image: str | BytesIO | Path | GifImageFile)
```

Any [`Editor`](/api/editor) method can be called on a `GifEditor`.

### save

```py
save(fp: str | Path | BytesIO, **kwargs: Any)
```

Save the image.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `fp` | `str \| Path \| BytesIO` | — | File path or buffer. |

### image_bytes

Property. Return image bytes.

### close

```py
close()
```

Close the source image and drop the queued operations.
