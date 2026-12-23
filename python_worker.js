// Runs Python (Pyodide) away from the screen, so the app never freezes.
// Messages in:  init, run          Messages out: ready, init_error,
//                                  stdout, stderr, input_request, files, exit
let pyodide = null;
let runner = null;
const CACHE_NAME = "codelab-v3"; // same name as in sw.js

// Offline support that does not depend on the service worker: every file
// Python needs is read from the saved copy first, and saved after a download.
const realFetch = self.fetch.bind(self);
let useSavedCopies = true; // turned off for a clean retry after a failed start
async function cachedFetch(input, init) {
  const isGet = !(init && init.method && init.method.toUpperCase() !== "GET");
  if (!useSavedCopies || !isGet) return realFetch(input, init);
  const raw = typeof input === "string" ? input : input instanceof URL ? input.href : input.url;
  const url = new URL(raw, self.location).href;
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

// Readable text for any error, whatever its kind.
function errorText(err) {
  if (!err) return "unknown error";
  if (typeof err === "string") return err;
  if (err.message) return err.message;
  try {
    return JSON.stringify(err);
  } catch (e) {
    return String(err);
  }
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

// Messages Python prints while it starts, shown if the start fails.
const startLog = [];

async function forgetSavedEngine(indexURL) {
  try {
    for (const name of await caches.keys()) {
      const cache = await caches.open(name);
      for (const req of await cache.keys()) {
        if (req.url.startsWith(indexURL)) await cache.delete(req);
      }
    }
  } catch (err) {}
}

async function init(indexURL, clean) {
  if (clean) {
    useSavedCopies = false;
    await forgetSavedEngine(indexURL);
  }
  importScripts(indexURL + "pyodide.js");
  pyodide = await loadPyodide({
    indexURL: indexURL,
    stdout: (t) => startLog.push(t),
    stderr: (t) => startLog.push(t),
  });
  useSavedCopies = true;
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
      await init(msg.indexURL, !!msg.clean);
      postMessage({ type: "ready" });
    } catch (err) {
      const details = startLog.slice(-6).join("\n");
      postMessage({ type: "init_error", text: errorText(err) + (details ? "\n" + details : "") });
    }
  } else if (msg.type === "run") {
    run(msg);
  }
};
