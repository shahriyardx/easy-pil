<script setup lang="ts">
const features = [
  { title: "Text and fonts", text: "Bundled Poppins, Montserrat and Caveat. Rich text, text boxes, fit-to-width and gradient text." },
  { title: "Shapes", text: "Rectangles, rounded bars, donuts, stars, squircles, speech bubbles and polygons." },
  { title: "38 effects", text: "Glow, duotone, halftone, dither, glitch, tilt-shift and more." },
  { title: "Gradients", text: "Linear and radial gradients as fills for shapes, text and canvases." },
  { title: "GIF editing", text: "Apply Editor calls to every frame and keep the frame timing." },
  { title: "Async", text: "AsyncEditor runs edits in a thread, so the event loop does not block." },
]
</script>

<template>
  <div class="grid">
    <div v-for="(f, i) in features" :key="f.title" class="cell">
      <span class="n">{{ String(i + 1).padStart(2, "0") }}</span>
      <h3>{{ f.title }}</h3>
      <p>{{ f.text }}</p>
    </div>
  </div>
</template>

<style scoped>
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  border-top: 1px solid var(--ep-line);
  border-left: 1px solid var(--ep-line);
}
.cell {
  padding: 26px;
  border-right: 1px solid var(--ep-line);
  border-bottom: 1px solid var(--ep-line);
}
.n {
  font: 12px var(--vp-font-family-mono);
  color: var(--ep-ink-3);
}
h3 {
  margin: 10px 0 6px;
  font-size: 17px;
  font-weight: 650;
  color: var(--ep-ink);
}
p {
  margin: 0;
  color: var(--ep-ink-2);
  font-size: 15px;
  line-height: 1.6;
}
</style>
