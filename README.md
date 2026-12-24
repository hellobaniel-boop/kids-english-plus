# 투아이 초등 영어영상 (kids-english-plus)

6세 ~ 초등을 위한 **5대 주제 영어영상 추천 PWA**.
파닉스 · 수개념 · 과학실험 · 스토리 · 리더스 — 공식 채널 영상 **370편**, 앱 안에서 바로 재생됩니다.
- **파닉스 73편 = 6단계 세트** (1 음가 → 2 단모음·CVC → 3 블렌딩 → 4 매직E·장모음 → 5 이중자음·모음 → 6 사이트워드)
- **스토리 67편 = 시리즈별 칩** (페파피그·개비의 돌하우스·블루이·리틀베어·퍼핀락·아서·매직스쿨버스·조지·베렌스타인·스토리라인 온라인·북스·그림책 낭독·역사)
- **과학 69편** — `에밀리 원더랩`·`마크로버(CrunchLabs)` 칩 + Homeschool Pop · Learn Bright · FreeSchool · TED-Ed

## 구성

| 파일 | 설명 |
|---|---|
| `index.html` | 앱 본체 (데이터 인라인 주입된 빌드 결과물) |
| `_template.html` | 화면 템플릿 (`__DATA__` 자리에 데이터가 들어감) |
| `build.py` | `tools/selection.json` + `tools/verified.json` → `index.html` 빌드 |
| `manifest.webmanifest` | PWA 매니페스트 (`투아이 초등 영어영상` / `초등 영어영상`) |
| `sw.js` | 서비스워커 (앱 껍데기만 캐시, 유튜브 영상은 캐시하지 않음) |
| `icon-192.png`, `icon-512.png`, `apple-touch-icon.png`, `icon-maskable-512.png` | 앱 아이콘 |
| `tools/harvest.py` | 유튜브 검색 결과에서 후보 영상 수집 |
| `tools/selection.json` | 사람이 고른 후보 + 한글 제목·추천 이유·태그 |
| `tools/add_batch2.py` | 2026-12-10 2차 보강(110편) 선정본 병합 스크립트 |
| `candidates_v2_*.json` | 2차 보강 후보 수집 결과 (주제별) |
| `tools/verify_all.py` | 전 영상 YouTube oEmbed 200 검증(재개 가능) → `tools/verified.json` |
| `tools/cards.json` | 🎴 Card Game 카드 세트 (페파피그 12편 × Words 5 · Phrases 3 · Questions 2 = 120장, 한글 번역 0건) |
| `tools/verify_cards.py` | 카드 데이터 전수 검사 (한글 0건 · 개수 규칙 · index.html 인라인 데이터) |
| `tools/test_ui_v4.py` | Playwright 검수: Card Game 동작 + 기존 기능 회귀 (390×844 · 1024×768) |
| `fonts/` | 카드 놀이용 Pretendard woff2 3종 (오프라인 캐시 포함) |
| `tools/make_list.py` | `영어영상_리스트.md` 생성 |
| `tools/make_icons.py` | 아이콘 생성 |
| `tools/test_ui.py` | Playwright로 탭·검색·즐겨찾기·플레이어 동작 검증 |

## 다시 빌드하기

```bash
python3 tools/verify_all.py  # 영상 임베드 가능 여부 재검증 (oEmbed 200)
python3 tools/make_list.py   # 목록 마크다운 생성
python3 tools/verify_cards.py # 🎴 카드 데이터 한글 0건·구성 검사 (build 안에서도 자동 검사)
python3 build.py             # index.html 생성
LD_LIBRARY_PATH=/workspace/.chromedeps/usr/lib/x86_64-linux-gnu python3 tools/test_ui_v4.py  # UI 검수 + 스크린샷
```

## 기능

- 5개 주제 탭 + 주제별 칩 필터 (파닉스 6단계 / 스토리 시리즈 / 에밀리 원더랩 / 분수 / ORT …)
- 검색: 한글 시리즈명(넘버블럭스·알파블록스·옥스포드 리딩트리), 영문 제목, 채널, 태그 모두 검색
- 카드 클릭 → 앱 안 인라인 유튜브 플레이어 (같은 주제 이어 보기 3편 추천)
- 🎴 **Card Game (1차: 페파피그 12편)** — 영상 시청 → 카드 놀이 → `🔁 Watch Again` 루프
  - `Words`(그림+단어 5장) · `Phrases`(짧은 문장 3장) · `Questions`(질문+힌트 답 2장) = 편당 10장, 총 120장
  - `Hide`/`Show`(그림만 보고 말해 본 뒤 공개) · `▶ 5s`(5초 카운트다운 + 부드러운 벨·체크) · `🔊 Listen`(Web Speech API, **`en-US` 북미 음성 고정**, `rate 0.9`) · `‹ Prev` / `Next ›`
  - 마지막 카드 → `Great job!` + `🔁 Watch Again`(그 영상 다시 열기) + `Play Again`
  - **한글 해석·번역 0건** — 카드·버튼·힌트 모두 그림 + 영어만 (`tools/verify_cards.py`로 전수 검사)
  - 진입: 영상 카드의 `🎴 Cards` 버튼 · 플레이어 시트의 `🎴 Card Game` · 상단 `🎴 Card Game` 칩(허브 12세트) · 스토리 헤더 배너
- ❤️ 즐겨찾기 · 🕘 최근 본 영상 · ✅ 오늘 본 영상 (기기 `localStorage`에만 저장)
- 홈 화면에 설치 가능한 PWA (오프라인에서도 목록은 열림)

## 배포

GitHub Pages 기준. 저장소 `hellobaniel-boop/kids-english-plus` 의 `main` 루트에 그대로 올리면
`https://hellobaniel-boop.github.io/kids-english-plus/` 로 열립니다. (`.nojekyll` 포함)

## 데이터 출처

- 영상: 유튜브 공식 채널 (Alphablocks, Numberblocks, Scratch Garden, SciShow Kids, Oxford Owl, Ladybird Readers, PBS KIDS, Storyline Online, Brightly Storytime 등)
- 임베드 가능 여부: `https://www.youtube.com/oembed?url=...&format=json` **HTTP 200** 전수 확인 (2026-12-19, 370편 전부 200)
- 2차 보강(2026-12-10): Alphablocks·Nessy·LeapFrog·Numberblocks·Numberjacks·Numberock·Math Antics·SciShow Kids·Mystery Science·Crash Course Kids·Nat Geo Kids·PBS KIDS(Arthur)·The Magic School Bus·Curious George·Berenstain Bears·Storyline Online·Vooks·Brightly Storytime·Scholastic·Oxford Owl·Ladybird·Usborne·HarperKids·Bob Books
- 3차 보강(2026-12-19): Mark Rober / CrunchLabs 공식 채널 과학·공학 실험 10편 추가 (`마크로버` 칩)
- 전체 목록: `영어영상_리스트.md`
