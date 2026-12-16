#!/usr/bin/env python3
"""Re-check every URL in data/providers.json. python scripts/check_links.py"""
import json, pathlib, urllib.request, concurrent.futures as cf
P = json.loads((pathlib.Path(__file__).resolve().parent.parent / "data/providers.json").read_text())
def check(p):
    try:
        req = urllib.request.Request(p["url"], headers={"User-Agent": "Mozilla/5.0"})
        return p["id"], urllib.request.urlopen(req, timeout=20).status
    except Exception as e:
        return p["id"], str(e)[:60]
bad = [r for r in cf.ThreadPoolExecutor(16).map(check, P) if r[1] != 200]
for r in bad: print("FAIL", *r)
print(f"{len(P) - len(bad)}/{len(P)} OK")
