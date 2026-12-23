// Connects the Flutter app (lib/services/web_python.dart) to Python.
// window.codelabPython = { setListener, run, sendInput, stop }
(function () {
  // Pyodide = Python compiled for the browser. Downloaded once, then kept
  // offline by sw.js. To host it yourself, put its files in web/pyodide/
  // and change this line to "pyodide/".
  const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.29.3/full/";

  let listener = null;
  let worker = null;
  let ready = null; // Promise: resolves to null (ok) or an error text
  let pendingInputId = null;
  let running = false;

  function emit(obj) {
    if (listener) listener(JSON.stringify(obj));
  }

  // ---- service worker (offline + input) --------------------------------
  function serviceWorkerReady() {
    if (!("serviceWorker" in navigator)) return Promise.resolve(false);
    if (navigator.serviceWorker.controller) return Promise.resolve(true);
    return new Promise((resolve) => {
      const done = () => resolve(!!navigator.serviceWorker.controller);
      navigator.serviceWorker.addEventListener("controllerchange", done, { once: true });
      setTimeout(done, 6000);
    });
  }

  if ("serviceWorker" in navigator) {
    navigator.serviceWorker.register("sw.js").catch((err) => console.warn("SW:", err));
    // Tell the student once the app is saved for offline use.
    navigator.serviceWorker.addEventListener("message", (e) => {
      if (e.data && e.data.type === "offline_ready") showBanner("Ready to work offline \u2713");
    });
  }

  function showBanner(text) {
    const el = document.createElement("div");
    el.textContent = text;
    el.style.cssText =
      "position:fixed;left:50%;bottom:calc(24px + env(safe-area-inset-bottom));transform:translateX(-50%);" +
      "z-index:9999;background:#12301F;color:#4ADE80;border:1px solid #4ADE80;border-radius:999px;" +
      "padding:10px 18px;font:600 14px -apple-system,system-ui,sans-serif;pointer-events:none";
    document.body.appendChild(el);
    setTimeout(() => el.remove(), 4000);
  }

  // ---- Python worker ----------------------------------------------------
  function startWorker(clean) {
    ready = serviceWorkerReady().then(
      () =>
        new Promise((resolve) => {
          worker = new Worker("python_worker.js");
          worker.onmessage = (e) => {
            const m = e.data || {};
            if (m.type === "ready") return resolve(null);
            if (m.type === "init_error") {
              // First failure: forget the saved engine and try once more from the internet.
              if (!clean) {
                worker.terminate();
                return resolve(startWorker(true));
              }
              return resolve(m.text || "Python could not start");
            }
            if (m.type === "input_request") pendingInputId = m.id;
            if (m.type === "exit") running = false;
            emit(m);
          };
          worker.onerror = (e) => {
            e.preventDefault && e.preventDefault();
            resolve((e && e.message) || "the Python worker could not start (" + (e && e.filename ? e.filename : "unknown file") + ")");
          };
          worker.postMessage({ type: "init", indexURL: PYODIDE_URL, clean: !!clean });
        })
    );
    return ready;
  }

  function sendToServiceWorker(message) {
    const sw = navigator.serviceWorker && navigator.serviceWorker.controller;
    if (sw) sw.postMessage(message);
  }

  window.codelabPython = {
    setListener(fn) {
      listener = fn;
    },

    async run(code, filename, filesJson) {
      if (!ready) startWorker();
      let firstTime = false;
      const timer = setTimeout(() => {
        firstTime = true;
        emit({ type: "info", text: "Loading Python... (first time only, needs internet)\n" });
      }, 400);
      const error = await ready;
      clearTimeout(timer);
      if (firstTime) emit({ type: "info", text: "Python is ready.\n\n" });
      if (error) {
        emit({ type: "stderr", text: "Python could not start: " + error + "\n" });
        emit({ type: "exit", json: '{"code": 1}' });
        ready = null; // try again next time
        return;
      }
      running = true;
      worker.postMessage({ type: "run", code: code, filename: filename, files: JSON.parse(filesJson || "{}") });
    },

    sendInput(text) {
      if (!pendingInputId) return;
      sendToServiceWorker({ type: "stdin", id: pendingInputId, text: text });
      pendingInputId = null;
    },

    stop() {
      if (pendingInputId) {
        sendToServiceWorker({ type: "stdin", id: pendingInputId, stop: true });
        pendingInputId = null;
      }
      if (worker) worker.terminate();
      worker = null;
      if (running) {
        running = false;
        emit({ type: "stderr", text: "\n[Program stopped]\n" });
        emit({ type: "exit", json: '{"code": 130, "stopped": true}' });
      }
      startWorker(); // a fresh Python for the next run
    },
  };

  // Start Python in the background, so the first Run is fast.
  window.addEventListener("load", () => setTimeout(() => { if (!ready) startWorker(); }, 3000));
})();
