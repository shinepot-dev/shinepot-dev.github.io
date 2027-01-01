#!/usr/bin/env python3
"""Apps in apps.json with an "appId" but no "store" are coming soon. If the App Store now lists one,
give it its "store" link, so build.py shows it under "Out now". Prints the names it moved."""
import json, os, time, urllib.request
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def listed(app_id):
    for country in ("us", "kr"):
        url = f"https://itunes.apple.com/lookup?id={app_id}&country={country}&t={int(time.time())}"
        for attempt in range(4):
            try:
                with urllib.request.urlopen(url, timeout=20) as r:
                    found = json.load(r)["resultCount"]
                break
            except Exception:
                if attempt == 3: raise  # the run fails and GitHub emails the owner
                time.sleep(3 * 2 ** attempt)
        if found: return True
    return False

text = open("apps.json", encoding="utf-8").read()
moved = []
for a in [a for group in json.loads(text).values() for a in group]:
    if a.get("store") or not a.get("appId") or not listed(a["appId"]): continue
    key = f'"slug": "{a["slug"]}", '
    assert text.count(key) == 1, key
    store = json.dumps({"App Store": f'https://apps.apple.com/app/id{a["appId"]}'})
    text = text.replace(key, f'{key}"store": {store}, ')
    moved.append(a["name"]["en"])
if moved:
    json.loads(text)
    open("apps.json", "w", encoding="utf-8").write(text)
print(", ".join(moved))
