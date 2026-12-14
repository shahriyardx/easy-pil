import DefaultTheme from "vitepress/theme"
import type { Theme } from "vitepress"
import EffectGallery from "./components/EffectGallery.vue"
import EffectPicker from "./components/EffectPicker.vue"
import ExampleGallery from "./components/ExampleGallery.vue"
import FeatureGrid from "./components/FeatureGrid.vue"
import HomeHero from "./components/HomeHero.vue"
import Playground from "./components/Playground.vue"
import { nav } from "./nav"
import "./style.css"

export default {
  extends: DefaultTheme,
  enhanceApp({ app, router }) {
    router.onAfterRouteChange = () => {
      nav.changes++
    }
    app.component("EffectGallery", EffectGallery)
    app.component("EffectPicker", EffectPicker)
    app.component("ExampleGallery", ExampleGallery)
    app.component("FeatureGrid", FeatureGrid)
    app.component("HomeHero", HomeHero)
    app.component("Playground", Playground)
  },
} satisfies Theme
