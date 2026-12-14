<script setup lang="ts">
import { ref } from "vue"
import { withBase } from "vitepress"

const copied = ref(false)
async function copy() {
  await navigator.clipboard.writeText("pip install easy-pil")
  copied.value = true
  setTimeout(() => (copied.value = false), 1500)
}
</script>

<template>
  <section class="hero">
    <a class="eyebrow" :href="withBase('/guide/async.html')">New · AsyncEditor</a>
    <h1>Image editing with Pillow, <em>made easy.</em></h1>
    <p class="lead">
      Draw text, shapes and gradients, apply 38 effects, and edit GIFs with a small, chainable API.
    </p>
    <div class="cta">
      <a class="btn primary" :href="withBase('/guide/install.html')">Get started</a>
      <a class="btn ghost" :href="withBase('/playground.html')">Open playground →</a>
    </div>
    <button class="pip" @click="copy">
      $ pip install easy-pil <span>{{ copied ? "copied" : "copy" }}</span>
    </button>
  </section>
</template>

<style scoped>
.hero {
  text-align: center;
  padding: 104px 24px 80px;
}
.eyebrow {
  font: 12px var(--vp-font-family-mono);
  color: var(--ep-ink-2);
  border: 1px solid var(--ep-line-2);
  padding: 3px 10px;
  border-radius: 3px;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  text-decoration: none;
}
.eyebrow:hover {
  color: var(--ep-ink);
  border-color: var(--ep-ink-3);
}
h1 {
  font-size: clamp(40px, 7vw, 62px);
  line-height: 1.04;
  letter-spacing: -0.035em;
  font-weight: 650;
  margin: 26px auto 18px;
  max-width: 820px;
  color: var(--ep-ink);
}
h1 em {
  font-style: normal;
  color: var(--ep-ink-2);
}
.lead {
  font-size: 18px;
  color: var(--ep-ink-2);
  max-width: 580px;
  margin: 0 auto;
}
.cta {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  justify-content: center;
  margin: 32px 0 20px;
}
.btn {
  padding: 11px 20px;
  border-radius: 4px;
  font-weight: 600;
  font-size: 14px;
  border: 1px solid var(--ep-ink);
  text-decoration: none;
}
.btn.primary {
  background: var(--ep-ink);
  color: var(--ep-bg);
}
.btn.primary:hover {
  background: var(--ep-ink-2);
  border-color: var(--ep-ink-2);
}
.btn.ghost {
  color: var(--ep-ink);
}
.btn.ghost:hover {
  background: var(--ep-bg-2);
}
.pip {
  display: inline-flex;
  gap: 12px;
  font: 13px var(--vp-font-family-mono);
  color: var(--ep-ink-2);
  border: 1px dashed var(--ep-line-2);
  padding: 9px 14px;
  border-radius: 4px;
}
.pip span {
  color: var(--ep-ink-3);
}
</style>
