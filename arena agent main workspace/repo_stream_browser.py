#!/usr/bin/env python3
"""Read-only, on-demand GitHub repository browser. No clone or disk cache."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs, quote, urlencode
from urllib.request import Request, urlopen
import json, mimetypes, os, html

OWNER = "MIKEAA2020"
REPO = "metabolic-curvature-measure"

def resolve_commit():
    # Pin explicitly with REPO_COMMIT when a reproducible historical view is needed;
    # otherwise stream the current main branch without cloning it.
    pinned = os.environ.get("REPO_COMMIT")
    if pinned:
        return pinned
    req = Request(f"https://api.github.com/repos/{OWNER}/{REPO}/branches/main",
                  headers={"User-Agent": "read-only-repo-stream-browser"})
    with urlopen(req, timeout=20) as r:
        return json.loads(r.read())["commit"]["sha"]

COMMIT = resolve_commit()
TREE_URL = f"https://api.github.com/repos/{OWNER}/{REPO}/git/trees/{COMMIT}?recursive=1"
RAW_BASE = f"https://raw.githubusercontent.com/{OWNER}/{REPO}/{COMMIT}/"
# Stay below GitHub's 100 MB per-blob ceiling; response is streamed in chunks, never cached to disk.
MAX_FILE = 95_000_000
_tree = None

def get_tree():
    global _tree
    if _tree is None:
        req = Request(TREE_URL, headers={"User-Agent": "read-only-repo-stream-browser"})
        with urlopen(req, timeout=20) as r:
            data = json.loads(r.read())
        _tree = {x["path"]: x for x in data.get("tree", []) if x.get("type") == "blob"}
    return _tree

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        p = urlparse(self.path)
        q = parse_qs(p.query)
        try:
            files = get_tree()
            if p.path == "/file":
                self.serve_file(q.get("path", [""])[0], files)
            elif p.path in ("/", "/tree"):
                self.serve_index(q.get("q", [""])[0], files)
            else:
                self.send_error(404)
        except Exception as e:
            body = ("Repository fetch failed: " + str(e)).encode()
            self.send_response(502); self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)

    def serve_index(self, query, files):
        query = query.strip()[:200]
        matches = sorted(k for k in files if query.lower() in k.lower()) if query else sorted(files)
        shown = matches[:400]
        entries = "".join(f'<li><a href="/file?{urlencode({"path": path})}">{html.escape(path)}</a> <small>{files[path].get("size", 0):,} B</small></li>' for path in shown)
        page = f'''<!doctype html><meta charset="utf-8"><title>Read-only repository browser</title>
<style>body{{font:16px system-ui;max-width:1000px;margin:2rem auto;padding:0 1rem;color:#182230}}h1{{font-size:1.5rem}}input{{font:inherit;padding:.5rem;width:min(70%,32rem)}}button{{font:inherit;padding:.5rem}}li{{margin:.35rem 0;overflow-wrap:anywhere}}small{{color:#667085}}.note{{background:#eef5ff;padding:.8rem;border-radius:.5rem}}</style>
<h1>Read-only GitHub stream browser</h1><p class="note">Pinned to {COMMIT}. Files are fetched only when opened; nothing is cloned or cached on disk. Read-only; no token required.</p>
<form><input name="q" value="{html.escape(query, quote=True)}" placeholder="Filter repository paths"><button>Search</button></form>
<p>{len(matches):,} matches; showing {len(shown):,}. Files stream in chunks up to 95 MB; no local disk cache.</p><ul>{entries}</ul>'''.encode()
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page))); self.end_headers(); self.wfile.write(page)

    def serve_file(self, path, files):
        if not path or path not in files:
            self.send_error(404, "Path is not a file in the pinned repository tree"); return
        url = RAW_BASE + quote(path, safe="/")
        req = Request(url, headers={"User-Agent": "read-only-repo-stream-browser"})
        with urlopen(req, timeout=30) as r:
            n = r.headers.get("Content-Length")
            if n and int(n) > MAX_FILE:
                self.send_error(413, "File exceeds the 10 MiB streaming limit"); return
            ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
            self.send_response(200); self.send_header("Content-Type", ctype + ("; charset=utf-8" if ctype.startswith("text/") else ""))
            self.send_header("Content-Disposition", "inline; filename*=UTF-8''" + quote(path.rsplit("/",1)[-1]))
            if n: self.send_header("Content-Length", n)
            self.end_headers()
            total = 0
            while True:
                chunk = r.read(64 * 1024)
                if not chunk: break
                total += len(chunk)
                if total > MAX_FILE: break
                self.wfile.write(chunk)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"Serving {OWNER}/{REPO} at pinned commit {COMMIT}; on-demand, read-only, no disk cache")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
