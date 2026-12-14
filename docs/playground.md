---
title: Playground
layout: page
---

<section class="ep-page">

# Playground

Edit the code and press **Run** (or <kbd>Ctrl</kbd>+<kbd>Enter</kbd>). Python runs in your browser with [Pyodide](https://pyodide.org).

- `editor.show()` shows an image. If nothing is shown, a variable named `editor` is shown.
- Sample images: `/samples/avatar.png` (256×256) and `/samples/photo.png` (640×400).
- Loading images from URLs usually fails in the browser (CORS). `AsyncEditor` needs threads, which the browser playground does not have.

<ClientOnly><Playground /></ClientOnly>

</section>
