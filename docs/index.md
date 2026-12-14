---
layout: page
title: easy-pil
---

<HomeHero />

<section class="ep-home-sec">
  <span class="ep-label">01 — Playground</span>
  <h2>Try it in your browser</h2>
  <p>Real Python and real easy-pil, running in your browser. Edit the code and press Run.</p>
  <ClientOnly><Playground compact /></ClientOnly>
</section>

<section class="ep-home-sec">
  <span class="ep-label">02 — Features</span>
  <h2>What it does</h2>
  <p>Most Editor methods return the Editor, so calls chain.</p>
  <FeatureGrid />
</section>

<section class="ep-home-sec">
  <span class="ep-label">03 — Examples</span>
  <h2>Made with easy-pil</h2>
  <p>Hover an image to see it in color. Each example comes with its full source code.</p>
  <ExampleGallery :limit="6" />
</section>
