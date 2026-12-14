<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref, shallowRef } from "vue"
import { useRouter, withBase } from "vitepress"
import { nav } from "../nav"
import { snippets } from "../playground/snippets"
import { busy, run, status, type RunResult } from "../playground/runtime"

const props = withDefaults(defineProps<{ compact?: boolean; full?: boolean; initial?: string }>(), {
  compact: false,
  full: false,
  initial: "card",
})

// VitePress reports one route change for the first page load (checked in the browser).
const NAV_CHANGES_ON_LOAD = 1
const router = useRouter()
const host = ref<HTMLElement>()
const view = shallowRef<any>()
const active = ref(props.initial)
const result = ref<RunResult | null>(null)

function code(): string {
  return view.value?.state.doc.toString() ?? ""
}

function load(id: string) {
  active.value = id
  const text = snippets.find((s) => s.id === id)?.code ?? ""
  view.value?.dispatch({ changes: { from: 0, to: view.value.state.doc.length, insert: text } })
}

// Go back to the page the visitor came from on this site, else to the home page.
// A click with a modifier key keeps the browser's own link behavior (new tab).
function back(e: MouseEvent) {
  if (e.button !== 0 || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return
  e.preventDefault()
  if (nav.changes > NAV_CHANGES_ON_LOAD) history.back()
  else router.go(withBase("/"))
}

async function execute() {
  if (busy.value) return
  result.value = await run(code())
}

onMounted(async () => {
  const [cm, { python }, { keymap }, { Prec }, { HighlightStyle, syntaxHighlighting }, { tags: t }] =
    await Promise.all([
      import("codemirror"),
      import("@codemirror/lang-python"),
      import("@codemirror/view"),
      import("@codemirror/state"),
      import("@codemirror/language"),
      import("@lezer/highlight"),
    ])
  // Same colors as the Shiki github-light / github-dark themes used for code blocks.
  const style = HighlightStyle.define([
    { tag: [t.keyword, t.definitionKeyword, t.controlKeyword, t.moduleKeyword, t.operatorKeyword], color: "var(--ep-syn-keyword)" },
    { tag: t.string, color: "var(--ep-syn-string)" },
    { tag: [t.number, t.bool, t.null, t.atom], color: "var(--ep-syn-constant)" },
    { tag: [t.function(t.variableName), t.function(t.propertyName), t.className, t.definition(t.variableName)], color: "var(--ep-syn-function)" },
    { tag: t.comment, color: "var(--ep-syn-comment)", fontStyle: "italic" },
  ])
  const theme = cm.EditorView.theme({
    "&": { backgroundColor: "transparent", color: "var(--ep-syn-fg)", height: "100%" },
    ".cm-content": { fontFamily: "var(--vp-font-family-mono)", fontSize: "13.5px", caretColor: "var(--ep-ink)" },
    ".cm-gutters": { backgroundColor: "transparent", border: "none", color: "var(--ep-ink-3)" },
    ".cm-activeLine, .cm-activeLineGutter": { backgroundColor: "var(--vp-c-default-soft)" },
    "&.cm-focused": { outline: "none" },
    "&.cm-focused .cm-selectionBackground, .cm-selectionBackground": { backgroundColor: "var(--vp-c-brand-soft)" },
  })
  view.value = new cm.EditorView({
    parent: host.value!,
    doc: snippets.find((s) => s.id === props.initial)?.code ?? "",
    extensions: [
      cm.basicSetup,
      cm.EditorView.lineWrapping,
      python(),
      theme,
      syntaxHighlighting(style),
      Prec.highest(keymap.of([{ key: "Mod-Enter", run: () => { execute(); return true } }])),
    ],
  })
})

onBeforeUnmount(() => view.value?.destroy())
</script>

<template>
  <div class="ep-pg" :class="{ compact, full }">
    <div class="ep-pg-head">
      <!-- VitePress's router handles link clicks in the capture phase, before
           this handler; it skips links with a target, so this click is ours alone. -->
      <a v-if="full" class="back" :href="withBase('/')" target="_self" @click="back">
        <span aria-hidden="true">←</span> Back
      </a>
      <button
        v-for="s in snippets"
        :key="s.id"
        class="tab"
        :class="{ on: s.id === active }"
        @click="load(s.id)"
      >
        {{ s.label }}
      </button>
      <span class="st" aria-live="polite">{{ status }}</span>
      <button class="reset" title="Reset the snippet" @click="load(active)">Reset</button>
      <button class="run" :disabled="busy" @click="execute">{{ busy ? "Running…" : "Run" }}</button>
    </div>
    <div ref="host" class="ep-pg-code" />
    <div class="ep-pg-out">
      <template v-if="result">
        <pre v-if="result.error" class="err">{{ result.error }}</pre>
        <img v-for="(img, i) in result.images" :key="i" :src="img.url" alt="Output image" />
        <pre v-if="result.stdout" class="stdout">{{ result.stdout }}</pre>
      </template>
      <p v-else class="hint">
        Press <kbd>Run</kbd> or <kbd>Ctrl</kbd>+<kbd>Enter</kbd>.<br />
        The first run downloads Python (about 10 MB).
        <template v-if="full">
          <br />Sample images: <code>/samples/avatar.png</code> and <code>/samples/photo.png</code>.
          <br /><code>editor.show()</code> shows an image. If nothing is shown, <code>editor</code> is shown.
          <br />AsyncEditor and loading images from URLs do not work in the browser.
        </template>
      </p>
    </div>
  </div>
</template>

<style scoped>
.ep-pg {
  display: grid;
  grid-template-columns: 1.1fr 1fr;
  grid-template-rows: auto minmax(380px, 1fr);
  border: 1px solid var(--ep-line-2);
  border-radius: 6px;
  overflow: hidden;
  margin: 24px 0;
  background: var(--ep-bg);
}
.ep-pg.compact {
  grid-template-rows: auto minmax(320px, 1fr);
}
.ep-pg-head {
  grid-column: 1 / -1;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 4px;
  padding: 8px 12px;
  border-bottom: 1px solid var(--ep-line-2);
  font-size: 13px;
}
.back {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 12px 4px 4px;
  margin-right: 8px;
  border-right: 1px solid var(--ep-line-2);
  color: var(--ep-ink-2);
  font-weight: 600;
  text-decoration: none;
}
.back:hover {
  color: var(--ep-ink);
}
.tab {
  padding: 4px 10px;
  border-radius: 3px;
  color: var(--ep-ink-3);
}
.tab:hover {
  color: var(--ep-ink);
}
.tab.on {
  color: var(--ep-ink);
  background: var(--ep-panel);
}
.st {
  margin-left: auto;
  margin-right: 8px;
  font: 12px var(--vp-font-family-mono);
  color: var(--ep-ink-3);
}
.reset {
  padding: 5px 10px;
  border-radius: 4px;
  color: var(--ep-ink-2);
  border: 1px solid var(--ep-line-2);
}
.run {
  padding: 5px 16px;
  border-radius: 4px;
  font-weight: 700;
  background: var(--ep-ink);
  color: var(--ep-bg);
}
.run:disabled {
  opacity: 0.55;
  cursor: progress;
}
.ep-pg-code {
  border-right: 1px solid var(--ep-line-2);
  background: var(--ep-bg-2);
  overflow: auto;
  min-width: 0;
}
.ep-pg-out {
  padding: 20px;
  display: grid;
  gap: 12px;
  align-content: center;
  justify-items: center;
  overflow: auto;
  min-width: 0;
  background-color: var(--ep-bg);
  background-image: radial-gradient(var(--ep-line) 1px, transparent 1px);
  background-size: 14px 14px;
}
.ep-pg-out img {
  max-width: 100%;
  border: 1px solid var(--ep-line-2);
  border-radius: 4px;
}
.err,
.stdout {
  width: 100%;
  margin: 0;
  padding: 12px;
  border-radius: 4px;
  font: 12px/1.6 var(--vp-font-family-mono);
  white-space: pre-wrap;
  border: 1px solid var(--ep-line-2);
  background: var(--ep-bg-2);
}
.err {
  color: var(--ep-ink);
  border-left: 3px solid var(--ep-ink);
}
.stdout {
  color: var(--ep-ink-2);
}
.hint {
  color: var(--ep-ink-2);
  font-size: 14px;
  text-align: center;
  line-height: 1.8;
}
kbd {
  font: 12px var(--vp-font-family-mono);
  border: 1px solid var(--ep-line-2);
  border-radius: 3px;
  padding: 0 5px;
}
/* Full screen: two halves, like an editor. The page hides the site top bar. */
.ep-pg.full {
  grid-template-columns: 1fr 1fr;
  grid-template-rows: auto minmax(0, 1fr);
  height: 100dvh;
  margin: 0;
  border: none;
  border-radius: 0;
}
.full .hint code {
  font: 12px var(--vp-font-family-mono);
  padding: 1px 4px;
  border-radius: 3px;
  background: var(--ep-bg-2);
}
@media (max-width: 768px) {
  .ep-pg.full {
    grid-template-columns: 1fr;
    grid-template-rows: auto minmax(0, 1fr) minmax(0, 1fr);
  }
  .ep-pg {
    grid-template-columns: 1fr;
    grid-template-rows: auto 320px auto;
  }
  .ep-pg-code {
    border-right: none;
    border-bottom: 1px solid var(--ep-line-2);
  }
}
</style>
