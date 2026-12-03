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
