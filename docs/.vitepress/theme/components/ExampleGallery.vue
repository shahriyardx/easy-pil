<script setup lang="ts">
import { withBase } from "vitepress"

const items = [
  ["weather_card", "Weather card"],
  ["music_card", "Music card"],
  ["profile_card", "Profile card"],
  ["event_ticket", "Event ticket"],
  ["leaderboard", "Leaderboard"],
  ["stats_dashboard", "Stats dashboard"],
  ["welcome_banner", "Welcome banner"],
  ["crypto_ticker", "Crypto ticker"],
  ["effects_showcase", "Effects showcase"],
  ["quote_card", "Quote card"],
]
</script>

<template>
  <div class="gal">
    <a v-for="[slug, title] in items" :key="slug" class="fig" :href="withBase(`/examples/${slug}.html`)">
      <img :src="withBase(`/examples/${slug}.png`)" :alt="title" loading="lazy" />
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
  object-fit: contain;
  display: block;
  border: 1px solid var(--ep-line-2);
  border-radius: 4px;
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
