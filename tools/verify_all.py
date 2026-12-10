#!/usr/bin/env python3
"""선정 영상 전수 oEmbed 검증 (재개 가능). 캐시: .tmp/verify_cache.json"""
import json, pathlib, urllib.parse, urllib.request, urllib.error, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"

sel = json.loads((ROOT / "tools/selection.json").read_text(encoding="utf-8"))
CACHE = ROOT / ".tmp/verify_cache.json"
cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}

durs = {}
for f in ROOT.glob("candidates*.json"):
    for q, vids in json.loads(f.read_text(encoding="utf-8")).items():
        for v in vids:
            durs.setdefault(v["vid"], {"dur": v.get("dur", "")})
old = ROOT.parent.parent / "12월_유아영어영상_데이터.json"
if old.exists():
    d = json.loads(old.read_text(encoding="utf-8"))
    for tab in ("stage1", "stage2", "stage3", "bedtime"):
        for s in d.get(tab, []):
            for v in s.get("videos", []):
                if v.get("vid"):
                    durs.setdefault(v["vid"], {"dur": v.get("dur", "")})


def oembed(vid):
    url = "https://www.youtube.com/oembed?url=" + urllib.parse.quote(f"https://www.youtube.com/watch?v={vid}", safe="") + "&format=json"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:
        return None, {"error": str(e)}


todo = []
for topic, items in sel.items():
    for it in items:
        if it["vid"] not in cache:
            todo.append((topic, it))
print("todo", len(todo), "cached", len(cache), flush=True)

for n, (topic, it) in enumerate(todo, 1):
    vid = it["vid"]
    code, data = oembed(vid)
    cache[vid] = {
        "status": code,
        "real_title": (data or {}).get("title", ""),
        "author": (data or {}).get("author_name", ""),
        "dur": durs.get(vid, {}).get("dur", ""),
    }
    if n % 20 == 0 or code != 200:
        CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{n}/{len(todo)} last={code} {vid}", flush=True)
    time.sleep(0.18)
CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")

ok, bad = [], []
for topic, items in sel.items():
    for it in items:
        c = cache[it["vid"]]
        rec = dict(it, topic=topic, status=c["status"], real_title=c["real_title"],
                   author=c["author"], dur=c["dur"])
        (ok if c["status"] == 200 else bad).append(rec)
print(f"\nOK {len(ok)} / BAD {len(bad)}")
for b in bad:
    print("BAD", b["status"], b["vid"], b["topic"], b["label"], "|", b["real_title"][:40])
(ROOT / "tools/verified.json").write_text(json.dumps({"ok": ok, "bad": bad}, ensure_ascii=False, indent=1), encoding="utf-8")
