import { readFileSync } from "node:fs"
import { defineConfig } from "vitepress"

function docsBase(): string {
  const explicit = process.env.DOCS_BASE
  const rtd = process.env.READTHEDOCS_CANONICAL_URL
  let base = explicit ?? (rtd ? new URL(rtd).pathname : "/")
  if (!base.startsWith("/")) base = "/" + base
  if (!base.endsWith("/")) base += "/"
  return base
}

const base = docsBase()
const version =
  readFileSync(new URL("../../easy_pil/_version.py", import.meta.url), "utf8").match(
    /__version__: str = "([^"]+)"/,
  )?.[1] ?? "dev"



const examples: [string, string][] = [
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
  ["animated_gif", "Animated GIF"],
]

export default defineConfig({
  title: "easy-pil",
  description: "Image editing with Pillow, made easy.",
  base,
  srcExclude: ["superpowers/**"],
  appearance: "dark",
  head: [
    ["link", { rel: "icon", type: "image/png", href: `${base}logo.png` }],
    ["meta", { name: "theme-color", content: "#121211" }],
  ],
  markdown: {
    theme: { light: "github-light", dark: "github-dark" },
  },
  themeConfig: {
    logo: "/logo.png",
    nav: [
      { text: "Guide", link: "/guide/install", activeMatch: "/guide/" },
      { text: "Examples", link: "/examples/", activeMatch: "/examples/" },
      { text: "Playground", link: "/playground" },
      { text: "API", link: "/api/editor", activeMatch: "/api/" },
      {
        text: `v${version}`,
        items: [
          { text: "Releases", link: "https://github.com/shahriyardx/easy-pil/releases" },
          { text: "PyPI", link: "https://pypi.org/project/easy-pil/" },
        ],
      },
    ],
    sidebar: {
      "/guide/": [
        {
          text: "Getting started",
          items: [
            { text: "Install", link: "/guide/install" },
            { text: "Quick start", link: "/guide/quick-start" },
          ],
        },
        {
          text: "Editing",
          items: [
            { text: "Editor basics", link: "/guide/editor-basics" },
            { text: "Text and fonts", link: "/guide/text-and-fonts" },
            { text: "Shapes", link: "/guide/shapes" },
            { text: "Colors and gradients", link: "/guide/colors-and-gradients" },
            { text: "Effects", link: "/guide/effects" },
            { text: "GIFs", link: "/guide/gif" },
          ],
        },
        {
          text: "Apps",
          items: [
            { text: "Async", link: "/guide/async" },
            { text: "Discord bots", link: "/guide/discord-bots" },
          ],
        },
      ],
      "/examples/": [
        {
          text: "Examples",
          items: [
            { text: "Gallery", link: "/examples/" },
            ...examples.map(([slug, text]) => ({ text, link: `/examples/${slug}` })),
          ],
        },
      ],
      "/api/": [
        {
          text: "API reference",
          items: [
            { text: "Editor", link: "/api/editor" },
            { text: "Canvas", link: "/api/canvas" },
            { text: "Font", link: "/api/font" },
            { text: "Text", link: "/api/text" },
            { text: "Effects", link: "/api/effects" },
            { text: "Gradients", link: "/api/gradients" },
            { text: "GifEditor", link: "/api/gif-editor" },
            { text: "Async editors", link: "/api/async" },
            { text: "Utils", link: "/api/utils" },
            { text: "Color", link: "/api/color" },
          ],
        },
      ],
    },
    search: { provider: "local" },
    outline: [2, 3],
    socialLinks: [
      { icon: "github", link: "https://github.com/shahriyardx/easy-pil" },
      { icon: "discord", link: "https://discord.gg/a46ww56kXv" },
    ],
    editLink: {
      pattern: "https://github.com/shahriyardx/easy-pil/edit/master/docs/:path",
      text: "Edit this page on GitHub",
    },
    footer: {
      message: "Released under the MIT License.",
      copyright: "Copyright © 2021-present Md Shahriyar Alam",
    },
  },
  vite: { worker: { format: "es" } },
})
