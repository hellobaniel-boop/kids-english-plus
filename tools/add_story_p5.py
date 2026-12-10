#!/usr/bin/env python3
"""스토리 탭 시리즈 보강 5차: 시리즈별 최소 8편+ (인기 8개 시리즈 10편+).
사용: python3 tools/add_story_p5.py verify   # oEmbed 전수 검증만
      python3 tools/add_story_p5.py apply    # selection.json 병합
"""
import json, pathlib, sys, urllib.parse, urllib.request, urllib.error, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"

# (vid, tag, label, why)
ADD = [
    # ── 페파피그 (+8)
    ("_8j4Vxb4DRI", "페파피그", "페파피그 — 날씨 조종하기 (45분)",
     "더운 날·추운 날을 오가며 날씨 놀이를 해요. 45분짜리라 밥 먹이거나 집안일 할 때 틀어 두기 좋아요."),
    ("2aWUgbdD4L0", "페파피그", "페파피그 — 향수 만들기 (45분)",
     "페파가 직접 향수를 만들어 봐요. 만들기 놀이를 좋아하는 아이가 특히 좋아하는 편이에요."),
    ("lJx753KxYZE", "페파피그", "페파피그 — 가젤 선생님 댁에 놀러 가요 (46분)",
     "선생님 집에 초대받아 가는 이야기예요. 예절·초대 이야기가 자연스럽게 나와요."),
    ("U_Or0ubS5j4", "페파피그", "페파피그 — 동생이 태어났어요 (1시간)",
     "둘째가 태어나는 순간을 페파 눈으로 담았어요. 동생을 기다리는 첫째에게 보여 주기 좋아요."),
    ("4_q6z0xhV0I", "페파피그", "페파피그 — 불 아저씨의 새 도로 (1시간)",
     "도로를 새로 내는 공사 이야기로 탈것·공사장 놀이를 좋아하는 아이가 잘 봐요."),
    ("-iSrrWP5_So", "페파피그", "페파피그 — 가게 놀이 (45분)",
     "페파가 가게를 열고 물건을 팔아요. 역할놀이·숫자 세기를 같이 해 볼 수 있어요."),
    ("Y5KcJFLOhAs", "페파피그", "페파피그 — 도서관에 갔어요 (31분)",
     "31분으로 짧은 편이에요. 책 좋아하는 아이에게 도서관 가는 흐름을 미리 보여 주기 좋아요."),
    ("ctsGpMmVqO8", "페파피그", "페파피그 — 리처드가 놀러 왔어요 (31분)",
     "어린 사촌과 노는 이야기예요. 아래 아이와 위 아이가 함께 볼 때 좋아요."),
    # ── 개비의 돌하우스 (+7)
    ("FRckp9q1RVg", "개비의 돌하우스", "개비의 돌하우스 — 인어 유람선 (23분)",
     "23분 풀 에피소드예요. 인어 이야기와 배 모험을 함께 담아 상상 놀이로 이어지기 좋아요."),
    ("o_zejtnSvJg", "개비의 돌하우스", "개비의 돌하우스 — 마법 인어랜티스 (23분)",
     "물속 마법 도시로 떠나는 23분 이야기예요. 개비 시리즈 중 그림이 가장 화려한 편이에요."),
    ("Fwr0tFVExdc", "개비의 돌하우스", "개비의 돌하우스 — 인어 마법 특별편 (45분)",
     "45분 특별편이에요. 한 편을 길게 보고 싶은 날 틀어 주면 좋아요."),
    ("9_mNcVYKmcc", "개비의 돌하우스", "개비의 돌하우스 — 판디와 장난감 놀이 (12분)",
     "12분짜리 짧은 모음이에요. 자기 전 10분 남았을 때 딱 좋아요."),
    ("C3P3OwF68Us", "개비의 돌하우스", "개비의 돌하우스 — 도와주는 고양이들 (15분)",
     "친구를 돕는 에피소드만 모았어요. 15분이라 하루 한 편으로 부담이 없어요."),
    ("TlorDKTKiIw", "개비의 돌하우스", "개비의 돌하우스 — 만들기·간식·음악 (11분)",
     "만들기와 간식 만들기가 섞인 짧은 모음이에요. 따라 만들고 싶어 하는 아이에게 좋아요."),
    ("mSwxn6QD-yY", "개비의 돌하우스", "개비의 돌하우스 — 인기 모험 40분 모음",
     "인어·파티·공예 이야기를 40분으로 모았어요. 집중해서 보는 편이라면 흐름이 끊기지 않아요."),
    # ── 블루이 (+8)
    ("3-JaRuTxlaU", "블루이", "블루이 — 빙고 (7분 풀 에피소드)",
     "빙고가 주인공인 7분 에피소드예요. 짧아서 한 편만 보고 끄기 좋아요."),
    ("FCeGAAo6WbM", "블루이", "블루이 — 영화 놀이 (7분 풀 에피소드)",
     "7분짜리 짧은 편이에요. 형제가 영화관 놀이를 하며 상상으로 노는 이야기예요."),
    ("V3r4UWtoN_o", "블루이", "블루이 — 친구 집에서 자는 날 (7분 풀 에피소드)",
     "친구 집에서 자는 첫날 이야기예요. 7분이라 잠자리 전에 한 편 틀기 좋아요."),
    ("ZFksfplwVuU", "블루이", "블루이 — 우주복 놀이 (7분 풀 에피소드)",
     "온지스 우주복을 입고 노는 7분 편이에요. 블루이 공식 짧은 편 중 반응이 좋은 편이에요."),
    ("reGHW4k1FHU", "블루이", "블루이 — 머핀의 깔때기 (7분 풀 에피소드)",
     "사촌 머핀이 다쳐서 깔때기를 쓰는 이야기예요. 7분이라 부담 없이 한 편 볼 수 있어요."),
    ("8ZhBU5EObcE", "블루이", "블루이 — 엄마를 위한 쇼 (7분 풀 에피소드)",
     "부모님께 보여 드릴 쇼를 준비하는 7분 편이에요. 가족 놀이로 이어지기 좋아요."),
    ("zRbALhXzIa4", "블루이", "블루이 — 유니코스 장난 모음 (32분)",
     "말하는 유니코스가 나오는 에피소드를 32분으로 모았어요. 웃음 포인트가 많은 편이에요."),
    ("diJqcYYCb0Y", "블루이", "블루이 — 바닷가 휴가 (53분)",
     "여름 바닷가 에피소드를 모은 53분이에요. 물놀이·휴가 이야기를 좋아하면 잘 봐요."),
    # ── 리틀베어 (+5)
    ("SwgH14UmW1c", "리틀베어", "Little Bear — 할아버지의 다락방 (24분)",
     "다락방에서 보물을 찾는 세 편이에요. 잔잔한 목소리와 그림이라 잠자리 전에 좋아요."),
    ("2mds_c_OWp0", "리틀베어", "Little Bear — 생일 수프 (24분)",
     "생일을 맞아 수프를 끓이는 따뜻한 이야기예요. 가족·생일 이야기를 좋아하면 잘 봐요."),
    ("DVN0qUtT0vo", "리틀베어", "Little Bear — 아빠 곰이 돌아와요 (24분)",
     "밤새 기다리다 아빠 곰을 만나는 이야기예요. 세 편이 이어져 24분이에요."),
    ("Bj2gkk88CVo", "리틀베어", "Little Bear — 인어와 마라카스 (24분)",
     "인어를 만나는 상상 이야기가 들어 있어요. 24분 한 편으로 천천히 보기 좋아요."),
    ("qnYhLweH6Jw", "리틀베어", "Little Bear — 오리와 함께 놀기 (24분)",
     "친구 오리와 노는 세 편이에요. 리틀베어를 처음 보는 아이도 따라가기 쉬워요."),
    # ── 퍼핀락 (+2)
    ("BEOsq3AOF8Y", "퍼핀락", "Puffin Rock — 오우나·바바 남매 모음 (13분)",
     "남매가 함께 노는 장면만 모은 13분이에요. 잔잔해서 둘째와 같이 보기 좋아요."),
    ("bdKuavwb6G0", "퍼핀락", "Puffin Rock — 아기 고래를 구해요 (5분)",
     "5분짜리 짧은 편이에요. 자기 전 딱 한 편으로 좋아요."),
    # ── 아서 (+4)
    ("gYn1Em-4CQ4", "아서", "Arthur — 마지막 이야기 (27분)",
     "아서 시리즈의 마지막 에피소드 두 편이에요. 27분이라 시리즈를 마무리할 때 보여 주기 좋아요."),
    ("2JMYazJC5ys", "아서", "Arthur — 동전 없는 세상 (13분)",
     "동전을 없애면 어떨지 상상하는 13분 편이에요. 용돈·동전 이야기와 이어 보기 좋아요."),
    ("nuaq888PtM4", "아서", "Arthur — 앙숙 친구 (13분)",
     "13분 짧은 편이에요. 27분은 길어서 부담스러울 때 한 편으로 좋아요."),
    ("yFKxJVOc81o", "아서", "Arthur — 이름의 의미 (13분)",
     "이름에 담긴 뜻을 이야기하는 13분 편이에요. 자기 이름을 궁금해할 때 보여 주기 좋아요."),
    # ── 매직스쿨버스 (+4)
    ("XT571b3cAo4", "매직스쿨버스", "Magic School Bus — 베이킹과 물질의 상태 (25분)",
     "요리로 고체·액체·기체를 배워요. 과학 실험 탭과 이어 보면 좋아요."),
    ("8oDT3vI2iuE", "매직스쿨버스", "Magic School Bus — 운동 법칙과 마찰 (23분)",
     "미끄러지고 구르는 놀이로 힘과 마찰을 설명해요. 23분 편이에요."),
    ("oBtXagbbqwI", "매직스쿨버스", "Magic School Bus — 우리 몸이 하는 일 (23분)",
     "몸속 여행으로 기관의 역할을 보여 줘요. 신체 이야기를 궁금해할 때 좋아요."),
    ("z_j8HgeTUu4", "매직스쿨버스", "Magic School Bus — 열대우림으로 (25분)",
     "열대우림 생태계를 관찰해요. 자연·동물 좋아하는 아이에게 좋아요."),
    # ── 스토리라인 온라인 (+2)
    ("op9Bc7GWCuw", "스토리라인 온라인", "The Hula-Hoopin' Queen (오프라 윈프리 낭독, 13분)",
     "오프라 윈프리가 읽어 주는 13분 그림책이에요. 훌라후프 좋아하는 아이에게 딱이에요."),
    ("ljIFmU1QRGY", "스토리라인 온라인", "I'm Not Scared, YOU'RE Scared! (세스 마이어스 낭독, 11분)",
     "무서운 것 이야기를 웃음으로 풀어요. 겁 많은 아이와 같이 보기 좋아요."),
    # ── 호기심 많은 조지 (+5)
    ("_Oeai61mMys", "호기심 많은 조지", "Curious George — 동물 친구들 (25분)",
     "조지가 동물 친구들을 만나는 25분 모음이에요. 동물 좋아하는 아이가 좋아해요."),
    ("2XYk1GVPFdU", "호기심 많은 조지", "Curious George — 바다 생물 연구소 (24분)",
     "문어·물고기를 만나러 가는 24분 편이에요. 바다 생물 이야기로 이어지기 좋아요."),
    ("epN4RnALvwk", "호기심 많은 조지", "Curious George — 다시 찾은 농장 (46분)",
     "농장 에피소드를 46분으로 모았어요. 한 번에 길게 보고 싶은 날 좋아요."),
    ("2MRh88Y7GBk", "호기심 많은 조지", "Curious George — 새 연날리기 (46분)",
     "연날리기 이야기가 들어간 46분 모음이에요. 바깥 놀이로 이어지기 좋아요."),
    ("rs3J_o_DdtY", "호기심 많은 조지", "Curious George — 첫 캠핑 (56분)",
     "캠핑 에피소드를 모은 56분이에요. 주말 캠핑 전에 보여 주면 좋아요."),
    # ── 베렌스타인 (+5)
    ("1retUbNvI1k", "베렌스타인", "베렌스타인 — 가족 모임 / 이상한 우유 (24분)",
     "가족 모임과 우유 이야기 두 편이에요. 생활 습관 이야기가 자연스럽게 나와요."),
    ("xP7erqqvBkU", "베렌스타인", "베렌스타인 — 다락방 보물 / 이사 가는 날 (24분)",
     "이사와 다락방 정리 이야기예요. 정리·이사 앞두고 보여 주면 좋아요."),
    ("p221Gqt2gA0", "베렌스타인", "베렌스타인 — 고맙다고 말해요 (24분)",
     "인사와 고마움을 배우는 두 편이에요. 예절 이야기를 할 때 함께 보기 좋아요."),
    ("6ShEDd7ek3c", "베렌스타인", "베렌스타인 — 큰 쇼핑몰 / 신나는 할머니 (24분)",
     "쇼핑몰 나들이와 할머니 이야기예요. 24분 두 편이 이어져요."),
    ("PhSVB-udYrY", "베렌스타인", "베렌스타인 — 병원에 가요 / 환경을 지켜요 (24분)",
     "병원 가는 이야기와 환경 이야기예요. 병원 무서워하는 아이에게 보여 주기 좋아요."),
    # ── 북스 (+5)
    ("AhH-Myk0do8", "북스", "The Best Seat (북스 낭독, 8분)",
     "8분짜리 그림책 낭독이에요. 짧아서 하루 한 편씩 보기 좋아요."),
    ("EdOBFjCHpQQ", "북스", "Spork! (북스 낭독, 8분)",
     "자기 자리를 찾는 이야기예요. 7분 남짓이라 자기 전에도 부담이 없어요."),
    ("BH7SOQT0sOw", "북스", "The Digger and the Flower (북스 낭독, 8분)",
     "포크레인과 꽃 이야기예요. 탈것 좋아하는 아이에게 추천해요."),
    ("K2bO3OiuGBc", "북스", "The Mitten (북스 낭독, 7분)",
     "장갑 속에 동물이 하나둘 들어가는 이야기예요. 반복 구조라 영어가 처음이어도 좋아요."),
    ("YB1lx8MOBNs", "북스", "Think Big! (북스 낭독, 15분)",
     "15분짜리 조금 긴 그림책이에요. 크게 꿈꾸는 이야기를 좋아하면 잘 봐요."),
    # ── 이야기로 배우는 역사 (+5)
    ("fTjYG1Tyaos", "이야기로 배우는 역사", "에이브러햄 링컨 이야기 (4분)",
     "미국 대통령 링컨의 삶을 4분으로 정리했어요. 짧아서 하루 하나 보기 좋아요."),
    ("Qt3pry6cWJM", "이야기로 배우는 역사", "라이트 형제 이야기 (7분)",
     "비행기를 만든 형제 이야기예요. 탈것·발명 이야기를 좋아하면 잘 봐요."),
    ("RmRFcXrWKCY", "이야기로 배우는 역사", "콜럼버스 이야기 (6분)",
     "항해 이야기로 지도·바다 이야기와 이어 볼 수 있어요."),
    ("aowghaUvP6Q", "이야기로 배우는 역사", "마리 퀴리 이야기 (8분)",
     "여성 과학자 마리 퀴리의 삶이에요. 과학 실험 탭과 함께 보면 좋아요."),
    ("tsMWYzvsqHk", "이야기로 배우는 역사", "고대 이집트 문명 (14분)",
     "피라미드와 이집트 문화를 14분으로 보여 줘요. 미라·피라미드를 궁금해할 때 좋아요."),
]


def oembed(vid):
    url = ("https://www.youtube.com/oembed?url="
           + urllib.parse.quote(f"https://www.youtube.com/watch?v={vid}", safe="") + "&format=json")
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:
        return None, {"error": str(e)}


def verify():
    cache_p = ROOT / ".tmp/verify_cache.json"
    cache = json.loads(cache_p.read_text(encoding="utf-8")) if cache_p.exists() else {}
    bad = []
    for vid, tag, label, why in ADD:
        code, data = oembed(vid)
        auth = (data or {}).get("author_name", "")
        title = (data or {}).get("title", "")
        print(f"{code} {vid} [{tag}] {auth[:22]:22s} | {title[:70]}")
        if code != 200:
            bad.append(vid)
            continue
        cache[vid] = {"status": code, "real_title": title, "author": auth,
                      "dur": cache.get(vid, {}).get("dur", "")}
        time.sleep(0.15)
    # duration 채우기(후보 파일에서)
    durs = {}
    for f in ROOT.glob("candidates*.json"):
        for q, vids in json.loads(f.read_text(encoding="utf-8")).items():
            for v in vids:
                if v.get("dur"):
                    durs.setdefault(v["vid"], v["dur"])
    for vid, tag, label, why in ADD:
        if vid in cache and not cache[vid].get("dur"):
            cache[vid]["dur"] = durs.get(vid, "")
    cache_p.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n검증 {len(ADD)-len(bad)}/{len(ADD)} OK  bad={bad}")
    nod = [v for v, t, l, w in ADD if v in cache and not cache[v].get("dur")]
    print("dur 없음:", nod)
    return not bad


def apply():
    sel_p = ROOT / "tools/selection.json"
    sel = json.loads(sel_p.read_text(encoding="utf-8"))
    have = {r["vid"] for rows in sel.values() for r in rows}
    dup = [v for v, *_ in ADD if v in have]
    assert not dup, f"이미 있음: {dup}"
    assert len({v for v, *_ in ADD}) == len(ADD), "ADD 내 중복 vid"
    rows = sel["story"]
    for tag in dict.fromkeys(a[1] for a in ADD):
        new = [{"vid": v, "label": l, "why": w, "tag": tag} for v, t, l, w in ADD if t == tag]
        idx = max(i for i, r in enumerate(rows) if r["tag"] == tag) + 1
        rows[idx:idx] = new
    sel["story"] = rows
    sel_p.write_text(json.dumps(sel, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    c = Counter(r["tag"] for r in sel["story"])
    print("story", len(sel["story"]), "total", sum(len(v) for v in sel.values()))
    for t, n in c.most_common():
        print(f"  {t}: {n}")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "verify"
    if mode == "verify":
        sys.exit(0 if verify() else 1)
    apply()
