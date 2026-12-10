#!/usr/bin/env python3
"""영어영상_리스트.md 생성 (파닉스 6단계·스토리 시리즈 묶음)"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
V = json.loads((ROOT / "tools/verified.json").read_text(encoding="utf-8"))["ok"]
sel = json.loads((ROOT / "tools/selection.json").read_text(encoding="utf-8"))
META = {r["vid"]: r for r in V}

TOPICS = [("phonics", "🔤 파닉스"), ("math", "🔢 수개념"), ("science", "🔬 과학실험"),
          ("story", "📖 스토리"), ("readers", "📚 리더스")]


def mins(d):
    try:
        p = [int(x) for x in d.split(":")]
    except Exception:
        return 0
    return p[0] * 60 + p[1] if len(p) == 2 else (p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else 0)


total = sum(len(v) for v in sel.values())
minutes = round(sum(mins(META[r["vid"]]["dur"]) for rows in sel.values() for r in rows) / 60)
out = [f"# 6세~초등 5대 주제 영어영상 리스트 (투아이)", "",
       f"- 영상 **{total}편** · 5개 주제 · 총 {minutes}분",
       "- 확인일 2026-12-10 · 모든 영상 유튜브 oEmbed HTTP 200(임베드 허용) 검증 완료",
       "- 앱: `https://hellobaniel-boop.github.io/kids-english-plus/`", ""]

for tid, title in TOPICS:
    rows = sel[tid]
    if tid == "phonics":
        rows = sorted(rows, key=lambda r: (r["tag"], r.get("seq", 0)))
    out.append(f"## {title} ({len(rows)}편)")
    cur = None
    n = 0
    for r in rows:
        if r["tag"] != cur:
            cur = r["tag"]
            cnt = sum(1 for x in rows if x["tag"] == cur)
            label = cur if tid != "phonics" else cur
            out.append("")
            out.append(f"### {label} · {cnt}편")
            out.append("| # | 앱에 보이는 제목 | 채널 | 길이 | 링크 |")
            out.append("|---|---|---|---|---|")
            n = 0
        n += 1
        m = META[r["vid"]]
        real = r["label"].replace("|", "/")
        out.append(f"| {n} | {real} | {m['author']} | {m['dur'] or '-'} | https://youtu.be/{r['vid']} |")
    out.append("")

(ROOT / "영어영상_리스트.md").write_text("\n".join(out), encoding="utf-8")
print("wrote list", total, minutes)
