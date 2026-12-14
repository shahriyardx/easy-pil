<script setup lang="ts">
import { withBase } from "vitepress"
import effects from "../generated/effects.json"
</script>

<template>
  <div class="fx-grid">
    <figure v-for="fx in effects" :id="fx.name.toLowerCase()" :key="fx.name">
      <img :src="withBase(fx.image)" :alt="`${fx.name} effect`" loading="lazy" />
      <figcaption>
        <strong>{{ fx.name }}</strong>
        <span>{{ fx.doc }}</span>
        <code>editor.effect({{ fx.code }})</code>
      </figcaption>
    </figure>
  </div>
</template>

<style scoped>
.fx-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(210px, 1fr));
  gap: 16px;
  margin: 20px 0;
}
figure {
  margin: 0;
  border: 1px solid var(--ep-line);
  border-radius: 4px;
  overflow: hidden;
}
img {
  width: 100%;
  display: block;
  aspect-ratio: 8 / 5;
  object-fit: cover;
  border-bottom: 1px solid var(--ep-line);
}
figcaption {
  display: grid;
  gap: 4px;
  padding: 10px 12px;
  font-size: 13px;
  line-height: 1.5;
  color: var(--ep-ink-2);
}
strong {
  color: var(--ep-ink);
  font-size: 14px;
}
code {
  font-size: 11.5px;
  word-break: break-all;
  color: var(--ep-ink-3);
}
</style>
