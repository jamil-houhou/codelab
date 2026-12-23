// CodeLab service worker
//  1) Offline: on the FIRST open, downloads and keeps the whole app, every
//     lesson and the Python engine, so the next opens work without internet.
//  2) input(): carries what the student types to the Python worker,
//     which waits for it with a synchronous request to "__codelab_stdin__".

const CACHE = "codelab-v3";
const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.29.3/full/";

// The app's own files (names that do not exist in a build are skipped).
const CORE = [
  "./", "index.html", "flutter_bootstrap.js", "flutter.js", "main.dart.js",
  "manifest.json", "version.json", "favicon.png",
  "icons/Icon-192.png", "icons/Icon-512.png", "icons/apple-touch-icon.png",
  "python_bridge.js", "python_worker.js", "python/runner.py",
  "assets/AssetManifest.bin", "assets/AssetManifest.bin.json", "assets/AssetManifest.json",
  "assets/FontManifest.json", "assets/NOTICES",
  "assets/shaders/ink_sparkle.frag", "assets/shaders/stretch_effect.frag",
  "assets/assets/lessons/lessons.json",
  "canvaskit/canvaskit.js", "canvaskit/canvaskit.wasm",
  "canvaskit/chromium/canvaskit.js", "canvaskit/chromium/canvaskit.wasm",
];
const PYODIDE_CORE = ["pyodide.js", "pyodide.asm.js", "pyodide.asm.wasm", "python_stdlib.zip", "pyodide-lock.json"];
const PYODIDE_PACKAGES = ["sqlite3", "hashlib"];

// Answers for input() waiting in the Python worker: id -> resolve(Response)
const waiting = new Map();
// Input that arrived before the worker's request (rare): id -> payload
const early = new Map();

function stdinResponse(payload) {
  return new Response(JSON.stringify(payload), {
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
  });
}

async function save(cache, url, crossOrigin) {
  try {
    const response = await fetch(url, crossOrigin ? { mode: "cors" } : { cache: "reload" });
    if (response.ok) await cache.put(url, response.clone());
    return response.ok ? response : null;
  } catch (err) {
    return null;
  }
}

// Downloads everything the app needs offline.
async function precache() {
  const cache = await caches.open(CACHE);
  const base = new URL("./", self.location).href;
  await Promise.all(CORE.map((f) => save(cache, base + f, false)));

  // Fonts listed by Flutter
  try {
    const fonts = await (await cache.match(base + "assets/FontManifest.json")).json();
    const files = [];
    for (const family of fonts) for (const f of family.fonts) files.push(base + "assets/" + f.asset);
    await Promise.all(files.map((u) => save(cache, encodeURI(u), false)));
  } catch (err) {}

  // Every lesson example
  try {
    const index = await (await cache.match(base + "assets/assets/lessons/lessons.json")).json();
    const files = [];
    for (const level of index.levels)
      for (const chapter of level.chapters)
        for (const ex of chapter.examples) files.push(base + "assets/assets/lessons/" + ex.file);
    for (let i = 0; i < files.length; i += 10) {
      await Promise.all(files.slice(i, i + 10).map((u) => save(cache, u, false)));
    }
  } catch (err) {}

  // The Python engine and the extra packages it loads
  await Promise.all(PYODIDE_CORE.map((f) => save(cache, PYODIDE + f, true)));
  try {
    const lock = await (await cache.match(PYODIDE + "pyodide-lock.json")).json();
    const names = new Set();
    const add = (n) => {
      const p = lock.packages[n];
      if (!p || names.has(n)) return;
      names.add(n);
      (p.depends || []).forEach(add);
    };
    PYODIDE_PACKAGES.forEach(add);
    await Promise.all([...names].map((n) => save(cache, PYODIDE + lock.packages[n].file_name, true)));
  } catch (err) {}
}

self.addEventListener("install", (event) => {
  self.skipWaiting();
  event.waitUntil(precache());
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
      .then(() => self.clients.matchAll({ includeUncontrolled: true }))
      .then((clients) => clients.forEach((c) => c.postMessage({ type: "offline_ready" })))
  );
});

self.addEventListener("message", (event) => {
  const m = event.data || {};
  if (m.type !== "stdin") return;
  const payload = { text: m.text || "", stop: !!m.stop };
  const resolve = waiting.get(m.id);
  if (resolve) {
    waiting.delete(m.id);
    resolve(stdinResponse(payload));
  } else {
    early.set(m.id, payload);
  }
});

self.addEventListener("fetch", (event) => {
  const request = event.request;
  const url = new URL(request.url);

  // input() channel
  if (url.pathname.endsWith("/__codelab_stdin__")) {
    const id = url.searchParams.get("id");
    if (early.has(id)) {
      const payload = early.get(id);
      early.delete(id);
      event.respondWith(stdinResponse(payload));
    } else {
      event.respondWith(new Promise((resolve) => waiting.set(id, resolve)));
    }
    return;
  }

  if (request.method !== "GET" || !url.protocol.startsWith("http")) return;

  if (url.origin === self.location.origin) {
    // The app's own files: try the network first (to get updates), with a
    // short wait so a weak signal does not hang the app; else the saved copy.
    event.respondWith(
      (async () => {
        const offline = async () => {
          const cached = await caches.match(request, { ignoreSearch: true });
          if (cached) return cached;
          if (request.mode === "navigate") {
            return (await caches.match("./")) || (await caches.match("index.html")) || Response.error();
          }
          return Response.error();
        };
        const network = fetch(request).then((response) => {
          if (response.ok) {
            const copy = response.clone();
            caches.open(CACHE).then((c) => c.put(request, copy));
          }
          return response;
        });
        network.catch(() => {});
        const SLOW = Symbol("slow");
        try {
          const first = await Promise.race([
            network,
            new Promise((resolve) => setTimeout(() => resolve(SLOW), 4000)),
          ]);
          if (first !== SLOW) return first;
          // Weak signal: use the saved copy if there is one, else keep waiting.
          const cached = await caches.match(request, { ignoreSearch: true });
          return cached || (await network);
        } catch (err) {
          return offline();
        }
      })()
    );
  } else {
    // Python engine from the CDN: never changes, so use the saved copy first.
    // Only complete copies are used or saved (never "opaque" ones).
    event.respondWith(
      caches.match(request).then(
        (cached) =>
          (cached && cached.ok ? cached : null) ||
          fetch(request).then((response) => {
            if (response.ok) {
              const copy = response.clone();
              caches.open(CACHE).then((c) => c.put(request, copy));
            }
            return response;
          })
      )
    );
  }
});
