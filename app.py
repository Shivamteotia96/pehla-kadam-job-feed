"""Minimal standard-library HTTP API for the job feed.

Run from the repository root with: python app.py
"""
import json
import os
from pathlib import Path
from urllib.parse import parse_qs, urlparse
from wsgiref.simple_server import make_server

from jobfeed.feed import load, search

JOBS_PATH = Path(__file__).parent / "data" / "jobs.json"
JOBS = load(JOBS_PATH)


def application(environ, start_response):
    request = urlparse(environ.get("PATH_INFO", "/"))
    if environ.get("REQUEST_METHOD") != "GET" or request.path != "/jobs":
        body = json.dumps({"error": "Not found"}).encode("utf-8")
        start_response("404 Not Found", [("Content-Type", "application/json"), ("Content-Length", str(len(body)))])
        return [body]

    params = parse_qs(environ.get("QUERY_STRING", ""))
    city = params.get("city", [None])[0]
    query = params.get("q", [None])[0]
    fresher_only = params.get("fresher_only", ["true"])[0].casefold() not in {"0", "false", "no"}
    results = search(JOBS, city=city, role_contains=query, fresher_only=fresher_only)
    body = json.dumps(results, ensure_ascii=False).encode("utf-8")
    start_response("200 OK", [("Content-Type", "application/json; charset=utf-8"), ("Content-Length", str(len(body)))])
    return [body]

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"Serving job feed on port {port}")
    with make_server("0.0.0.0", port, application) as server:
        server.serve_forever()

