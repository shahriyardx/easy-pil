<script setup lang="ts">
import { computed } from "vue"
import { withBase } from "vitepress"

const props = withDefaults(defineProps<{ limit?: number }>(), { limit: 0 })

const all: [string, string, string][] = [
  ["profile_card", "Profile card", "png"],
  ["stats_dashboard", "Stats dashboard", "png"],
  ["music_card", "Music card", "png"],
  ["leaderboard", "Leaderboard", "png"],
  ["event_ticket", "Event ticket", "png"],
  ["crypto_ticker", "Crypto ticker", "png"],
  ["welcome_banner", "Welcome banner", "png"],
  ["weather_card", "Weather card", "png"],
  ["quote_card", "Quote card", "png"],
  ["effects_showcase", "Effects showcase", "png"],
  ["animated_gif", "Animated GIF", "gif"],
]
const items = computed(() => (props.limit ? all.slice(0, props.limit) : all))
</script>

<template>
  <div class="gal">
    <a v-for="[slug, title, ext] in items" :key="slug" class="fig" :href="withBase(`/examples/${slug}.html`)">
      <img :src="withBase(`/examples/${slug}.${ext}`)" :alt="title" loading="lazy" />
      <span>{{ title }} <em>code</em></span>
    </a>
  </div>
</template>

<style scoped>
.gal {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 20px;
}
.fig {
  display: block;
  text-decoration: none;
}
.fig img {
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: cover;
  display: block;
  border: 1px solid var(--ep-line-2);
  border-radius: 4px;
  filter: grayscale(1) contrast(1.05) brightness(0.92);
  transition: filter 0.25s;
}
.fig:hover img,
.fig:focus-visible img {
  filter: none;
}
.fig span {
  display: flex;
  justify-content: space-between;
  padding: 10px 2px;
  font-size: 14px;
  color: var(--ep-ink-2);
}
.fig em {
  font: 12px var(--vp-font-family-mono);
  font-style: normal;
  color: var(--ep-ink-3);
  text-decoration: underline;
  text-underline-offset: 3px;
}
</style>
