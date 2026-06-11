// DAAC Festify Culture Works Canada — static site server (zero dependencies).
// Serves ./site on $PORT (Railway provides PORT) bound to 0.0.0.0.
"use strict";
const http = require("http");
const fs = require("fs");
const path = require("path");

const PORT = process.env.PORT || 3000;
const HOST = "0.0.0.0";
const ROOT = path.join(__dirname, "site");

const TYPES = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".webmanifest": "application/manifest+json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".ico": "image/x-icon",
  ".woff2": "font/woff2",
  ".woff": "font/woff",
  ".xml": "application/xml; charset=utf-8",
  ".txt": "text/plain; charset=utf-8",
};

function notFound(res) {
  fs.readFile(path.join(ROOT, "404.html"), (e, data) => {
    if (e) {
      res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
      return res.end("404 Not Found");
    }
    res.writeHead(404, { "Content-Type": TYPES[".html"] });
    res.end(data);
  });
}

function serveFile(filePath, res) {
  fs.readFile(filePath, (err, data) => {
    if (err) return notFound(res);
    const ext = path.extname(filePath).toLowerCase();
    const headers = { "Content-Type": TYPES[ext] || "application/octet-stream" };
    if (ext !== ".html") headers["Cache-Control"] = "public, max-age=86400";
    res.writeHead(200, headers);
    res.end(data);
  });
}

const server = http.createServer((req, res) => {
  let pathname;
  try {
    pathname = decodeURIComponent(new URL(req.url, "http://localhost").pathname);
  } catch (e) {
    return notFound(res);
  }
  if (pathname.endsWith("/")) pathname += "index.html";

  let filePath = path.normalize(path.join(ROOT, pathname));
  if (filePath !== ROOT && !filePath.startsWith(ROOT + path.sep)) {
    res.writeHead(403, { "Content-Type": "text/plain" });
    return res.end("403 Forbidden");
  }

  fs.stat(filePath, (err, stat) => {
    if (!err && stat.isDirectory()) return serveFile(path.join(filePath, "index.html"), res);
    if (!err) return serveFile(filePath, res);
    // clean-URL fallback: /about -> /about.html
    if (!path.extname(filePath)) return serveFile(filePath + ".html", res);
    return notFound(res);
  });
});

server.listen(PORT, HOST, () => {
  console.log("DAAC Festify site listening on http://" + HOST + ":" + PORT);
});
