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


// Monochrome code themes: weight, italics and gray levels instead of hues.
function inkTheme(name: string, type: "dark" | "light", c: Record<string, string>) {
  return {
    name,
    type,
    colors: { "editor.background": c.bg, "editor.foreground": c.fg },
    tokenColors: [
      { settings: { foreground: c.fg } },
      { scope: ["keyword", "storage", "storage.type", "storage.modifier", "keyword.control", "keyword.operator.logical", "keyword.operator.new"], settings: { foreground: c.strong, fontStyle: "bold" } },
      { scope: ["string", "string.quoted", "string.template", "constant.character.escape"], settings: { foreground: c.soft, fontStyle: "italic" } },
      { scope: ["comment", "punctuation.definition.comment"], settings: { foreground: c.dim, fontStyle: "italic" } },
      { scope: ["entity.name.function", "support.function", "meta.function-call.generic", "entity.name.class", "entity.name.type", "support.class", "support.type"], settings: { foreground: c.strong } },
      { scope: ["constant.numeric", "constant.language", "variable.language"], settings: { foreground: c.strong } },
      { scope: ["keyword.operator", "punctuation", "meta.brace"], settings: { foreground: c.dim } },
    ],
  }
}

const inkDark = inkTheme("ink-dark", "dark", { bg: "#181817", fg: "#a9a59c", strong: "#e4e1d9", soft: "#c9c5bb", dim: "#6f6c66" })
const inkLight = inkTheme("ink-light", "light", { bg: "#ece9e1", fg: "#4a4843", strong: "#1a1a18", soft: "#3a3936", dim: "#807c73" })

const examples: [string, string][] = [
  ["profile_card", "Profile card"],
  ["welcome_banner", "Welcome banner"],
  ["music_card", "Music card"],
  ["leaderboard", "Leaderboard"],
  ["stats_dashboard", "Stats dashboard"],
  ["crypto_ticker", "Crypto ticker"],
  ["weather_card", "Weather card"],
  ["event_ticket", "Event ticket"],
  ["quote_card", "Quote card"],
  ["effects_showcase", "Effects showcase"],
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
    theme: { light: inkLight as any, dark: inkDark as any },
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
      { icon: "discord", link: "https://discord.gg/4rd4JQWmsY" },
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
