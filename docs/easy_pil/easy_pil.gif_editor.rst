GifEditor
=========================

Queue edits on separate lines. Each queued method returns ``None``. Calls run
for every frame when you call :meth:`~easy_pil.gif_editor.GifEditor.save` or
read :attr:`~easy_pil.gif_editor.GifEditor.image_bytes`. Saving uses the
source frame durations unless you pass a ``duration`` override to ``save()``.

.. autoclass:: easy_pil.gif_editor.GifEditor
   :members:
   :undoc-members:
