// Runs Python (Pyodide) away from the screen, so the app never freezes.
// Messages in:  init, run          Messages out: ready, init_error,
//                                  stdout, stderr, input_request, files, exit
let pyodide = null;
let runner = null;
const CACHE_NAME = "codelab-v3"; // same name as in sw.js

// Offline support that does not depend on the service worker: every file
// Python needs is read from the saved copy first, and saved after a download.
const realFetch = self.fetch.bind(self);
async function cachedFetch(input, init) {
  const url = new URL(typeof input === "string" ? input : input.url, self.location).href;
  try {
    const hit = await caches.match(url);
    if (hit && hit.ok) return hit; // ignore broken or "opaque" copies
  } catch (err) {}
  const response = await realFetch(input, init);
  try {
    if (response.ok) (await caches.open(CACHE_NAME)).put(url, response.clone());
  } catch (err) {}
  return response;
}
self.fetch = cachedFetch;

// Scripts loaded with importScripts() come from the saved copy too.
const scriptBlobs = {};
const realImportScripts = self.importScripts.bind(self);
self.importScripts = (...urls) =>
  realImportScripts(...urls.map((u) => scriptBlobs[new URL(u, self.location).href] || u));

async function preloadScript(url) {
  const response = await cachedFetch(url);
  if (!response.ok) throw new Error("Could not load " + url);
  const code = await response.text();
  scriptBlobs[url] = URL.createObjectURL(new Blob([code], { type: "text/javascript" }));
}
const HOME = "/home/pyodide";
const WORKDIR = HOME + "/files";

// input(): ask the page, then wait (synchronously) for the answer that the
// service worker sends back on "__codelab_stdin__".
function readLine(prompt) {
  const id = Date.now().toString(36) + Math.random().toString(36).slice(2);
  postMessage({ type: "input_request", prompt: String(prompt || ""), id: id });
  try {
    const xhr = new XMLHttpRequest();
    xhr.open("GET", "__codelab_stdin__?id=" + id, false);
    xhr.send(null);
    if (xhr.status !== 200) return null;
    const answer = JSON.parse(xhr.responseText);
    return answer.stop ? null : String(answer.text);
  } catch (err) {
    return null;
  }
}

function pyFiles() {
  const out = {};
  for (const name of pyodide.FS.readdir(WORKDIR)) {
    if (!name.endsWith(".py")) continue;
    const path = WORKDIR + "/" + name;
    if (pyodide.FS.isFile(pyodide.FS.stat(path).mode)) {
      out[name] = pyodide.FS.readFile(path, { encoding: "utf8" });
    }
  }
  return out;
}

async function init(indexURL) {
  await preloadScript(indexURL + "pyodide.js");
  await preloadScript(indexURL + "pyodide.asm.js");
  importScripts(indexURL + "pyodide.js");
  pyodide = await loadPyodide({ indexURL: indexURL });
  // Parts of the standard library that Pyodide ships separately.
  for (const pkg of ["sqlite3", "hashlib"]) {
    try {
      await pyodide.loadPackage(pkg);
    } catch (err) {
      /* not needed in every Pyodide version */
    }
  }
  const source = await (await fetch("python/runner.py")).text();
  pyodide.FS.mkdirTree(WORKDIR);
  pyodide.FS.writeFile(HOME + "/codelab_runner.py", source);
  pyodide.runPython("import sys\nif '" + HOME + "' not in sys.path: sys.path.insert(0, '" + HOME + "')");
  runner = pyodide.pyimport("codelab_runner");
}

function run(msg) {
  // Put the student's files in place, so "import mytools" works.
  for (const name of Object.keys(pyFiles())) pyodide.FS.unlink(WORKDIR + "/" + name);
  const files = msg.files || {};
  for (const name of Object.keys(files)) pyodide.FS.writeFile(WORKDIR + "/" + name, files[name]);
  const before = pyFiles();

  const bridge = {
    stopRequested: false,
    write: (stream, text) => postMessage({ type: String(stream), text: String(text) }),
    readLine: (prompt) => readLine(prompt),
  };

  let json = '{"code": 1}';
  try {
    json = String(runner.run(msg.code, msg.filename, bridge, WORKDIR));
  } catch (err) {
    postMessage({ type: "stderr", text: String(err) + "\n" });
  }

  // Send back .py files that the program created or changed.
  const after = pyFiles();
  const changed = {};
  for (const name of Object.keys(after)) {
    if (after[name] !== before[name]) changed[name] = after[name];
  }
  if (Object.keys(changed).length) postMessage({ type: "files", files: changed });
  postMessage({ type: "exit", json: json });
}

self.onmessage = async (event) => {
  const msg = event.data || {};
  if (msg.type === "init") {
    try {
      await init(msg.indexURL);
      postMessage({ type: "ready" });
    } catch (err) {
      postMessage({ type: "init_error", text: String(err) });
    }
  } else if (msg.type === "run") {
    run(msg);
  }
};
