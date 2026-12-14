<script setup lang="ts">
import { computed, ref } from "vue"
import { withBase } from "vitepress"
import effects from "../generated/effects.json"

const name = ref("Duotone")
const fx = computed(() => effects.find((e) => e.name === name.value) ?? effects[0])
</script>

<template>
  <div class="picker">
    <img :src="withBase(fx.image)" :alt="`${fx.name} effect`" />
    <div class="ctl">
      <label for="fx-select">Effect</label>
      <select id="fx-select" v-model="name">
        <option v-for="e in effects" :key="e.name" :value="e.name">{{ e.name }}</option>
      </select>
      <p>{{ fx.doc }}</p>
      <code>editor.effect({{ fx.code }})</code>
    </div>
  </div>
</template>

<style scoped>
.picker {
  display: grid;
  grid-template-columns: 1fr 240px;
  gap: 20px;
  padding: 16px;
  border: 1px solid var(--ep-line-2);
  border-radius: 6px;
  margin: 20px 0;
}
img {
  width: 100%;
  border-radius: 4px;
  border: 1px solid var(--ep-line);
}
label {
  display: block;
  font: 12px var(--vp-font-family-mono);
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--ep-ink-3);
  margin-bottom: 6px;
}
select {
  width: 100%;
  padding: 7px 8px;
  border-radius: 4px;
  border: 1px solid var(--ep-line-2);
  background: var(--ep-bg-2);
  color: var(--ep-ink);
}
p {
  font-size: 14px;
  color: var(--ep-ink-2);
}
code {
  display: block;
  font-size: 12px;
  word-break: break-all;
}
@media (max-width: 640px) {
  .picker {
    grid-template-columns: 1fr;
  }
}
</style>
