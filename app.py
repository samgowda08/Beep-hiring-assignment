"""GET /jobs?city=Pune&q=analyst -> JSON list, newest first. Standard library only.
Run: python app.py  (PORT env var, default 8000)."""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from jobfeed.feed import load, search

JOBS = load(Path(__file__).parent / "data" / "jobs.json")

def handle(path):
    """Return (status, body) for a request path. Kept separate so it is easy to test."""
    url = urlsplit(path)
    if url.path.rstrip("/") not in ("/jobs", ""):
        return 404, {"error": "not found, try /jobs?city=Pune&q=analyst"}
    if url.path.rstrip("/") == "":
        return 200, {"endpoints": ["/jobs?city=Pune&q=analyst&fresher=true"]}
    qs = {k: v[0] for k, v in parse_qs(url.query).items()}
    fresher = qs.get("fresher", "true").lower() not in ("false", "0", "no")
    results = search(JOBS, city=qs.get("city"), role_contains=qs.get("q"), fresher_only=fresher)
    return 200, results

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, body = handle(self.path)
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"Serving on :{port}")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
