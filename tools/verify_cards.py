#!/usr/bin/env python3
"""🎴 Card Game 데이터 전수 검사 — 한글 0건 원칙 + 구성 규칙 + index.html 인라인 데이터 확인."""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
HANGUL = re.compile(r"[\uac00-\ud7a3\u3131-\u318e]")
fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


def walk_strings(node, path="$"):
    if isinstance(node, str):
        yield path, node
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from walk_strings(v, f"{path}.{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from walk_strings(v, f"{path}[{i}]")


cards_src = json.loads((ROOT / "tools/cards.json").read_text(encoding="utf-8"))
sets = cards_src["sets"]
verified = json.loads((ROOT / "tools/verified.json").read_text(encoding="utf-8"))
sel = json.loads((ROOT / "tools/selection.json").read_text(encoding="utf-8"))
vids_ok = {r["vid"] for r in verified["ok"]}
story = {r["vid"]: r for r in sel["story"]}

# 1) cards.json 한글 0건
bad = [(p, s) for p, s in walk_strings(cards_src) if HANGUL.search(s)]
check(not bad, f"cards.json 에 한글이 있습니다: {bad[:5]}")

# 2) 세트/카드 구성
total = 0
kinds = {"words": 0, "phrases": 0, "questions": 0}
series_counts = {}
for vid, st in sets.items():
    check(vid in vids_ok, f"verified.json 에 없는 영상: {vid}")
    check(vid in story, f"selection.json story 에 없는 영상: {vid}")
    if vid in story:
        tag = story[vid]["tag"]
        series_counts[tag] = series_counts.get(tag, 0) + 1
    check(bool(st.get("name")) and not HANGUL.search(st["name"]), f"name 규칙 위반: {vid}")
    check(4 <= len(st["words"]) <= 5, f"words 개수(4~5) 위반: {vid} = {len(st['words'])}")
    check(2 <= len(st["phrases"]) <= 3, f"phrases 개수(2~3) 위반: {vid} = {len(st['phrases'])}")
    check(len(st["questions"]) == 2, f"questions 개수(2) 위반: {vid} = {len(st['questions'])}")
    for kind in ("words", "phrases", "questions"):
        kinds[kind] += len(st[kind])
        for c in st[kind]:
            check(bool(c.get("t", "").strip()), f"빈 텍스트: {vid}.{kind}")
            check(bool(c.get("p", "").strip()), f"빈 그림: {vid}.{kind}:{c.get('t')}")
            check(not HANGUL.search(c.get("t", "") + c.get("p", "")), f"한글 발견: {vid}.{kind}:{c}")
        total += len(st[kind])
    for q in st["questions"]:
        check(bool(q.get("a", "").strip()) and not HANGUL.search(q.get("a", "")), f"답(a) 규칙 위반: {vid}:{q}")

check(10 <= len(sets) <= 12, f"세트 수(10~12) 위반: {len(sets)}")
check(len(series_counts) == 1, f"세트가 한 시리즈에 모여야 합니다: {series_counts}")

# 3) 빌드 결과 index.html 안의 인라인 DATA 검사
html = (ROOT / "index.html").read_text(encoding="utf-8")
m = re.search(r"const DATA = (\{.*?\});\n", html, re.S)
check(m is not None, "index.html 에서 DATA 를 못 찾음")
if m:
    data = json.loads(m.group(1).replace("<\\/", "</"))
    dcards = data.get("cards", {})
    check(len(dcards) == len(sets), f"index.html cards 세트 수 불일치: {len(dcards)} vs {len(sets)}")
    check(not HANGUL.search(json.dumps(dcards, ensure_ascii=False)), "index.html DATA.cards 에 한글이 있습니다")
    cm = data.get("cardMeta", {})
    check(cm.get("sets") == len(sets) and cm.get("cards") == total, f"cardMeta 불일치: {cm}")
    for vid in dcards:
        check(vid in {v["vid"] for v in data["videos"]}, f"index.html videos 에 없는 카드 영상: {vid}")
    stats = data["stats"]
    print("index.html stats:", {k: v for k, v in stats.items() if k != "perTopic"})
    print("index.html cardMeta:", cm)

# 4) 카드 모달(#cg) 정적 마크업에 한글 0건 (버튼·힌트 라벨 포함)
i0 = html.find('<div class="cg" id="cg"')
i1 = html.find('<div class="toast"', i0)
cg_markup = html[i0:i1] if i0 >= 0 and i1 > i0 else ""
check(bool(cg_markup), "#cg 모달 마크업을 못 찾음")
cg_text = re.sub(r"<[^>]+>", " ", cg_markup)
cg_hangul = HANGUL.findall(cg_text)
check(not cg_hangul, f"카드 모달 정적 라벨에 한글: {''.join(cg_hangul)[:40]}")

# 5) "en-US" 고정 확인 (소스)
check("u.lang = 'en-US'" in html, "TTS lang = en-US 고정이 없음")
check("voiceschanged" in html, "voiceschanged 처리 없음")

print(f"세트 {len(sets)}개 · 카드 {total}장  (Words {kinds['words']} · Phrases {kinds['phrases']} · Questions {kinds['questions']})")
print("시리즈별 세트:", series_counts)
print("한글 문자 검사: cards.json 0건 · inline DATA 0건 · 카드 모달 라벨 0건")
if fails:
    print("\n❌ FAIL:")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("✅ PASS")
