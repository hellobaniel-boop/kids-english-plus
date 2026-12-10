#!/usr/bin/env python3
"""선정 영상 전수 oEmbed 검증 + 길이(수집 데이터) 병합."""
import json, pathlib, urllib.parse, urllib.request, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"

sel = json.loads((ROOT / "tools/selection.json").read_text(encoding="utf-8"))

# 수집해 둔 후보 파일들에서 길이·채널명 모으기
durs = {}
for f in ROOT.glob("candidates*.json"):
    for q, vids in json.loads(f.read_text(encoding="utf-8")).items():
        for v in vids:
            durs.setdefault(v["vid"], {"dur": v.get("dur", ""), "channel": v.get("channel", ""), "title": v.get("title", "")})

# 기존 유아 앱 데이터(이미 검증된 편)의 길이
old = ROOT.parent.parent / "12월_유아영어영상_데이터.json"
if old.exists():
    d = json.loads(old.read_text(encoding="utf-8"))
    for tab in ("stage1", "stage2", "stage3", "bedtime"):
        for s in d.get(tab, []):
            for v in s.get("videos", []):
                if v.get("vid"):
                    durs.setdefault(v["vid"], {"dur": v.get("dur", ""), "channel": s.get("name", ""), "title": v.get("title", "")})
    for v in d["ort"]["videos"]:
        if v.get("vid"):
            durs.setdefault(v["vid"], {"dur": v.get("dur", ""), "channel": "Oxford Owl", "title": v.get("title", "")})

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

ok, bad = [], []
for topic, items in sel.items():
    for it in items:
        vid = it["vid"]
        code, data = oembed(vid)
        rec = dict(it, topic=topic, status=code,
                   real_title=(data or {}).get("title", ""),
                   author=(data or {}).get("author_name", ""),
                   dur=durs.get(vid, {}).get("dur", ""))
        if code == 200:
            ok.append(rec)
        else:
            bad.append(rec)
        print(f'{code} {topic:8s} {vid} | {(rec["author"] or "-")[:26]:26s} | {rec["dur"]:6s} | {rec["real_title"][:60]}', flush=True)
        time.sleep(0.25)

print(f"\nOK {len(ok)} / BAD {len(bad)}")
(ROOT / "tools/verified.json").write_text(json.dumps({"ok": ok, "bad": bad}, ensure_ascii=False, indent=1), encoding="utf-8")
