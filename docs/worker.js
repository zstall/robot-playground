// Runs Python (Pyodide) in the background, so the page never freezes.
// If the kid's code loops forever, the page throws this worker away and starts a new one.
// (This is a "module" worker: the page starts it with {type: "module"}.)

const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/";

const ready = (async () => {
  const { loadPyodide } = await import(PYODIDE + "pyodide.mjs");
  const pyodide = await loadPyodide({ indexURL: PYODIDE });
  const source = await (await fetch("robot_commands.py", { cache: "no-cache" })).text();
  const robot = pyodide.globals.get("dict")();
  pyodide.runPython(source, { globals: robot });
  return robot.get("run_kid_code");
})();

ready.then(
  () => postMessage({ type: "ready" }),
  err => postMessage({ type: "failed", message: String(err) }),
);

onmessage = async ({ data }) => {
  const runKidCode = await ready;
  postMessage({ type: "result", result: JSON.parse(runKidCode(data.code)) });
};
