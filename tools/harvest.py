#!/usr/bin/env python3
"""YouTube 검색 결과에서 후보 영상(videoId·제목·채널·길이·조회수) 수집."""
import json, re, sys, urllib.parse, urllib.request, pathlib, time

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"

def get(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept-Language": "en-US,en;q=0.9",
    })
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode("utf-8", "replace")

def yt_initial_data(html):
    i = html.find("var ytInitialData = ")
    if i < 0:
        i = html.find('window["ytInitialData"] = ')
        if i < 0:
            return None
        i = html.find("{", i)
    else:
        i = html.find("{", i)
    dec = json.JSONDecoder()
    obj, _ = dec.raw_decode(html[i:])
    return obj

def walk(node, out):
    if isinstance(node, dict):
        if "videoRenderer" in node:
            out.append(node["videoRenderer"])
        for v in node.values():
            walk(v, out)
    elif isinstance(node, list):
        for v in node:
            walk(v, out)

def txt(obj):
    if not obj:
        return ""
    if "simpleText" in obj:
        return obj["simpleText"]
    if "runs" in obj:
        return "".join(r.get("text", "") for r in obj["runs"])
    return ""

def search(q):
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(q) + "&hl=en&gl=US"
    data = yt_initial_data(get(url))
    vids = []
    walk(data, vids)
    res = []
    for v in vids:
        vid = v.get("videoId")
        if not vid:
            continue
        res.append({
            "vid": vid,
            "title": txt(v.get("title")),
            "channel": txt(v.get("ownerText")) or txt(v.get("longBylineText")),
            "dur": txt(v.get("lengthText")),
            "views": txt(v.get("viewCountText")),
            "age": txt(v.get("publishedTimeText")),
            "q": q,
        })
    return res

if __name__ == "__main__":
    queries = json.loads(sys.argv[1])
    out = pathlib.Path(sys.argv[2])
    allres = {}
    for q in queries:
        try:
            r = search(q)
        except Exception as e:
            print("ERR", q, e, flush=True)
            r = []
        print(f"{len(r):3d}  {q}", flush=True)
        allres[q] = r
        time.sleep(0.6)
    out.write_text(json.dumps(allres, ensure_ascii=False, indent=1), encoding="utf-8")
