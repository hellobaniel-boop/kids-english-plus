import json, pathlib, threading, http.server, socketserver, functools, sys

ROOT = pathlib.Path("/workspace/work/kids-english-plus")
OUT = ROOT / "screenshots"
OUT.mkdir(exist_ok=True)
PORT = 8827

Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
class Q(socketserver.TCPServer):
    allow_reuse_address = True
srv = Q(("127.0.0.1", PORT), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()

from playwright.sync_api import sync_playwright

BASE = f"http://127.0.0.1:{PORT}/index.html"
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
    pg.wait_for_timeout(600)

    report["stats"] = pg.locator("#stats").inner_text().replace("\n", " | ")
    report["tabs"] = pg.locator(".tab").all_inner_texts()
    report["phonics_chips"] = pg.locator("#chips .chip").all_inner_texts()
    report["phonics_cards"] = pg.locator(".card").count()
    report["first_cards"] = pg.locator(".card h3").all_inner_texts()[:4]
    report["first_badges"] = pg.locator(".card .kbd").all_inner_texts()[:4]
    pg.screenshot(path=str(OUT / "v3-01-phonics.png"))

    # STEP 4 칩
    pg.locator('.chip[data-tag="4. 매직E·장모음"]').click()
    pg.wait_for_timeout(400)
    report["step4_cards"] = pg.locator(".card").count()
    report["step4_badges"] = sorted(set(pg.locator(".card .kbd").all_inner_texts()))
    pg.screenshot(path=str(OUT / "v3-02-step4.png"))

    # 스토리: 시리즈 칩
    pg.locator('.tab[data-topic="story"]').click()
    pg.wait_for_timeout(500)
    report["story_chips"] = pg.locator("#chips .chip").all_inner_texts()
    report["story_cards"] = pg.locator(".card").count()
    report["story_first"] = pg.locator(".card h3").all_inner_texts()[:3]
    pg.screenshot(path=str(OUT / "v3-03-story.png"))

    pg.locator('.chip[data-tag="블루이"]').click()
    pg.wait_for_timeout(400)
    report["bluey_cards"] = pg.locator(".card").count()
    pg.screenshot(path=str(OUT / "v3-04-bluey.png"))

    # 과학: 에밀리 칩이 첫 번째
    pg.locator('.tab[data-topic="science"]').click()
    pg.wait_for_timeout(500)
    report["science_chips"] = pg.locator("#chips .chip").all_inner_texts()
    pg.locator('.chip[data-tag="에밀리 원더랩"]').click()
    pg.wait_for_timeout(400)
    report["emily_cards"] = pg.locator(".card").count()
    pg.screenshot(path=str(OUT / "v3-05-emily.png"))

    # 리더스
    pg.locator('.tab[data-topic="readers"]').click()
    pg.wait_for_timeout(400)
    report["readers_cards"] = pg.locator(".card").count()
    pg.screenshot(path=str(OUT / "v3-06-readers.png"))

    # 수학
    pg.locator('.tab[data-topic="math"]').click()
    pg.wait_for_timeout(400)
    report["math_cards"] = pg.locator(".card").count()
    report["math_chips"] = pg.locator("#chips .chip").all_inner_texts()
    pg.screenshot(path=str(OUT / "v3-07-math.png"))

    # 검색: 페파 / 에밀리 / STEP
    for q in ["페파", "에밀리", "블루이"]:
        pg.fill("#q", q)
        pg.wait_for_timeout(600)
        report["search_" + q] = pg.locator(".card").count()
    pg.fill("#q", "")
    pg.wait_for_timeout(500)

    # 플레이어 열기 (파닉스 첫 카드)
    pg.locator('.tab[data-topic="phonics"]').click()
    pg.wait_for_timeout(400)
    pg.locator(".card .thumb").first.click()
    pg.wait_for_timeout(2200)
    report["sheet_open"] = pg.locator("#sheet.on").count() == 1
    report["iframe_src"] = (pg.locator("#player iframe").get_attribute("src") or "")[:90]
    report["sheet_kicker"] = pg.locator("#sheetKicker").inner_text()
    report["upnext"] = pg.locator("#upnext .t").all_inner_texts()[:2]
    pg.screenshot(path=str(OUT / "v3-08-player.png"))
    pg.locator("#sheetClose").click()
    pg.wait_for_timeout(300)

    # 데스크톱
    pg.set_viewport_size({"width": 900, "height": 1000})
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / "v3-09-desktop.png"))

    report["console_errors"] = errs[:6]
    report["total_cards_all_tabs"] = None
    b.close()

srv.shutdown()
print(json.dumps(report, ensure_ascii=False, indent=1))
