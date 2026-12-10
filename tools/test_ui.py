import json, pathlib
from playwright.sync_api import sync_playwright

OUT = pathlib.Path("/workspace/work/kids-english-plus/screenshots")
OUT.mkdir(exist_ok=True)
BASE = "http://127.0.0.1:8819/index.html"
report = {}

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                        is_mobile=True, has_touch=True, locale="ko-KR")
    pg = ctx.new_page()
    errs = []
    pg.on("console", lambda m: errs.append(m.type + ": " + m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    pg.goto(BASE, wait_until="networkidle")
    pg.wait_for_timeout(700)

    # 1) 홈
    pg.screenshot(path=str(OUT / "01-home.png"))
    report["cards_phonics"] = pg.locator(".card").count()
    report["tab_labels"] = pg.locator(".tab").all_inner_texts()

    # 2) 카드 하나가 다 보이게 스크롤
    pg.locator(".card").first.scroll_into_view_if_needed()
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / "02-card.png"))

    # 3) 즐겨찾기 (하트)
    pg.locator(".card .fav").first.click()
    pg.wait_for_timeout(300)
    report["fav_after_click"] = pg.evaluate("JSON.parse(localStorage.getItem('kep:favs'))")
    report["fav_pressed"] = pg.locator(".card .fav").first.get_attribute("aria-pressed")

    # 4) 봤어요 체크
    pg.locator(".card .mini.primary").first.click()
    pg.wait_for_timeout(300)
    report["done_after_click"] = pg.evaluate("JSON.parse(localStorage.getItem('kep:done'))")

    # 5) 인라인 플레이어 열기
    pg.locator(".card .thumb").first.click()
    pg.wait_for_timeout(2500)
    iframe = pg.locator("#player iframe")
    report["sheet_open"] = pg.locator("#sheet.on").count() == 1
    report["iframe_src"] = iframe.get_attribute("src") if iframe.count() else None
    report["recent"] = pg.evaluate("JSON.parse(localStorage.getItem('kep:recent'))")
    pg.screenshot(path=str(OUT / "03-player.png"))
    # iframe 내부에 유튜브 문서가 실제로 로드됐는지
    fr = pg.frames
    report["frames"] = [f.url[:80] for f in fr]

    # 6) 시트에서 즐겨찾기/봤어요 상태 확인 후 닫기
    report["sheet_fav_pressed"] = pg.locator("#sheetFav").get_attribute("aria-pressed")
    report["sheet_done_pressed"] = pg.locator("#sheetDone").get_attribute("aria-pressed")
    pg.locator("#sheetClose").click()
    pg.wait_for_timeout(400)
    report["sheet_closed"] = pg.locator("#sheet.on").count() == 0

    # 7) 수개념 탭
    pg.locator('.tab[data-topic="math"]').click()
    pg.wait_for_timeout(600)
    report["cards_math"] = pg.locator(".card").count()
    report["head_math"] = pg.locator("#head h2").inner_text()
    pg.screenshot(path=str(OUT / "04-math.png"))

    # 8) 태그 칩 필터
    pg.locator('.chip[data-tag="곱셈"]').click()
    pg.wait_for_timeout(400)
    report["cards_math_mult"] = pg.locator(".card").count()
    pg.screenshot(path=str(OUT / "05-chip.png"))

    # 9) 즐겨찾기 보기
    pg.locator('.save[data-view="fav"]').click()
    pg.wait_for_timeout(500)
    report["fav_view_cards"] = pg.locator(".card").count()
    report["fav_view_head"] = pg.locator("#head h2").inner_text()
    pg.screenshot(path=str(OUT / "06-fav.png"))

    # 10) 오늘 본
    pg.locator('.save[data-view="done"]').click()
    pg.wait_for_timeout(500)
    report["done_view_cards"] = pg.locator(".card").count()
    pg.screenshot(path=str(OUT / "07-done.png"))

    # 11) 검색
    pg.locator('.save[data-view="done"]').click()  # 해제
    pg.fill("#q", "넘버블럭스")
    pg.wait_for_timeout(700)
    report["search_cards"] = pg.locator(".card").count()
    report["search_head"] = pg.locator("#head h2").inner_text()
    pg.screenshot(path=str(OUT / "08-search.png"))
    pg.fill("#q", "ORT")
    pg.wait_for_timeout(700)
    report["search_ort"] = pg.locator(".card").count()

    # 12) 5개 탭 전부 확인
    per = {}
    for t in ["phonics", "math", "science", "story", "readers"]:
        pg.fill("#q", "")
        pg.wait_for_timeout(300)
        pg.locator('.tab[data-topic="%s"]' % t).click()
        pg.wait_for_timeout(450)
        per[t] = pg.locator(".card").count()
    report["per_tab_cards"] = per
    pg.locator('.tab[data-topic="readers"]').click()
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / "09-readers.png"))

    # 13) 데스크톱 폭
    pg.set_viewport_size({"width": 900, "height": 1000})
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / "10-desktop.png"))

    report["console_errors"] = errs[:8]
    b.close()

print(json.dumps(report, ensure_ascii=False, indent=1))
