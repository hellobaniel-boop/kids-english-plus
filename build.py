#!/usr/bin/env python3
"""6세~초등 5대 주제 영어영상 웹앱 빌드: tools/verified.json → index.html (데이터 인라인 주입)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
V = json.loads((ROOT / "tools/verified.json").read_text(encoding="utf-8"))
sel = json.loads((ROOT / "tools/selection.json").read_text(encoding="utf-8"))

TOPICS = [
    {"id": "phonics", "emoji": "🔤", "name": "파닉스", "en": "Phonics",
     "line": "글자와 소리를 잇고, 처음 단어를 스스로 읽어요",
     "guide": "블렌딩 → CVC → 사이트워드 순서로 보면 가장 자연스러워요. 하루 1편이면 충분해요.",
     "color": "#DE7A52", "soft": "#FBE9E1"},
    {"id": "math", "emoji": "🔢", "name": "수개념", "en": "Math",
     "line": "수 세기부터 덧셈·곱셈·분수·도형까지",
     "guide": "개념 영상(스크래치 가든)으로 원리를 잡고, 넘버블럭스로 눈에 익히면 잘 붙어요.",
     "color": "#4F7FC4", "soft": "#E5EEF9"},
    {"id": "science", "emoji": "🔬", "name": "과학실험", "en": "Science",
     "line": "'왜?' 질문에 답하는 실험·우주·자연",
     "guide": "본 뒤에 집에 있는 재료로 한 번 따라 해 보면 가장 오래 남아요. 불·칼은 꼭 어른과 함께!",
     "color": "#4E9377", "soft": "#E3F1EA"},
    {"id": "story", "emoji": "📖", "name": "스토리", "en": "Story",
     "line": "저자극 애니메이션과 배우의 그림책 낭독",
     "guide": "잠자리 전이나 흘려듣기에는 Little Bear·Puffin Rock을, 집중해서 볼 때는 Magic School Bus를 추천해요.",
     "color": "#A971B3", "soft": "#F3E8F5"},
    {"id": "readers", "emoji": "📚", "name": "리더스", "en": "Readers",
     "line": "ORT·레이디버드·비기너북 낭독으로 혼자 읽기",
     "guide": "ORT Stage 4~5 → 챕터북 순서로 올라가면 돼요. 책을 먼저 읽고 영상으로 확인하면 더 좋아요.",
     "color": "#BE9439", "soft": "#F8EED6"},
]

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
    "Netflix Jr.": "넷플릭스 주니어 스토리봇",
    "Little Bear - Official": "리틀베어",
    "CBeebies": "씨비비즈 퍼핀락",
    "The Magic School Bus": "매직스쿨버스",
    "StorylineOnline": "스토리라인온라인",
    "Vooks - Stories and Read Alongs": "북스",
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
    "Mystery Science": "미스터리 사이언스 더그",
    "Crash Course Kids": "크래시코스 키즈",
    "mathantics": "매스앤틱스",
    "Mrs. Kim's Building Blocks": "밥북스",
    "Ladybird Books": "레이디버드",
    "Vooks - Stories and Read Alouds for Kids": "복스",
    "Puffin Rock": "퍼핀락",
}

TOPIC_KEYS = {
    "phonics": "파닉스 알파벳 소리 읽기 사이트워드 이중모음 장모음 매직이",
    "math": "수학 숫자 연산 구구단 수개념 나눗셈 시계 자릿값 큰수 매스앤틱스",
    "science": "과학 실험 우주 자연 동물 공학 미스터리 사이언스 크래시코스", 
    "story": "동화 이야기 애니메이션 낭독 그림책 조지 베렌스타인 아서 퍼핀락 클래식",
    "readers": "리더스 원서 책 낭독 챕터북 밥북스 하퍼키즈 리프로그 스콜라스틱 낭독그림책",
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
}

by_topic = {}
for rec in V["ok"]:
    t = rec["topic"]
    by_topic.setdefault(t, []).append(rec)

videos = []
for t in TOPICS:
    for i, rec in enumerate(by_topic.get(t["id"], [])):
        videos.append({
            "vid": rec["vid"],
            "topic": t["id"],
            "label": rec["label"],
            "chan": CH_SHORT.get(rec["author"], rec["author"]),
            "kname": CH_KR.get(rec["author"], ""),
            "real": rec["real_title"],
            "why": rec["why"],
            "tag": rec["tag"],
            "dur": rec["dur"],
            "order": i,
        })

tags = {}
for t in TOPICS:
    seen = []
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


payload = {
    "topics": TOPICS,
    "tags": tags,
    "videos": videos,
    "topicKeys": TOPIC_KEYS,
    "stats": {
        "videos": len(videos),
        "checked": len(V["ok"]),
        "excluded": len(V["bad"]),
        "minutes": round(sum(mins(v["dur"]) for v in videos) / 60),
        "updated": "2026-12-10",
        "version": "v2",
        "added": 110,
        "perTopic": {t["id"]: len(by_topic.get(t["id"], [])) for t in TOPICS},
    },
}

tpl = (ROOT / "_template.html").read_text(encoding="utf-8")
js = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = tpl.replace("__DATA__", js)
assert "__DATA__" not in html
(ROOT / "index.html").write_text(html, encoding="utf-8")
print("wrote index.html", len(html), "bytes")
print({k: (v if k != "perTopic" else v) for k, v in payload["stats"].items()})
for t in TOPICS:
    print(f'  {t["name"]}: {len(by_topic.get(t["id"], []))}편  tags={tags[t["id"]]}')
