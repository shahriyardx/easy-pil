import { ref } from "vue"
import { withBase } from "vitepress"

export type RunResult = {
  images: { mime: string; url: string }[]
  stdout: string
  error: string | null
  ms: number
}

const TIMEOUT_MS = 20_000
export const status = ref("Python loads when you press Run")
export const busy = ref(false)

let worker: Worker | null = null
let ready = false
let seq = 0
const pending = new Map<number, { resolve: (r: RunResult) => void; timer?: number }>()

function armTimer(id: number) {
  const entry = pending.get(id)
  if (!entry || entry.timer) return
  entry.timer = window.setTimeout(() => {
    pending.delete(id)
    worker?.terminate()
    worker = null
    ready = false
    status.value = "Stopped after 20 s. Python restarts on the next Run."
    entry.resolve({ images: [], stdout: "", error: "Stopped: the code ran for more than 20 seconds.", ms: TIMEOUT_MS })
  }, TIMEOUT_MS)
}

function start(): Worker {
  const w = new Worker(new URL("./worker.ts", import.meta.url), { type: "module" })
  w.onmessage = (e) => {
    const m = e.data
    if (m.type === "status") {
      status.value = m.text
      if (m.text === "Ready") {
        ready = true
        for (const id of pending.keys()) armTimer(id)
      }
    }
    if (m.type === "result") {
      const entry = pending.get(m.id)
      if (!entry) return
      clearTimeout(entry.timer)
      pending.delete(m.id)
      const images = m.images.map((i: { mime: string; data: Uint8Array }) => ({
        mime: i.mime,
        url: URL.createObjectURL(new Blob([i.data], { type: i.mime })),
      }))
      status.value = m.error ? "Error" : `Done in ${m.ms} ms`
      entry.resolve({ images, stdout: m.stdout, error: m.error, ms: m.ms })
    }
  }
  w.onerror = (e) => {
    // The worker script did not load or crashed: free every waiting Run so the button works again.
    const reason = e.message || "the Python worker could not be loaded"
    w.terminate()
    if (worker === w) {
      worker = null
      ready = false
    }
    status.value = `Python failed to start: ${reason}`
    for (const [id, entry] of pending) {
      clearTimeout(entry.timer)
      pending.delete(id)
      entry.resolve({ images: [], stdout: "", error: `Python failed to start: ${reason}. Press Run to try again.`, ms: 0 })
    }
  }
  const abs = (p: string) => new URL(withBase(p), location.href).href
  w.postMessage({ type: "init", manifestUrl: abs("/wheels/manifest.json"), samplesUrl: abs("/samples/") })
  return w
}

export function run(code: string): Promise<RunResult> {
  worker ??= start()
  busy.value = true
  const id = ++seq
  return new Promise<RunResult>((resolve) => {
    pending.set(id, { resolve })
    // The 20 s limit starts once Python is ready, so a slow first download is not cut off.
    if (ready) armTimer(id)
    worker!.postMessage({ type: "run", id, code })
  }).finally(() => {
    busy.value = false
  })
}
