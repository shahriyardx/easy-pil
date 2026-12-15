/// <reference lib="webworker" />
import setupCode from "./setup.py?raw"

export const PYODIDE_VERSION = "314.0.8"
const INDEX_URL = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/`

let booting: Promise<any> | null = null
let images: { mime: string; data: Uint8Array }[] = []

const post = (msg: unknown, transfer: Transferable[] = []) =>
  (self as unknown as Worker).postMessage(msg, transfer)

async function boot(manifestUrl: string, samplesUrl: string) {
  post({ type: "status", text: "Loading Python…" })
  const { loadPyodide } = await import(/* @vite-ignore */ `${INDEX_URL}pyodide.mjs`)
  const py = await loadPyodide({ indexURL: INDEX_URL })
  post({ type: "status", text: "Installing packages…" })
  await py.loadPackage(["micropip", "pillow", "numpy"])
  const manifest = await (await fetch(manifestUrl)).json()
  py.globals.set("_wheel_url", new URL(manifest.wheel, manifestUrl).href)
  await py.runPythonAsync(`
import micropip
await micropip.install(["typing-extensions", "requests", "aiohttp", "emoji>=2.15", "graphemeu>=0.11"])
await micropip.install(_wheel_url, deps=False)
`)
  py.FS.mkdirTree("/samples")
  for (const name of ["avatar.png", "photo.png"]) {
    const res = await fetch(new URL(name, samplesUrl))
    py.FS.writeFile(`/samples/${name}`, new Uint8Array(await res.arrayBuffer()))
  }
  py.registerJsModule("_playground", {
    show: (mime: string, data: Uint8Array) => images.push({ mime, data: data.slice() }),
  })
  py.runPython(setupCode)
  post({ type: "status", text: "Ready" })
  return py
}

self.onmessage = async (e: MessageEvent) => {
  const msg = e.data
  if (msg.type === "init") {
    booting ??= boot(msg.manifestUrl, msg.samplesUrl)
    return
  }
  if (msg.type !== "run") return
  let stdout = ""
  let error: string | null = null
  images = []
  let t0 = performance.now()
  try {
    const py = await booting
    t0 = performance.now()
    py.setStdout({ batched: (s: string) => { stdout += s + "\n" } })
    post({ type: "status", text: "Running…" })
    py.globals.set("_code", msg.code)
    error = (await py.runPythonAsync("await _run(_code)")) ?? null
  } catch (err: any) {
    error = String(err?.message ?? err)
  }
  const ms = Math.round(performance.now() - t0)
  post({ type: "result", id: msg.id, images, stdout, error, ms }, images.map((i) => i.data.buffer))
}
