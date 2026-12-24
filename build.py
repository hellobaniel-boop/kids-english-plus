#!/usr/bin/env python3
"""6세~초등 5대 주제 영어영상 웹앱 빌드: tools/selection.json(순서) + tools/verified.json(검증 메타) → index.html"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent if False else pathlib.Path(__file__).resolve().parent
V = json.loads((ROOT / "tools/verified.json").read_text(encoding="utf-8"))
sel = json.loads((ROOT / "tools/selection.json").read_text(encoding="utf-8"))
META = {r["vid"]: r for r in V["ok"]}

TOPICS = [
    {"id": "phonics", "emoji": "🔤", "name": "파닉스", "en": "Phonics",
     "line": "글자와 소리를 잇고, 처음 단어를 스스로 읽어요",
     "guide": "STEP 1 음가 → 2 단모음·CVC → 3 블렌딩 → 4 매직E·장모음 → 5 이중자음·모음 → 6 사이트워드 순서로 쭉 따라가면 파닉스가 한 바퀴 완성돼요. 하루 1편이면 충분해요.",
     "color": "#DE7A52", "soft": "#FBE9E1"},
    {"id": "math", "emoji": "🔢", "name": "수개념", "en": "Math",
     "line": "수 세기부터 덧셈·곱셈·분수·도형까지",
     "guide": "개념 영상(스크래치 가든·Homeschool Pop)으로 원리를 잡고, 넘버블럭스로 눈에 익히면 잘 붙어요.",
     "color": "#4F7FC4", "soft": "#E5EEF9"},
    {"id": "science", "emoji": "🔬", "name": "과학실험", "en": "Science",
     "line": "'왜?' 질문에 답하는 실험·우주·자연",
     "guide": "에밀리 원더랩·마크로버(CrunchLabs)로 집에서 바로 해 보는 실험부터, Learn Bright·FreeSchool로 개념을 넓혀요. 불·칼은 꼭 어른과 함께!",
     "color": "#4E9377", "soft": "#E3F1EA"},
    {"id": "story", "emoji": "📖", "name": "스토리", "en": "Story",
     "line": "페파피그·블루이·개비부터 그림책 낭독까지 시리즈별로",
     "guide": "아이가 좋아하는 시리즈 칩을 골라 이어 보게 해 주세요. 잠자리 전에는 리틀베어·퍼핀락이 좋아요.",
     "color": "#A971B3", "soft": "#F3E8F5"},
    {"id": "readers", "emoji": "📚", "name": "리더스", "en": "Readers",
     "line": "ORT·레이디버드·비기너북 낭독으로 혼자 읽기",
     "guide": "ORT Stage 4~5 → 챕터북 순서로 올라가면 돼요. 책을 먼저 읽고 영상으로 확인하면 더 좋아요.",
     "color": "#BE9439", "soft": "#F8EED6"},
]

# 태그(칩)를 앞에 세울 주제 — 나머지는 영상 순서대로
TAG_FIRST = {"science": ["에밀리 원더랩", "마크로버"]}

# 채널·시리즈 한글 별칭 (엄마들이 한글로 검색하는 이름)
CH_KR = {
    "Alphablocks": "알파블록스",
    "Scratch Garden": "스크래치가든",
    "Jack Hartmann Kids Music Channel": "잭하트만",
    "Nessy": "네시",
    "PBS KIDS": "슈퍼와이 아서",
    "ABCmouse": "에이비씨마우스",
    "Numberblocks": "넘버블럭스",
    "Numberjacks": "넘버잭스",
    "Numberock": "넘버록",
    "Rock 'N Learn": "락앤런",
    "SciShow Kids": "사이언스키즈",
    "Science Buddies": "사이언스버디스",
    "Emily Calandrelli": "에밀리 원더랩",
    "Peekaboo Kidz": "피카부키즈 닥터비녹스",
    "Nat Geo Kids": "내셔널지오그래픽 키즈",
    "Netflix Jr.": "넷플릭스 주니어",
    "Little Bear - Official": "리틀베어",
    "CBeebies": "씨비비즈 퍼핀락",
    "The Magic School Bus": "매직스쿨버스",
    "StorylineOnline": "스토리라인온라인",
    "Vooks - Stories and Read Alongs": "북스",
    "Vooks - Stories and Read Alouds for Kids": "북스",
    "Brightly Storytime": "브라이틀리 그림책 낭독",
    "Oxford Owl - Learning at Home": "옥스포드 리딩트리",
    "Ladybird Readers": "레이디버드 리더스",
    "Dr. Seuss": "닥터수스",
    "Usborne": "어스본",
    "LeapFrog": "리프로그",
    "HarperKids": "하퍼키즈",
    "Scholastic Story Corner": "스콜라스틱",
    "Scholastic Kids": "스콜라스틱",
    "Scholastic Classic": "스콜라스틱",
    "Curious George Official": "호기심 많은 조지",
    "Berenstain Bears": "베렌스타인",
    "Mystery Science": "미스터리 사이언스",
    "Crash Course Kids": "크래시코스 키즈",
    "mathantics": "매스앤틱스",
    "Mrs. Kim's Building Blocks": "밥북스",
    "Ladybird Books": "레이디버드",
    "Puffin Rock": "퍼핀락",
    "Peppa Pig - Official Channel": "페파피그",
    "Gabby's Dollhouse": "개비의 돌하우스",
    "Bluey - Official Channel": "블루이",
    "Disney Jr.": "디즈니 주니어",
    "Treehouse Direct": "트리하우스",
    "Hidden Pigeon Channel": "모 윌렘스",
    "Homeschool Pop": "홈스쿨팝",
    "Learn Bright": "런브라이트",
    "Free School": "프리스쿨",
    "FreeSchool": "프리스쿨",
    "TED-Ed": "테드에드",
    "Mark Rober": "마크로버",
    "CrunchLabs": "크런치랩스 마크로버",
    "Hopscotch Songs": "합스카치 송",
    "Little School": "리틀스쿨",
    "KLT": "KLT",
    "Storytime Read Alouds": "그림책 낭독",
    "Disney Jr.": "디즈니 주니어",
    "Little Fox - Kids Stories and Songs": "리틀폭스",
    "A*List! English Learning Videos for Kids": "에이리스트",
    "Preschool Prep Company": "프리스쿨프렙",
    "Kids Academy": "키즈아카데미",
}

TOPIC_KEYS = {
    "phonics": "파닉스",
    "math": "수학 수개념",
    "science": "과학 실험",
    "story": "동화 이야기",
    "readers": "리더스 원서",
}

# 화면에 보일 짧은 채널명
CH_SHORT = {
    "Oxford Owl - Learning at Home": "Oxford Owl",
    "Jack Hartmann Kids Music Channel": "Jack Hartmann",
    "Vooks - Stories and Read Alongs": "Vooks",
    "Vooks - Stories and Read Alouds for Kids": "Vooks",
    "Little Bear - Official": "Little Bear",
    "Brightly Storytime": "Brightly Storytime",
    "StorylineOnline": "Storyline Online",
    "Netflix Jr.": "Netflix Jr.",
    "Mrs. Kim's Building Blocks": "Mrs. Kim (Bob Books)",
    "Peppa Pig - Official Channel": "Peppa Pig",
    "Gabby's Dollhouse": "Gabby's Dollhouse",
    "Bluey - Official Channel": "Bluey",
    "The Berenstain Bears - Official": "Berenstain Bears",
    "Free School": "FreeSchool",
    "Disney Jr.": "Disney Jr.",
    "Little Fox - Kids Stories and Songs": "Little Fox",
    "A*List! English Learning Videos for Kids": "A*List",
    "Kids Academy": "Kids Academy",
}

videos = []
missing = []
for t in TOPICS:
    rows = sel.get(t["id"], [])
    if t["id"] == "phonics":
        rows = sorted(rows, key=lambda r: (r.get("tag", ""), r.get("seq", 0)))
    for i, rec in enumerate(rows):
        m = META.get(rec["vid"])
        if not m:
            missing.append(rec["vid"])
            continue
        item = {
            "vid": rec["vid"],
            "topic": t["id"],
            "label": rec["label"],
            "chan": CH_SHORT.get(m["author"], m["author"]),
            "kname": CH_KR.get(m["author"], ""),
            "real": m["real_title"],
            "why": rec["why"],
            "tag": rec["tag"],
            "dur": m["dur"],
            "order": i,
        }
        if rec.get("step"):
            item["step"] = rec["step"]
        videos.append(item)
assert not missing, missing

tags = {}
for t in TOPICS:
    seen = []
    first = TAG_FIRST.get(t["id"], [])
    for f in first:
        if any(v["topic"] == t["id"] and v["tag"] == f for v in videos) and f not in seen:
            seen.append(f)
    for v in videos:
        if v["topic"] == t["id"] and v["tag"] not in seen:
            seen.append(v["tag"])
    tags[t["id"]] = seen


def mins(d):
    try:
        p = [int(x) for x in d.split(":")]
    except Exception:
        return 0
    return p[0] * 60 + p[1] if len(p) == 2 else (p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else 0)


added = len(videos) - 180

# 🎴 플래시카드(Card Game) 세트 — tools/cards.json → index.html 안에 인라인 주입
CARDS_SRC = json.loads((ROOT / "tools/cards.json").read_text(encoding="utf-8"))
CARD_SETS = CARDS_SRC["sets"]
_card_blob = json.dumps(CARD_SETS, ensure_ascii=False)
assert not re.search(r"[가-힣]", _card_blob), "카드 데이터에 한글 해석/번역이 들어가면 안 돼요 (0건 원칙)"
_vids = {v["vid"] for v in videos}
for _vid, _st in CARD_SETS.items():
    assert _vid in _vids, f"카드 세트의 영상이 영상 목록에 없어요: {_vid}"
    assert _st.get("name") and not re.search(r"[가-힣]", _st["name"]), _vid
    assert 4 <= len(_st["words"]) <= 5, (_vid, "words")
    assert 2 <= len(_st["phrases"]) <= 3, (_vid, "phrases")
    assert len(_st["questions"]) == 2, (_vid, "questions")
    for _kind in ("words", "phrases", "questions"):
        for _c in _st[_kind]:
            assert _c.get("t") and _c.get("p"), (_vid, _kind, _c)
    for _q in _st["questions"]:
        assert _q.get("a"), (_vid, _q)
card_meta = {
    "series": CARDS_SRC.get("series", ""),
    "sets": len(CARD_SETS),
    "cards": sum(len(s["words"]) + len(s["phrases"]) + len(s["questions"]) for s in CARD_SETS.values()),
    "updated": CARDS_SRC.get("updated", ""),
}

payload = {
    "topics": TOPICS,
    "tags": tags,
    "videos": videos,
    "topicKeys": TOPIC_KEYS,
    "cards": CARD_SETS,
    "cardMeta": card_meta,
    "stats": {
        "videos": len(videos),
        "checked": len(V["ok"]),
        "excluded": len(V["bad"]),
        "minutes": round(sum(mins(v["dur"]) for v in videos) / 60),
        "updated": "2026-12-25",
        "version": "v5",
        "added": added,
        "perTopic": {t["id"]: sum(1 for v in videos if v["topic"] == t["id"]) for t in TOPICS},
    },
}

tpl = (ROOT / "_template.html").read_text(encoding="utf-8")
js = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = tpl.replace("__DATA__", js)
assert "__DATA__" not in html
(ROOT / "index.html").write_text(html, encoding="utf-8")
print("wrote index.html", len(html), "bytes")
print({k: v for k, v in payload["stats"].items() if k != "perTopic"})
print("cards:", card_meta)
for t in TOPICS:
    print(f'  {t["name"]}: {payload["stats"]["perTopic"][t["id"]]}편  chips={len(tags[t["id"]])}  {tags[t["id"]]}')
