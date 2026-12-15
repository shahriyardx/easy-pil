// Run every playground snippet in Pyodide (Node.js) with the built wheel.
import { readFileSync, readdirSync } from "node:fs"
import { loadPyodide } from "pyodide"

const here = new URL("../", import.meta.url)
const read = (p) => readFileSync(new URL(p, here))
const manifest = JSON.parse(read("public/wheels/manifest.json"))
const setup = read(".vitepress/theme/playground/setup.py").toString()
const snippetDir = new URL(".vitepress/theme/playground/snippets/", here)

const py = await loadPyodide()
await py.loadPackage(["micropip", "pillow", "numpy"])
py.FS.mkdirTree("/samples")
for (const name of ["avatar.png", "photo.png"]) {
  py.FS.writeFile(`/samples/${name}`, read(`public/samples/${name}`))
}
py.FS.writeFile(`/tmp/${manifest.wheel}`, read(`public/wheels/${manifest.wheel}`))
const shown = []
py.registerJsModule("_playground", {
  show: (mime, data) => shown.push({ mime, size: data.length }),
})
await py.runPythonAsync(`
import micropip
await micropip.install(["typing-extensions", "requests", "aiohttp", "emoji>=2.15", "graphemeu>=0.11"])
await micropip.install("emfs:/tmp/${manifest.wheel}", deps=False)
`)
py.runPython(setup)

let failed = 0
const cases = readdirSync(snippetDir)
  .filter((f) => f.endsWith(".py"))
  .map((f) => [f, readFileSync(new URL(f, snippetDir), "utf8"), true])
cases.push(["error snippet", "undefined_name", false])
for (const [name, code, expectImage] of cases) {
  shown.length = 0
  let error = null
  try {
    py.globals.set("_code", code)
    error = (await py.runPythonAsync("await _run(_code)")) ?? null
  } catch (e) {
    error = `uncaught: ${String(e.message ?? e)}`
  }
  const cleanError =
    Boolean(error?.includes("NameError")) &&
    Boolean(error?.includes('File "<playground>", line 1')) &&
    !error.includes("_pyodide") &&
    !error.includes("uncaught")
  const ok = expectImage ? error === null && shown.length > 0 : cleanError
  const detail = error && expectImage ? ` ${error}` : ""
  console.log(`${ok ? "ok  " : "FAIL"} ${name} images=${shown.length}${detail}`)
  if (!ok) failed++
}
process.exit(failed ? 1 : 0)
