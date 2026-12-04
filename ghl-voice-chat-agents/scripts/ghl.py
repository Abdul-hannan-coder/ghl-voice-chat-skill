#!/usr/bin/env python3
"""Minimal GHL helper for the ghl-voice-chat-agents skill. Stdlib only.

Credentials come ONLY from the environment: GHL_TOKEN, GHL_LOCATION_ID.
The token is never printed.

  ghl.py [--dry-run] voice-create body.json
  ghl.py [--dry-run] convai-create body.json
  ghl.py [--dry-run] raw METHOD /path [--body file.json] [--version 2021-07-28] [--query k=v ...]
"""
import argparse, json, os, sys, urllib.request, urllib.error, urllib.parse

BASE = "https://services.leadconnectorhq.com"
# Create-agent routes per marketplace docs; verify before use, they change.
ROUTES = {"voice-create": "/voice-ai/agents", "convai-create": "/conversation-ai/agents"}


def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(1)


def call(method, path, body, version, query, dry):
    token = os.environ.get("GHL_TOKEN")
    loc = os.environ.get("GHL_LOCATION_ID")
    if not token:
        die("GHL_TOKEN not set. Export it in your own shell; do not paste it into chat.")
    if isinstance(body, dict) and loc and path in ROUTES.values():
        body.setdefault("locationId", loc)
    url = BASE + path
    if query:
        url += "?" + urllib.parse.urlencode(query)
    if dry:
        print(f"[dry-run] {method} {url}\nVersion: {version}")
        if body is not None:
            print(json.dumps(body, indent=2))
        return
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {token}", "Version": version,
        "Accept": "application/json", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(r.status); print(r.read().decode())
    except urllib.error.HTTPError as e:
        print(e.code, file=sys.stderr); print(e.read().decode(), file=sys.stderr); sys.exit(2)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--dry-run", action="store_true")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ROUTES:
        s = sub.add_parser(name); s.add_argument("file")
    r = sub.add_parser("raw")
    r.add_argument("method"); r.add_argument("path")
    r.add_argument("--body"); r.add_argument("--version", default="2021-07-28")
    r.add_argument("--query", nargs="*", default=[])
    a = p.parse_args()
    if a.cmd in ROUTES:
        body = json.load(open(a.file))
        call("POST", ROUTES[a.cmd], body, "v3", None, a.dry_run)
    else:
        body = json.load(open(a.body)) if a.body else None
        q = dict(kv.split("=", 1) for kv in a.query)
        call(a.method.upper(), a.path, body, a.version, q, a.dry_run)


if __name__ == "__main__":
    main()
