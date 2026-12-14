# Async editors

Three classes run image work in a thread, so an async program does not block. See [Async](/guide/async) for examples and rules.

## AsyncEditor

An awaitable [`Editor`](/api/editor). Every Editor method (not properties or class methods) can be called on it; calls are stored and return the `AsyncEditor`, and `await` runs them in one thread job. The image is loaded on the first `await`.

```py
AsyncEditor(source: Image | str | bytes | BytesIO | Editor | Canvas | Path)
```

Rules:

- `await` returns the last call's result, or the `AsyncEditor` when that result is the Editor.
- A call that returns a value must be last in the chain; otherwise `TypeError`.
- If a call fails, earlier calls stay applied and the stored calls are cleared.
- Do not await one instance from two tasks at the same time.

### editor

Property. The plain `Editor` inside. Built on first access if needed.

### from_url

```py
async AsyncEditor.from_url(url: str) -> Self
```

Load an image from `url` and wrap it. (classmethod)

## AsyncGifEditor

An awaitable [`GifEditor`](/api/gif-editor). Editor calls are applied to every frame on save; they return the `AsyncGifEditor`.

```py
AsyncGifEditor(source: str | BytesIO | Path | GifImageFile)
```

`AsyncGifEditor` also has the `editor` property (the plain `GifEditor`).

### from_url

```py
async AsyncGifEditor.from_url(url: str) -> Self
```

Load a GIF from `url` and wrap it. (classmethod)

## AioEditor

The older async class. Calls return `None` and are stored; `await execute()` runs them in a thread and returns an `Editor`.

```py
AioEditor(source: Image | str | BytesIO | Editor | Canvas | Path)
```

### execute

```py
async execute() -> Editor
```

Run the queued calls in order in a worker and return the Editor.

### gather

```py
async AioEditor.gather(sources: Sequence[Image | str | BytesIO | Editor | Canvas | Path]) -> list[Editor]
```

Build one Editor per source concurrently.

Each (blocking) Editor construction, including any image loading, is run
in the default executor so that many sources can be prepared in
parallel. This is useful, for example, to load and prepare many Discord
avatars at once. (staticmethod)

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `sources` | `Sequence[Image \| str \| BytesIO \| Editor \| Canvas \| Path]` | — | The image sources to build Editors from. |

Returns `list[Editor]`: One Editor per source, in the same order as `sources`.

### from_url

```py
async AioEditor.from_url(url: str) -> AioEditor
```

Asynchronously load an image from a URL and wrap it in an AioEditor. (classmethod)

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `url` | `str` | — | The URL to load the image from. |

Returns `AioEditor`: An AioEditor wrapping the loaded image.
