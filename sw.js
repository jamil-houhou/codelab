// CodeLab service worker
//  1) Offline: keeps every file the app has loaded (app, lessons, Python).
//  2) input(): carries what the student types to the Python worker,
//     which waits for it with a synchronous request to "__codelab_stdin__".

const CACHE = "codelab-v1";

// Answers for input() waiting in the Python worker: id -> resolve(Response)
const waiting = new Map();
// Input that arrived before the worker's request (rare): id -> payload
const early = new Map();

function stdinResponse(payload) {
  return new Response(JSON.stringify(payload), {
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
  });
}

self.addEventListener("install", () => self.skipWaiting());

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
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
    // The app's own files: try the network first (to get updates),
    // fall back to the saved copy when offline.
    event.respondWith(
      fetch(request)
        .then((response) => {
          if (response.ok) {
            const copy = response.clone();
            caches.open(CACHE).then((c) => c.put(request, copy));
          }
          return response;
        })
        .catch(() => caches.match(request, { ignoreSearch: true }).then((r) => r || Response.error()))
    );
  } else {
    // Python engine from the CDN: never changes, so use the saved copy first.
    event.respondWith(
      caches.match(request).then(
        (cached) =>
          cached ||
          fetch(request).then((response) => {
            if (response.ok || response.type === "opaque") {
              const copy = response.clone();
              caches.open(CACHE).then((c) => c.put(request, copy));
            }
            return response;
          })
      )
    );
  }
});
