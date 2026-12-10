#!/usr/bin/env python3
"""2차 보강: 주제별 신규 영상 선정본을 tools/selection.json 에 병합 (중복 vid 제외)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SEL = ROOT / "tools/selection.json"
sel = json.loads(SEL.read_text(encoding="utf-8"))

NEW = {
"phonics": [
 ("xg4_gWt8N_Q", "알파벳 A~Z 첫소리", "26글자의 이름과 소리를 2분 반에 훑어 처음 시작할 때 좋아요.", "알파벳"),
 ("1ID9ucqKtsE", "레터팩토리 알파벳 소리 송", "리프로그 레터팩토리 원곡으로 알파벳 소리를 짧게 반복해요.", "알파벳"),
 ("KsDMOJbWt_Y", "글자와 소리 익히기 (음가)", "대문자·소문자를 소리와 함께 하나씩 짚어 줘요.", "음가"),
 ("vwxNBQnhRrM", "레터 사운드 송 v2", "음가를 노래로 반복해 입에 붙이기 좋아요.", "음가"),
 ("4TjcT7Gto3U", "모음 송: 짧은 소리·긴 소리", "단모음과 장모음의 차이를 한 곡으로 정리해요.", "장모음"),
 ("Qp0OZvXj5ko", "매직 E 송 (1분)", "e가 붙으면 모음이 길어진다는 규칙을 1분에 담았어요.", "장모음"),
 ("bORaqCmIT7o", "매직 E 미스터리 (32분)", "매직 E가 단어를 어떻게 바꾸는지 에피소드로 천천히 보여 줘요.", "장모음"),
 ("nm3HOHov6Ig", "장모음 총정리 (32분)", "긴 모음 소리를 레터팀별로 모아 반복해요.", "장모음"),
 ("V_ZNqri1H3U", "레터팀 AI·EE·IGH·OA", "장모음을 만드는 대표 글자팀 네 가지를 익혀요.", "장모음"),
 ("2ncQwQZJ47E", "SH와 CH 팀 (7분)", "sh·ch가 만나 한 소리가 되는 걸 블록으로 보여 줘요.", "이중자음"),
 ("5TH8bIFcu-w", "CH·SH·TH·NG 풀에피소드", "이중자음 네 가지를 한 편에 담은 13분 에피소드예요.", "이중자음"),
 ("d4PKjUFyyoM", "이중자음 정리 (ch, sh, th, ck, ph)", "초등에서 헷갈리는 이중자음을 한 번에 정리해요.", "이중자음"),
 ("PW7_tssT1XU", "TCH와 CH 구별법", "같은 소리인데 언제 tch를 쓰는지 규칙으로 알려 줘요.", "이중자음"),
 ("ToARPxst8y4", "oi와 oy 노래", "소리는 같고 자리가 다른 oi·oy를 노래로 구분해요.", "이중모음"),
 ("QZ1Uu2MRXTY", "블렌드란? (bl, cl, gl, sl)", "두 자음이 붙어 소리가 섞이는 원리를 리듬으로 익혀요.", "블렌딩"),
 ("pQgJnpE7IL8", "블렌드란? (br, cr, dr, fr)", "r이 붙는 블렌드를 따로 모아 연습해요.", "블렌딩"),
 ("coF0mWt9fmU", "블렌드 CL·CR·DR·PL (29분)", "대표 블렌드를 에피소드로 길게 반복해요.", "블렌딩"),
 ("nl_KF021UiI", "처음 배우는 CVC 단어 (30분)", "자음-모음-자음 세 글자 단어를 처음 읽는 아이용으로 묶었어요.", "CVC"),
 ("YmVSs41YeXc", "The Cat Sat on the Mat CVC", "짧은 CVC 문장을 반복해 소리 내어 읽게 돼요.", "CVC"),
 ("uQT_wEw46nw", "Word Magic 3글자 단어", "블록이 글자를 조합해 세 글자 단어를 만드는 과정을 보여 줘요.", "CVC"),
 ("gIZjrcG9pW0", "사이트워드 1 (Jump Out Words)", "유치원 필수 사이트워드를 점프하며 외워요.", "사이트워드"),
 ("E0vWOwIflTs", "사이트워드 2", "사이트워드 2묶음을 같은 방식으로 이어서 익혀요.", "사이트워드"),
 ("11SQLY-o5jA", "한 음절 단어 모음 (39분)", "한 음절 단어를 길게 반복해 읽기 속도를 올려요.", "음절"),
],
"math": [
 ("kC5C1mx7pto", "8단: Super Eights Assemble", "8단 곱셈을 에피소드로 익혀요.", "구구단"),
 ("H0paRYi-Ek4", "9단: The Magical Nines", "9단의 규칙을 마법처럼 보여 줘요.", "구구단"),
 ("mkyI5Aww1GQ", "7단: Sail the Seven Seas", "7단을 모험 이야기로 익혀요.", "구구단"),
 ("swrZN0Q5jXE", "4단 노래 (2분)", "4단을 짧은 노래로 반복해요.", "구구단"),
 ("qZ2R1tbUZaw", "나눗셈 40분 (Learn Division)", "나누기 개념을 40분 동안 차근차근 보여 줘요.", "나눗셈"),
 ("xJ5w5WQBhO0", "2학년 나눗셈 모음", "나눗셈을 처음 배우는 2학년 눈높이로 묶었어요.", "나눗셈"),
 ("KGMf314LUc0", "Math Antics: 나눗셈 기초", "나눗셈의 원리를 판서로 설명해 초등 고학년에게 맞아요.", "나눗셈"),
 ("LGqBQrYua4", "Math Antics: 긴 나눗셈", "세 자리 나눗셈을 단계별로 설명해요.", "나눗셈"),
 ("JMbRCt8MAgQ", "도형이란? 2D 도형 송", "도형의 조건(변·꼭짓점)을 노래로 짚어 줘요.", "도형"),
 ("YA9sJ1RIdu0", "플랫랜드 (S3 E16)", "2D 도형 나라 이야기로 도형 이름을 익혀요.", "도형"),
 ("gsZu3gpzsvg", "100까지 큰 수 세기 (44분)", "큰 수를 세는 감각을 길게 잡아 줘요.", "큰 수"),
 ("egWgW0tDaUc", "블록지 큰 수 도전", "큰 수를 게임처럼 다뤄 부담 없이 봐요.", "큰 수"),
 ("a4FXl4zb3E4", "자릿값: 일·십·백", "자릿값 개념을 노래로 처음 만나요.", "큰 수"),
 ("T5Qf0qSSJFI", "Math Antics: 자릿값", "자릿값을 판서로 또박또박 설명해요.", "큰 수"),
 ("G2gUDPVEa6s", "덧셈 Level 2 (30분)", "받아올림 덧셈을 30분 모음으로 익혀요.", "덧셈·뺄셈"),
 ("0KPT5EaXUcA", "덧셈과 뺄셈 모든 합", "덧셈·뺄셈을 한 편에 모아 반복해요.", "덧셈·뺄셈"),
 ("MBjjxSx45-Q", "패턴 연습 송", "규칙 찾기(패턴)를 노래로 익혀요.", "패턴"),
 ("mKSNQuQrsm0", "Counting! 미니 수학영화", "수를 세는 개념을 6분에 정리해요.", "수감각"),
 ("EemjeA2Djjw", "5씩 세기", "5씩 뛰어 세기를 리듬으로 익혀요.", "수감각"),
 ("w9QK_4vrnJ0", "시계 보기 송", "시계 읽기를 노래로 시작해요.", "시계"),
 ("h6RNkQ7lU8Y", "5분 단위 시계 읽기", "분 단위까지 읽는 연습을 해요.", "시계"),
 ("lTce7f6KGE0", "분수 송 (2~3학년)", "분수가 무엇인지 노래로 처음 만나요.", "분수"),
 ("vKXqzpz-G0s", "동치분수 송", "크기가 같은 분수를 찾는 법을 익혀요.", "분수"),
],
"science": [
 ("nw8KaHglokQ", "오블렉 만들기", "옥수수전분으로 액체이자 고체인 오블렉을 만들어요.", "실험"),
 ("UqCQsKxq4mY", "소다 분수 실험", "멘토스와 탄산수로 분수 만들기를 보여 줘요.", "실험"),
 ("IhS5zaLSCxQ", "에일리언 에그 실험", "식초와 달걀 껍질로 반투명 달걀을 만들어요.", "실험"),
 ("nsXhfpE5NCY", "태양열 오븐 만들기", "상자와 은박지로 태양열 오븐을 만드는 법을 알려 줘요.", "실험"),
 ("5TAIUCYMlIQ", "풍선 정전기 실험", "풍선이 벽에 붙는 정전기 원리를 실험으로 보여 줘요.", "실험"),
 ("Cm9ZkYTnCNE", "무지개 만들기", "물과 햇빛으로 무지개를 만드는 방법을 알려 줘요.", "실험"),
 ("IhzYnHIV1K4", "터지는 샌드위치 봉지", "베이킹소다와 식초로 봉지를 터뜨리는 실험이에요.", "실험"),
 ("qRRo7a4VyyA", "우유 불꽃놀이", "우유와 색소, 세제로 색이 퍼지는 실험이에요.", "실험"),
 ("joq-IUFNkrw", "태양계: 암석 행성", "수성·금성·지구·화성을 하나씩 소개해요.", "우주"),
 ("SeC22-94PMw", "태양계: 가스 행성", "목성·토성·천왕성·해왕성을 비교해요.", "우주"),
 ("jhD8GFwy734", "우주비행사는 무슨 일을 할까", "우주비행사의 하루와 훈련을 알려 줘요.", "우주"),
 ("QAGGntBUYFM", "화성 여행 (22분)", "화성 탐사 이야기를 22분 모음으로 보여 줘요.", "우주"),
 ("EpuDYZ_g0yg", "토네이도는 어떻게 생길까", "토네이도가 만들어지는 과정을 그림으로 설명해요.", "지구"),
 ("AH7KGVjXOkE", "화산은 정말 뜨거울까", "화산이 왜 폭발하는지 재미있는 사실로 풀어요.", "지구"),
 ("D1Ymc311XS8", "광합성이란?", "식물이 빛으로 양분을 만드는 과정을 설명해요.", "식물"),
 ("ImUgAzHSyIc", "코브라 (Amazing Animals)", "코브라의 사냥법과 서식지를 2분에 보여 줘요.", "동물"),
 ("nBTVo5LRU0A", "플라밍고는 왜 분홍색일까", "먹이에 따라 색이 변하는 이유를 알려 줘요.", "동물"),
 ("Th8qbRWVslo", "공룡 화석은 어디서 찾을까", "화석을 찾는 장소와 과학자들의 방법을 알려 줘요.", "동물"),
 ("UX6RbDCCGDE", "하늘은 왜 파랄까", "빛의 산란으로 하늘색을 설명해요.", "날씨"),
 ("MuKs9o1s8h8", "먹이사슬 (Food Chains)", "풀→토끼→여우 먹이사슬을 차근차근 보여 줘요.", "동물"),
 ("oVOnRPefcno", "다리는 왜 튼튼할까", "다리 구조와 힘의 분산을 공학으로 설명해요.", "공학"),
 ("q4U-HpEVLW8", "간단한 기계 (14분)", "지레·도르래 같은 간단한 기계를 모아 보여 줘요.", "공학"),
],
"story": [
 ("WJQJQrbsuIE", "Arthur — Is That Kosher / Never Never Never", "아서의 일상 에피소드로 학교·친구 대화를 익혀요.", "일상"),
 ("J6Pyoi2mN1c", "Arthur — 첫 잠자리 파티 / 새해", "또래 아이들의 일상 대화가 자연스러워요.", "일상"),
 ("W1TBRU9tVfs", "Arthur — The Good Sport", "운동과 규칙 이야기로 또래 표현을 배워요.", "일상"),
 ("SSA6LFLXtgE", "Arthur — S.W.E.A.T. (13분)", "13분 짧은 편이라 한 번에 보기 좋아요.", "일상"),
 ("QpYHnyO4-_U", "Arthur — Through the Looking Glasses", "안경을 쓰게 되는 이야기로 감정 표현을 익혀요.", "일상"),
 ("4ETDmav5CmQ", "Arthur — Muffy Misses Out", "친구 사이 서운함을 다루는 에피소드예요.", "일상"),
 ("_hFvjI_n60k", "Magic School Bus — 온도와 추위", "겨울·북극 이야기로 온도 개념까지 잡아요.", "과학스토리"),
 ("mCBNFuWgwU0", "Magic School Bus — 혈액순환", "몸속 혈액순환을 버스가 직접 들어가 보여 줘요.", "과학스토리"),
 ("THKtKuKJwvk", "Magic School Bus — 비행기 원리", "비행기가 뜨는 원리를 과학스토리로 풀어요.", "과학스토리"),
 ("scZscmN9jc0", "Magic School Bus — 북극에서", "북극 동물과 추위 적응을 다뤄요.", "과학스토리"),
 ("E6Wq_X1OQ5o", "Puffin Rock — 퍼핀 모험 모음", "잔잔한 목소리와 느린 화면이라 흘려듣기 좋아요.", "저자극"),
 ("_2dDZuOkkn4", "Puffin Rock — 잠자는 바닷가 모음", "자기 전에 틀어 두기 좋은 조용한 모음이에요.", "저자극"),
 ("WbyzcjaQoXE", "Puffin Rock — 우정 이야기 모음", "친구 사이 배려를 다룬 차분한 편들이에요.", "저자극"),
 ("DTkkpbtWQIo", "Puffin Rock — 오우나의 밤 노래", "밤 장면과 노래로 잠자리 루틴에 맞아요.", "저자극"),
 ("myrwy3T_syI", "Puffin Rock — 눈 내리는 날", "겨울 배경의 짧은 에피소드예요.", "저자극"),
 ("UisLIsbHQaE", "Curious George — 농장에 가다", "조지의 농장 소동으로 동물·농장 단어를 익혀요.", "일상"),
 ("LJKcsy7LNvc", "Curious George — 크리스마스 특집", "12월에 맞춘 조지의 겨울 이야기예요.", "일상"),
 ("8rGpKNRrQ14", "Berenstain Bears — 크리스마스 트리", "가족 규칙과 배려를 다루는 클래식이에요.", "클래식"),
 ("nkIPptWiD8s", "The Queen of Chess (낭독)", "실화 그림책을 배우가 또렷하게 읽어 줘요.", "낭독"),
 ("6E67n1vZZjQ", "Arnie the Doughnut (낭독)", "도넛의 모험을 익살스럽게 읽어 줘요.", "낭독"),
 ("QwCxW7Nx4Ec", "I Need My Monster (낭독)", "약간 으스스하지만 웃긴 몬스터 이야기예요.", "낭독"),
 ("5ISKUMy1980", "Too Much Glue (낭독)", "말장난이 많아 소리 내어 웃으며 봐요.", "낭독"),
 ("EdWesdMfyd4", "The Lorax (낭독)", "환경 메시지가 있는 긴 그림책 낭독이에요.", "낭독"),
 ("gio1f14QZwQ", "Bluey: Camping (낭독)", "인기 애니메이션 그림책이라 몰입이 좋아요.", "낭독"),
 ("36nlbO6WK34", "The Mixed-Up Chameleon (Eric Carle)", "에릭 칼 원작 애니메이션 낭독이에요.", "클래식"),
],
"readers": [
 ("vqvqMtSNswo", "Oxford Owl — 소리를 붙여 읽기", "블렌딩으로 단어를 읽는 방법을 옥스포드가 직접 알려 줘요.", "파닉스리더스"),
 ("4AE0S2J5g-s", "모음 A·E·I·O·U 배우기 (Vooks)", "모음 다섯 개를 이야기로 익힌 뒤 읽기로 넘어가요.", "파닉스리더스"),
 ("9UZsOu13sgk", "Bob Books Set 1 — Mat", "세 글자짜리 첫 리더스북을 소리 내어 읽어 줘요.", "파닉스리더스"),
 ("AuapyUFp-b0", "Bob Books Set 1 — Sam", "Bob Books 1단계 두 번째 책이에요.", "파닉스리더스"),
 ("883xkwXla0I", "Bob Books Set 1 — Dot", "짧은 문장으로 혼자 읽기 시작할 때 좋아요.", "파닉스리더스"),
 ("-I_GG5gYZ8c", "Ladybird — Jack and the Beanstalk", "레이디버드 전래동화 오디오로 듣기부터 시작해요.", "리더스"),
 ("Zl6QqhE7M_E", "Ladybird — The Elves and the Shoemaker", "그림과 함께 천천히 읽어 주는 리더스예요.", "리더스"),
 ("hldYc4vHC8k", "Ladybird — The Gingerbread Boy", "짧고 반복이 많은 이야기라 따라 읽기 좋아요.", "리더스"),
 ("Kbbma4xuRnc", "Ladybird — Sleeping Beauty", "문장이 긴 편이라 3~4학년 읽기 연습에 맞아요.", "리더스"),
 ("p4Uihe6jDR8", "Ladybird — Robinson Crusoe", "챕터북으로 넘어가기 전 단계로 좋아요.", "챕터북"),
 ("5oFt9wxSZSI", "Biscuit (I Can Read) 낭독", "강아지 비스킷 시리즈 첫 권을 읽어 줘요.", "리더스"),
 ("dKQQPBSuKuU", "Chrysanthemum (HarperKids)", "이름과 자존감을 다룬 케빈 헨크스 그림책이에요.", "낭독그림책"),
 ("hoShWYhWfxE", "The Sour Grape (HarperKids)", "감정 조절을 다룬 베스트셀러 낭독이에요.", "낭독그림책"),
 ("XOmQkfiX28c", "The Cool Bean (HarperKids)", "친구 관계와 자기다움을 다뤄요.", "낭독그림책"),
 ("qWXIacfKP5A", "The Smart Cookie (HarperKids)", "자신감에 대한 이야기로 질문하며 보기 좋아요.", "낭독그림책"),
 ("QCEmi0qOdO8", "Mel Fell (HarperKids)", "날개를 펴는 새 이야기로 짧고 따뜻해요.", "낭독그림책"),
 ("KDZ0HiRgY1U", "Big Papa and the Time Machine", "가족 역사를 다룬 조금 긴 그림책이에요.", "낭독그림책"),
 ("ksxwcVYMOm0", "Usborne Farmyard Tales — Tractor in Trouble", "짧은 문장과 반복으로 읽기 자신감을 붙여요.", "리더스"),
 ("5ygGHqfGtKE", "Usborne — The Gingerbread Man", "전래동화를 애니메이션으로 읽어 줘요.", "리더스"),
 ("JK3pwpIAGQU", "Usborne — Whale Tells a Tale", "2분대 짧은 이야기라 하루 한 편으로 좋아요.", "리더스"),
 ("GLzna0Hrsco", "Scholastic — The Little Red Hen", "반복 구조라 따라 읽기 좋은 전래동화예요.", "리더스"),
 ("BVhT45lRsW8", "Vooks — Hiku the Penguin", "겨울 펭귄 이야기를 노래처럼 읽어 줘요.", "낭독그림책"),
 ("7ojVd_kJdxI", "Vooks — Pierre the Penguin", "펭귄의 수영복 이야기로 사실 정보도 얻어요.", "낭독그림책"),
],
}

added, skipped = {}, {}
for topic, items in NEW.items():
    have = {it["vid"] for it in sel[topic]}
    added[topic] = []
    for vid, label, why, tag in items:
        if vid in have:
            skipped.setdefault(topic, []).append(vid)
            continue
        sel[topic].append({"vid": vid, "label": label, "why": why, "tag": tag})
        have.add(vid)
        added[topic].append(vid)

SEL.write_text(json.dumps(sel, ensure_ascii=False, indent=1), encoding="utf-8")
print({k: len(v) for k, v in sel.items()}, "total", sum(len(v) for v in sel.values()))
print("added", {k: len(v) for k, v in added.items()}, "skipped", skipped)
