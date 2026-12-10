# 투아이 초등 영어영상 (kids-english-plus)

6세 ~ 초등을 위한 **5대 주제 영어영상 추천 PWA**.
파닉스 · 수개념 · 과학실험 · 스토리 · 리더스 — 공식 채널 영상 70편, 앱 안에서 바로 재생됩니다.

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
| `tools/verify.py` | 전 영상 YouTube oEmbed 200 검증 → `tools/verified.json` |
| `tools/make_icons.py` | 아이콘 생성 |
| `tools/test_ui.py` | Playwright로 탭·검색·즐겨찾기·플레이어 동작 검증 |

## 다시 빌드하기

```bash
python3 tools/verify.py      # 영상 임베드 가능 여부 재검증 (oEmbed 200)
python3 build.py             # index.html 생성
```

## 기능

- 5개 주제 탭 + 주제별 태그 칩 필터 (블렌딩 / 사이트워드 / 곱셈 / 분수 / 실험 / ORT …)
- 검색: 한글 시리즈명(넘버블럭스·알파블록스·옥스포드 리딩트리), 영문 제목, 채널, 태그 모두 검색
- 카드 클릭 → 앱 안 인라인 유튜브 플레이어 (같은 주제 이어 보기 3편 추천)
- ❤️ 즐겨찾기 · 🕘 최근 본 영상 · ✅ 오늘 본 영상 (기기 `localStorage`에만 저장)
- 홈 화면에 설치 가능한 PWA (오프라인에서도 목록은 열림)

## 배포

GitHub Pages 기준. 저장소 `hellobaniel-boop/kids-english-plus` 의 `main` 루트에 그대로 올리면
`https://hellobaniel-boop.github.io/kids-english-plus/` 로 열립니다. (`.nojekyll` 포함)

## 데이터 출처

- 영상: 유튜브 공식 채널 (Alphablocks, Numberblocks, Scratch Garden, SciShow Kids, Oxford Owl, Ladybird Readers, PBS KIDS, Storyline Online, Brightly Storytime 등)
- 임베드 가능 여부: `https://www.youtube.com/oembed?url=...&format=json` **HTTP 200** 전수 확인 (2026-12-10)
- 전체 목록: `영어영상_리스트.md`
