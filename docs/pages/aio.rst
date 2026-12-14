Async image editing
===================

``AioEditor`` queues calls to public instance methods on
:class:`~easy_pil.editor.Editor`. Queue calls on separate lines because each
call returns ``None``. Await ``execute()`` to run the queue in order in a worker
thread and get an ``Editor`` with the resulting image.

.. code-block:: python

    from easy_pil import AioEditor, Canvas

    async def render() -> None:
        editor = AioEditor(Canvas(width=200, height=150, color="white"))
        editor.rectangle((10, 10), width=100, height=80, fill="black")
        editor.save("output.png")
        await editor.execute()

Use :meth:`~easy_pil.aio_editor.AioEditor.from_url` for a remote image.
For several independent sources, :meth:`~easy_pil.aio_editor.AioEditor.gather`
returns a list of regular editors in input order.

.. autoclass:: easy_pil.aio_editor.AioEditor
   :members:

AsyncEditor and AsyncGifEditor
------------------------------
Every Editor method can be awaited. Calls run in a background thread, so they
do not block the event loop. Chain calls and await once.

.. code-block:: python3

    from easy_pil import AsyncEditor, AsyncGifEditor

    editor = AsyncEditor(your_image)
    await editor.resize((200, 200))
    await editor.circle_image().blur(amount=2)
    data = await editor.to_bytes()      # bytes
    await editor.save("out.png")
    editor.editor                        # the plain Editor

    editor = await AsyncEditor.from_url(url)

    gif = AsyncGifEditor("in.gif")
    await gif.text((10, 10), "hi").save("out.gif")

``await`` returns the result of the last call. Methods that return the Editor
give back the async object, so you can keep using it.

Do not await the same instance from two tasks at the same time.
