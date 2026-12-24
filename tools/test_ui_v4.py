#!/usr/bin/env python3
"""🎴 Card Game UI 검수 (Playwright headless Chromium)
- 모바일 390×844 / 태블릿 1024×768
- 카드 열기 · Words/Phrases/Questions 탭 · Hide/Show · 5s 타이머 · 🔊 TTS(en-US) · Watch Again
- 기존 기능(5탭 · 검색 · 즐겨찾기 · 오늘 봤어요 · 플레이어 · Card Game 허브) 회귀 확인
"""
import json, pathlib, threading, http.server, socketserver, functools, sys

ROOT = pathlib.Path("/workspace/work/kids-english-plus")
OUT = ROOT / "screenshots" / "cards"
OUT.mkdir(parents=True, exist_ok=True)
PORT = 8828
HANGUL = __import__("re").compile(r"[\uac00-\ud7a3\u3131-\u318e]")

class Q(socketserver.TCPServer):
    allow_reuse_address = True


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = Q(("127.0.0.1", PORT), functools.partial(Quiet, directory=str(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()

from playwright.sync_api import sync_playwright

BASE = f"http://127.0.0.1:{PORT}/index.html"
report = {"checks": {}, "shots": []}
fails = []


def ok(name, cond, detail=None):
    report["checks"][name] = cond if detail is None else {"ok": bool(cond), "detail": detail}
    if not cond:
        fails.append(f"{name}: {detail}")


MOCK_VOICES = r"""
(() => {
  window.__spoken = [];
  window.__fakeVoices = [
    { name: 'Daniel', lang: 'en-GB', localService: true, default: false, voiceURI: 'Daniel' },
    { name: 'Karen', lang: 'en-AU', localService: true, default: false, voiceURI: 'Karen' },
    { name: 'Serena', lang: 'en-GB', localService: true, default: false, voiceURI: 'Serena' },
    { name: 'Samantha', lang: 'en-US', localService: true, default: false, voiceURI: 'Samantha' },
    { name: 'Google US English', lang: 'en_US', localService: false, default: false, voiceURI: 'Google US English' },
    { name: 'Alex', lang: 'en-US', localService: true, default: false, voiceURI: 'Alex' }
  ];
  try {
    const ss = window.speechSynthesis;
    // fake voices are plain objects -> replace the Utterance class so u.voice accepts them
    window.SpeechSynthesisUtterance = class {
      constructor(t) { this.text = t; this.lang = ''; this.rate = 1; this.pitch = 1; this.voice = null; }
    };
    ss.getVoices = () => window.__fakeVoices;
    ss.speak = (u) => { window.__spoken.push({ text: u.text, lang: u.lang, voice: u.voice ? u.voice.name : null, voiceLang: u.voice ? u.voice.lang : null, rate: u.rate }); };
    ss.cancel = () => {};
  } catch (e) { window.__mockErr = String(e); }
})();
"""


def attach(pg, errs):
    pg.on("console", lambda m: errs.append(m.type + ": " + m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))


def no_hangul(txt):
    return len(HANGUL.findall(txt or "")) == 0


with sync_playwright() as p:
    b = p.chromium.launch()

    # ------------------------------------------------------------------ 모바일 390×844
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                        is_mobile=True, has_touch=True, locale="ko-KR")
    ctx.add_init_script(MOCK_VOICES)
    pg = ctx.new_page()
    errs = []
    attach(pg, errs)
    pg.goto(BASE, wait_until="domcontentloaded")
    pg.wait_for_timeout(1200)

    # 기존: 홈
    report["home_stats"] = pg.locator("#stats").inner_text().replace("\n", " | ")
    ok("home.tabs==5", pg.locator(".tab").count() == 5, pg.locator(".tab").all_inner_texts())
    ok("home.videos==370", pg.evaluate("DATA.videos.length") == 370)
    ok("home.cardsMeta", pg.evaluate("DATA.cardMeta.sets") == 12 and pg.evaluate("DATA.cardMeta.cards") == 120)
    ok("home.saveChip", "Card Game" in pg.locator("#saves").inner_text(), pg.locator("#saves").inner_text().replace("\n", "|"))
    report["perTopic"] = pg.evaluate("DATA.stats.perTopic")
    ok("home.perTopic", report["perTopic"] == {"phonics": 73, "math": 54, "science": 69, "story": 127, "readers": 47}, report["perTopic"])
    ok("home.phonicsCards==73", pg.locator(".card").count() == 73)
    ok("home.ttsVoiceAtLoad", pg.evaluate("window.__ttsVoice && window.__ttsVoice.name") == "Google US English", pg.evaluate("window.__ttsVoice"))

    # 스토리 탭 → 페파피그 카드에 🎴 Cards 버튼 12개
    pg.locator('.tab[data-topic="story"]').click()
    pg.wait_for_timeout(400)
    ok("story.cards==127", pg.locator(".card").count() == 127)
    ok("story.banner", pg.locator(".cg-banner").count() == 1, pg.locator(".cg-banner").inner_text() if pg.locator(".cg-banner").count() else None)
    ok("story.peppaCards12", pg.locator(".cgbtn[data-cards]").count() == 12, pg.locator(".cgbtn").count())
    report["story_chips"] = pg.locator("#chips .chip").all_inner_texts()

    # 다른 시리즈(블루이)에는 카드 버튼이 없어야 (1차 범위 = 페파피그)
    pg.locator('.chip[data-tag="블루이"]').click()
    pg.wait_for_timeout(300)
    ok("bluey.noCardsBtn", pg.locator(".cgbtn[data-cards]").count() == 0 and pg.locator(".cg-banner").count() == 0)
    pg.locator('.chip[data-tag="페파피그"]').click()
    pg.wait_for_timeout(300)
    ok("peppa.cards12", pg.locator(".card").count() == 12 and pg.locator(".cgbtn[data-cards]").count() == 12)

    # 첫 카드(마트 장보기) → 🎴 Cards
    pg.locator('.cgbtn[data-cards="uDiZzAxCLCc"]').click()
    pg.wait_for_timeout(500)
    ok("cg.open", pg.locator("#cg").evaluate("el => el.classList.contains('on')"))
    ok("cg.badge 1/5", pg.locator("#cgBadge").inner_text() == "1/5", pg.locator("#cgBadge").inner_text())
    ok("cg.word1", pg.locator("#cgText").inner_text() == "market" and pg.locator("#cgPic").inner_text() == "🛒",
       [pg.locator("#cgText").inner_text(), pg.locator("#cgPic").inner_text()])
    ok("cg.overlayNoHangul", no_hangul(pg.locator("#cg").inner_text()), HANGUL.findall(pg.locator("#cg").inner_text())[:10])
    # 레이아웃: 오버레이 안에서 잘림 없음
    box = pg.evaluate("""() => { const c = document.getElementById('cgCard').getBoundingClientRect();
        const t = document.getElementById('cgCtrls').getBoundingClientRect();
        const p = document.getElementById('cgPic').getBoundingClientRect();
        return {card:[Math.round(c.left),Math.round(c.top),Math.round(c.right),Math.round(c.bottom)],
                ctrls:[Math.round(t.top),Math.round(t.bottom)], pic:Math.round(p.width),
                sw: document.documentElement.scrollWidth, iw: window.innerWidth}; }""")
    report["mobile_words_layout"] = box
    ok("cg.mobileNoClip", box["card"][0] >= 0 and box["card"][2] <= 390 and box["card"][3] <= box["ctrls"][0] and box["ctrls"][1] <= 844,
       box)
    ok("cg.mobilePicBig", box["pic"] >= 200, box["pic"])
    shot = OUT / "01-mobile-390x844-words.png"
    pg.screenshot(path=str(shot)); report["shots"].append(str(shot))

    # 🔊 Listen → en-US · Google US English · rate 0.9
    pg.locator("#cgListen").click()
    pg.wait_for_timeout(250)
    sp = pg.evaluate("window.__spoken[window.__spoken.length-1]")
    report["speak_word"] = sp
    ok("tts.word", sp and sp["text"] == "market" and sp["lang"] == "en-US" and sp["voice"] == "Google US English" and sp["voiceLang"] in ("en_US", "en-US") and sp["rate"] == 0.9, sp)

    # Hide / Show
    pg.locator("#cgHide").click()
    pg.wait_for_timeout(250)
    ok("cg.hide", pg.locator("#cgCard").evaluate("el => el.classList.contains('cg-locked')") and pg.locator("#cgHide").inner_text() == "Show",
       pg.locator("#cgHide").inner_text())
    ok("cg.locktip", "Tap to reveal" in pg.locator("#cgCard").inner_text())
    shot_hide = OUT / "01b-mobile-390x844-hidden.png"
    pg.screenshot(path=str(shot_hide)); report["shots"].append(str(shot_hide))
    pg.locator("#cgHide").click()
    pg.wait_for_timeout(150)
    ok("cg.show", not pg.locator("#cgCard").evaluate("el => el.classList.contains('cg-locked')") and pg.locator("#cgHide").inner_text() == "Hide")

    # ▶ 5s 타이머: 카운트다운 → ✓ → 텍스트 자동 공개
    pg.locator("#cgHide").click()  # 다시 숨김 상태로 두고 타이머 완료 시 자동 공개 확인
    pg.wait_for_timeout(150)
    pg.locator("#cgTimer").click()
    pg.wait_for_timeout(1500)
    mid = pg.locator("#cgTimer .lab").inner_text()
    ok("cg.timer.running", pg.locator("#cgTimer").evaluate("el => el.classList.contains('run')") and mid in ("4s", "3s", "2s", "1s"), mid)
    pg.wait_for_function("document.querySelector('#cgTimer .lab').textContent === '✓'", timeout=6000)
    ok("cg.timer.done", pg.locator("#cgTimer").evaluate("el => el.classList.contains('done')"))
    ok("cg.timer.autoReveal", not pg.locator("#cgCard").evaluate("el => el.classList.contains('cg-locked')"))
    pg.wait_for_function("document.querySelector('#cgTimer .lab').textContent.includes('5s')", timeout=3000)
    ok("cg.timer.reset", pg.locator("#cgTimer .lab").inner_text() == "▶ 5s", pg.locator("#cgTimer .lab").inner_text())

    # Next / Prev
    pg.locator("#cgNext").click(); pg.wait_for_timeout(300)
    ok("cg.next2", pg.locator("#cgBadge").inner_text() == "2/5" and pg.locator("#cgText").inner_text() == "apple",
       [pg.locator("#cgBadge").inner_text(), pg.locator("#cgText").inner_text()])
    ok("cg.quizPersists", pg.locator("#cgCard").evaluate("el => el.classList.contains('cg-locked')"))
    pg.locator("#cgCard").click(); pg.wait_for_timeout(150)   # 카드 탭으로 공개
    ok("cg.tapReveal", not pg.locator("#cgCard").evaluate("el => el.classList.contains('cg-locked')"))
    pg.locator("#cgHide").click(); pg.wait_for_timeout(100)    # 현재 카드 숨김
    pg.locator("#cgPrev").click(); pg.wait_for_timeout(300)
    ok("cg.prev1", pg.locator("#cgBadge").inner_text() == "1/5" and pg.locator("#cgText").inner_text() == "market")
    ok("cg.prevDisabled", pg.locator("#cgPrev").is_disabled())

    # Phrases 탭
    pg.locator('.cg-tab[data-cg-tab="phrases"]').click(); pg.wait_for_timeout(350)
    ok("cg.phrases", pg.locator("#cgBadge").inner_text() == "1/3" and pg.locator("#cgText").inner_text() == "Let's go to the market!",
       [pg.locator("#cgBadge").inner_text(), pg.locator("#cgText").inner_text()])
    pg.locator("#cgListen").click(); pg.wait_for_timeout(200)
    sp2 = pg.evaluate("window.__spoken[window.__spoken.length-1]")
    ok("tts.phrase", sp2["text"] == "Let's go to the market!" and sp2["lang"] == "en-US" and sp2["voice"] == "Google US English", sp2)
    pg.locator("#cgNext").click(); pg.wait_for_timeout(250)
    pg.locator("#cgNext").click(); pg.wait_for_timeout(250)
    ok("cg.phrases3", pg.locator("#cgBadge").inner_text() == "3/3", pg.locator("#cgBadge").inner_text())
    pg.locator("#cgNext").click(); pg.wait_for_timeout(350)
    ok("cg.phrasesDone", pg.locator("#cgDone").is_visible() and "3 / 3 cards" in pg.locator("#cgDoneSub").inner_text(),
       pg.locator("#cgDoneSub").inner_text())
    ok("cg.doneNoHangul", no_hangul(pg.locator("#cg").inner_text()))
    pg.locator("#cgPlay").click(); pg.wait_for_timeout(300)
    ok("cg.playAgain", pg.locator("#cgBadge").inner_text() == "1/3" and pg.locator("#cgDone").is_hidden())

    # Questions 탭 (그림 → 질문 + A. 답)
    pg.locator('.cg-tab[data-cg-tab="questions"]').click(); pg.wait_for_timeout(350)
    ok("cg.questions", pg.locator("#cgBadge").inner_text() == "1/2" and pg.locator("#cgText").inner_text() == "What do we buy at the market?" and pg.locator("#cgAns").inner_text() == "A. Fruit and bread!",
       [pg.locator("#cgBadge").inner_text(), pg.locator("#cgText").inner_text(), pg.locator("#cgAns").inner_text()])
    shot2 = OUT / "02-mobile-390x844-questions.png"
    pg.screenshot(path=str(shot2)); report["shots"].append(str(shot2))
    pg.locator("#cgListen").click(); pg.wait_for_timeout(200)
    sp3 = pg.evaluate("window.__spoken[window.__spoken.length-1]")
    ok("tts.question", sp3["text"] == "What do we buy at the market?" and sp3["lang"] == "en-US", sp3)

    # 마지막 카드 → 완료 화면 → 🔁 Watch Again → 영상 시트
    pg.locator("#cgNext").click(); pg.wait_for_timeout(250)
    pg.locator("#cgNext").click(); pg.wait_for_timeout(400)
    ok("cg.done2", pg.locator("#cgDone").is_visible() and "2 / 2 cards" in pg.locator("#cgDoneSub").inner_text(), pg.locator("#cgDoneSub").inner_text())
    shot3 = OUT / "03-mobile-390x844-done.png"
    pg.screenshot(path=str(shot3)); report["shots"].append(str(shot3))
    pg.locator("#cgWatch").click(); pg.wait_for_timeout(600)
    ok("watchAgain.sheetOn", pg.locator("#sheet").evaluate("el => el.classList.contains('on')") and not pg.locator("#cg").evaluate("el => el.classList.contains('on')"))
    src = pg.locator("#player iframe").get_attribute("src") or ""
    ok("watchAgain.iframe", "youtube.com/embed/uDiZzAxCLCc" in src, src)
    ok("sheet.cardsBtn", pg.locator("#sheetCards").is_visible())
    pg.locator("#sheetCards").click(); pg.wait_for_timeout(500)
    ok("sheet.cardsBtnOpens", pg.locator("#cg").evaluate("el => el.classList.contains('on')") and pg.locator("#cgText").inner_text() == "market")
    pg.locator("#cgClose").click(); pg.wait_for_timeout(300)
    ok("cg.close", not pg.locator("#cg").evaluate("el => el.classList.contains('on')") and not pg.locator("#sheet").evaluate("el => el.classList.contains('on')"))
    ok("cg.closeRestoresScroll", pg.evaluate("document.body.style.overflow") == "")

    # Card Game 허브 (상단 칩)
    pg.locator('.save[data-view="cards"]').click(); pg.wait_for_timeout(400)
    ok("hub.head", "12 sets" in pg.locator("#head").inner_text(), pg.locator("#head").inner_text().replace("\n", " | "))
    ok("hub.sets12", pg.locator(".cgset").count() == 12, pg.locator(".cgset").count())
    hub_txt = pg.locator("#list").inner_text()
    ok("hub.englishOnly", no_hangul(hub_txt), HANGUL.findall(hub_txt)[:10])
    report["hub_titles"] = pg.locator(".cgset h3").all_inner_texts()
    shot4 = OUT / "04-mobile-390x844-hub.png"
    pg.screenshot(path=str(shot4)); report["shots"].append(str(shot4))
    pg.locator('.cgset[data-vid="ctsGpMmVqO8"] [data-cards]').click(); pg.wait_for_timeout(400)
    ok("hub.openSet", pg.locator("#cgBadge").inner_text() == "1/5" and pg.locator("#cgText").inner_text() == "rabbit",
       [pg.locator("#cgBadge").inner_text(), pg.locator("#cgText").inner_text()])
    pg.keyboard.press("ArrowRight"); pg.wait_for_timeout(250)
    ok("cg.keyboardRight", pg.locator("#cgBadge").inner_text() == "2/5")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(250)
    ok("cg.escape", not pg.locator("#cg").evaluate("el => el.classList.contains('on')"))

    # 스토리 배너 → 허브
    pg.locator('.tab[data-topic="story"]').click(); pg.wait_for_timeout(350)
    pg.locator(".cg-banner").click(); pg.wait_for_timeout(350)
    ok("banner.hub", pg.locator(".cgset").count() == 12)

    # 기존 기능 회귀: 검색 · 재생 · 즐겨찾기 · 오늘 봤어요
    pg.locator('.tab[data-topic="phonics"]').click(); pg.wait_for_timeout(300)
    pg.locator("#q").fill("넘버블럭스"); pg.wait_for_timeout(450)
    ok("search", pg.locator(".card").count() > 0, pg.locator(".card").count())
    pg.locator("#clr").click(); pg.wait_for_timeout(300)
    first = pg.locator(".card .thumb").first
    first.click(); pg.wait_for_timeout(600)
    ok("player.open", pg.locator("#sheet").evaluate("el => el.classList.contains('on')") and pg.locator("#player iframe").count() == 1)
    ok("player.noCardsBtnOnPhonics", pg.locator("#sheetCards").is_hidden())
    pg.locator("#sheetDone").click(); pg.wait_for_timeout(300)
    pg.locator("#sheetFav").click(); pg.wait_for_timeout(300)
    pg.locator("#sheetClose").click(); pg.wait_for_timeout(300)
    ok("doneFav", pg.evaluate("JSON.parse(localStorage.getItem('kep:favs')).length") == 1 and pg.evaluate("Object.values(JSON.parse(localStorage.getItem('kep:done')))[0].length") == 1)

    # TTS 방어: en-GB / en-AU 만 있을 때는 voice 를 비우고(null) lang=en-US 유지
    tts_guard = pg.evaluate("""() => {
      const ss = window.speechSynthesis, orig = ss.getVoices;
      ss.getVoices = () => window.__fakeVoices.filter(v => /en-(GB|AU)/i.test(v.lang));
      ss.dispatchEvent(new Event('voiceschanged'));
      const onlyGbAu = window.__ttsVoice;
      ss.getVoices = orig; ss.dispatchEvent(new Event('voiceschanged'));
      return { onlyGbAu, restored: window.__ttsVoice, listeners: typeof ss.addEventListener };
    }""")
    report["tts_guard"] = tts_guard
    ok("tts.noGbAu", tts_guard["onlyGbAu"] is None and tts_guard["restored"] and tts_guard["restored"]["name"] == "Google US English", tts_guard)

    real_errs = [e for e in errs if ("youtube" not in e and "ytimg" not in e and "googlevideo" not in e and "ERR_" not in e and "Failed to load resource" not in e)]
    report["mobile_console_errors"] = real_errs
    ok("mobile.noConsoleErrors", len(real_errs) == 0, real_errs[:5])
    ctx.close()

    # ------------------------------------------------------------------ 태블릿 1024×768
    ctx2 = b.new_context(viewport={"width": 1024, "height": 768}, device_scale_factor=1, locale="ko-KR")
    ctx2.add_init_script(MOCK_VOICES)
    pg2 = ctx2.new_page()
    errs2 = []
    attach(pg2, errs2)
    pg2.goto(BASE, wait_until="domcontentloaded")
    pg2.wait_for_timeout(1000)
    pg2.locator('.tab[data-topic="story"]').click(); pg2.wait_for_timeout(300)
    pg2.locator('.cgbtn[data-cards="uDiZzAxCLCc"]').click(); pg2.wait_for_timeout(500)
    box2 = pg2.evaluate("""() => { const c = document.getElementById('cgCard').getBoundingClientRect();
        const t = document.getElementById('cgCtrls').getBoundingClientRect();
        const p = document.getElementById('cgPic').getBoundingClientRect();
        const tx = document.getElementById('cgText');
        return {card:[Math.round(c.left),Math.round(c.top),Math.round(c.right),Math.round(c.bottom)],
                ctrls:[Math.round(t.top),Math.round(t.bottom)], pic:Math.round(p.width),
                textSize:getComputedStyle(tx).fontSize, sw: document.documentElement.scrollWidth, iw: window.innerWidth}; }""")
    report["tablet_words_layout"] = box2
    ok("tablet.noClip", box2["card"][0] >= 0 and box2["card"][2] <= 1024 and box2["card"][3] <= box2["ctrls"][0] and box2["ctrls"][1] <= 768 and box2["sw"] <= box2["iw"], box2)
    shot5 = OUT / "05-tablet-1024x768-words.png"
    pg2.screenshot(path=str(shot5)); report["shots"].append(str(shot5))
    pg2.locator('.cg-tab[data-cg-tab="phrases"]').click(); pg2.wait_for_timeout(400)
    shot6 = OUT / "06-tablet-1024x768-phrases.png"
    pg2.screenshot(path=str(shot6)); report["shots"].append(str(shot6))
    pg2.locator('.cg-tab[data-cg-tab="questions"]').click(); pg2.wait_for_timeout(400)
    shot7 = OUT / "07-tablet-1024x768-questions.png"
    pg2.screenshot(path=str(shot7)); report["shots"].append(str(shot7))
    ok("tablet.overlayNoHangul", no_hangul(pg2.locator("#cg").inner_text()))
    real_errs2 = [e for e in errs2 if ("youtube" not in e and "ytimg" not in e and "googlevideo" not in e and "ERR_" not in e and "Failed to load resource" not in e)]
    report["tablet_console_errors"] = real_errs2
    ok("tablet.noConsoleErrors", len(real_errs2) == 0, real_errs2[:5])
    ctx2.close()

    b.close()

report["fails"] = fails
(ROOT / "screenshots" / "cards" / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: v for k, v in report.items() if k not in ("checks",)}, ensure_ascii=False, indent=1)[:4000])
print("\nCHECKS:", sum(1 for v in report["checks"].values() if (v is True or (isinstance(v, dict) and v.get("ok")))), "/", len(report["checks"]))
if fails:
    print("FAILS:")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("ALL PASS")
