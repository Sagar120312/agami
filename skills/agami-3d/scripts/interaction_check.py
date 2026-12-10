"""
interaction_check.py — prove every control on a page actually works by touch,
mouse and keyboard, on a phone and on desktop. Run it after building and after
every change to interactive parts. It fails loudly instead of trusting the code.

    pip install playwright && playwright install chromium
    URL=http://localhost:8000/ python3 interaction_check.py
    (env: CHROME=/path/to/chrome to use an installed browser, OUT=dir for screenshots,
     BLOCK=host1,host2 to fail requests to hosts the test machine can't reach)

What it checks, at 390x844 (touch) and 1440x900 (mouse):

1. HIT TEST: every visible link, button, input, select, textarea, [role=button],
   [role=slider], [role=tab], [tabindex] is scrolled into view and the element
   under its centre must be itself or inside it. Anything else on top (an
   overlay, a sticky bar, a transparent layer, a canvas, a tag) is reported with
   its selector. Elements marked pointer-events:none are skipped here because
   they are expected to be driven by a parent (see 4).
2. TARGET SIZE: on the phone, interactive targets smaller than 44x44 px are
   reported (inline links inside text are exempt).
3. FAKE CONTROLS: things that look clickable but are not (cursor:pointer, or a
   pill/chip with background, border and short text, with no interactive
   element in or around it). Visitors tap them and nothing happens.
4. SLIDERS: every input[type=range] and [role=slider] is dragged for real
   (touch on the phone, mouse on desktop) from 25% to 75% of its track, then
   tapped at 15%. The value must follow each time, and still be there 1.2 s
   later (catches intro animations that fight the visitor). Also tested right
   after scrolling it into view, when reveal and intro animations start.
5. KEYBOARD: each slider gets focus and ArrowRight; the value must change.

Exit code 1 when anything fails, with a list of problems.
"""
import asyncio, os, sys, json
from playwright.async_api import async_playwright

URL = os.environ.get("URL", "http://localhost:8000/")
CHROME = os.environ.get("CHROME")
OUT = os.environ.get("OUT")
BLOCK = [h for h in os.environ.get("BLOCK", "").split(",") if h]   # hosts to fail fast (e.g. a font CDN a sandbox can't reach)

COLLECT = r"""
() => {
  const sel = 'a[href],button,input:not([type=hidden]),select,textarea,[role=button],[role=slider],[role=tab],[tabindex]:not([tabindex="-1"])';
  const vis = (el, anyOpacity) => { const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    return r.width > 1 && r.height > 1 && cs.visibility !== 'hidden' && cs.display !== 'none' && (anyOpacity || +cs.opacity > 0.02) && !el.closest('[inert],[aria-hidden=true]') };
  const path = el => { const p = []; for (let e = el; e && e.nodeType === 1 && p.length < 4; e = e.parentElement) {
      let s = e.tagName.toLowerCase(); if (e.id) { s += '#' + e.id; p.unshift(s); break }
      if (e.classList.length) s += '.' + [...e.classList].slice(0, 2).join('.'); p.unshift(s) } return p.join(' > ') };
  const all = [...document.querySelectorAll(sel)];
  all.forEach((el, i) => el.dataset.icheck = i);
  // invisible controls still take taps, so opacity doesn't hide them from this check
  const items = all.filter(el => !el.disabled && vis(el, true)).map(el => ({ i: +el.dataset.icheck, sel: path(el), tag: el.tagName.toLowerCase(),
    type: el.type || el.getAttribute('role') || '', pe: getComputedStyle(el).pointerEvents, ghostRange: el.type === 'range' && +getComputedStyle(el).opacity < 0.05 && getComputedStyle(el).pointerEvents !== 'none' && el.getBoundingClientRect().height > 40, inText: el.tagName === 'A' && !!el.closest('p,li') && getComputedStyle(el).display === 'inline' }));
  // fake controls
  const fakes = [];
  for (const el of document.querySelectorAll('span,div,li,p,figcaption,small,b,strong,i')) {
    if (el.closest(sel + ',label,summary') || el.querySelector(sel) || !vis(el)) continue;
    const cs = getComputedStyle(el), r = el.getBoundingClientRect(), txt = el.textContent.trim();
    const pill = parseFloat(cs.borderTopLeftRadius) >= r.height / 2 - 1 && r.height < 64 && cs.backgroundColor !== 'rgba(0, 0, 0, 0)'
      && parseFloat(cs.borderTopWidth) > 0 && txt.length > 0 && txt.length < 28;
    if (cs.cursor === 'pointer' || pill) fakes.push({ sel: path(el), text: txt.slice(0, 30), why: cs.cursor === 'pointer' ? 'cursor:pointer' : 'looks like a button (pill)' });
  }
  return { items, fakes };
}"""

HIT = r"""
(i) => { const el = document.querySelector(`[data-icheck="${i}"]`); if (!el) return null;
  el.scrollIntoView({ block: 'center', inline: 'center' });
  return new Promise(res => requestAnimationFrame(() => requestAnimationFrame(() => {
    const r = el.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
    if (r.width < 1 || r.height < 1 || x < 0 || y < 0 || x > innerWidth || y > innerHeight) return res({ off: true });
    const top = document.elementFromPoint(x, y);
    const ok = !!top && (top === el || el.contains(top) || (el.labels && [...el.labels].some(l => l.contains(top))) || top.closest('label') === el.closest('label') && !!el.closest('label'));
    let cover = ''; if (!ok && top) { const p = []; for (let e = top; e && e.nodeType === 1 && p.length < 3; e = e.parentElement) p.unshift(e.tagName.toLowerCase() + (e.id ? '#' + e.id : e.classList.length ? '.' + [...e.classList].slice(0,2).join('.') : '')); cover = p.join(' > ') }
    res({ ok, cover, w: r.width, h: r.height, x, y });
  })));
}"""

SLIDER_BOX = r"""
(i) => { const el = document.querySelector(`[data-icheck="${i}"]`); el.scrollIntoView({ block: 'center' });
  const r = el.getBoundingClientRect(); const v = () => +(el.value ?? el.getAttribute('aria-valuenow'));
  const min = +(el.min || el.getAttribute('aria-valuemin') || 0), max = +(el.max || el.getAttribute('aria-valuemax') || 100);
  return { x: r.left, y: r.top, w: r.width, h: r.height, v: v(), min, max } }"""
VAL = "(i) => { const el = document.querySelector(`[data-icheck=\"${i}\"]`); return +(el.value ?? el.getAttribute('aria-valuenow')) }"

async def touch_drag(page, cdp, x0, y, x1, steps=12):
    pt = lambda x: [{"x": x, "y": y, "id": 1}]
    await cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": pt(x0)})
    for k in range(1, steps + 1):
        await cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": pt(x0 + (x1 - x0) * k / steps)})
        await page.wait_for_timeout(16)
    await cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})

async def run(p, name, vw, vh, touch, problems):
    args = ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"]
    b = await p.chromium.launch(executable_path=CHROME, args=args) if CHROME else await p.chromium.launch(args=args)
    ctx = await b.new_context(viewport={"width": vw, "height": vh}, is_mobile=touch, has_touch=touch, device_scale_factor=2 if touch else 1)
    errs = []
    async def fresh():
        # a new tab instead of reload: a busy WebGL page can block navigating away from it
        pg = await ctx.new_page()
        for h in BLOCK: await pg.route(f"**://{h}/**", lambda r: r.abort())
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(URL, wait_until="domcontentloaded", timeout=90000); await pg.wait_for_timeout(2500)
        return pg, await ctx.new_cdp_session(pg)
    page, cdp = await fresh()
    data = await page.evaluate(COLLECT)
    for e in errs: problems.append(f"[{name}] page error: {e}")
    for f in data["fakes"]:
        problems.append(f"[{name}] FAKE CONTROL {f['sel']} \"{f['text']}\": {f['why']} but nothing is clickable there")
    sliders = []
    for it in data["items"]:
        if it.get("ghostRange"):
            problems.append(f"[{name}] IOS-DRAG {it['sel']}: an invisible range input is used as the drag surface; iOS Safari only drags a range from its thumb, so the slider won't move there. Handle pointer events on the container and keep the range for keyboard only")
        if it["type"] in ("range", "slider"): sliders.append(it)
        if it["pe"] == "none": continue
        h = await page.evaluate(HIT, it["i"])
        if not h or h.get("off"): continue
        if not h["ok"]:
            problems.append(f"[{name}] BLOCKED {it['sel']}: a tap at its centre lands on {h['cover'] or 'nothing'}")
        elif touch and not it["inText"] and (h["w"] < 44 or h["h"] < 44) and it["type"] not in ("checkbox", "radio"):
            problems.append(f"[{name}] SMALL {it['sel']}: {h['w']:.0f}x{h['h']:.0f}px, under 44x44")
    for it in sliders:
        i = it["i"]
        for when in ("on arrival", "after settling"):
            if when == "on arrival":   # fresh load, so intro animations that start on arrival are still pending
                await page.close(); page, cdp = await fresh(); await page.evaluate(COLLECT)
            await page.evaluate("window.scrollTo(0,0)"); await page.wait_for_timeout(300)
            box = await page.evaluate(SLIDER_BOX, i)
            await page.wait_for_timeout(2500 if when == "after settling" else 700)   # let reveal transforms finish so the box is where it will stay
            box = await page.evaluate(SLIDER_BOX, i)
            y = box["y"] + box["h"] / 2; xa = box["x"] + box["w"] * .25; xb = box["x"] + box["w"] * .75
            span = box["max"] - box["min"]
            expect = lambda f: box["min"] + span * f
            if touch: await touch_drag(page, cdp, xa, y, xb)
            else:
                await page.mouse.move(xa, y); await page.mouse.down()
                for k in range(1, 13): await page.mouse.move(xa + (xb - xa) * k / 12, y); await page.wait_for_timeout(16)
                await page.mouse.up()
            v1 = await page.evaluate(VAL, i); await page.wait_for_timeout(1200); v2 = await page.evaluate(VAL, i)
            if abs(v1 - expect(.75)) > span * .12:
                problems.append(f"[{name}] SLIDER {it['sel']} ({when}): dragged to 75% but value is {v1:.0f}")
            elif abs(v2 - v1) > span * .05:
                problems.append(f"[{name}] SLIDER {it['sel']} ({when}): value moved from {v1:.0f} to {v2:.0f} by itself after the drag (an animation is fighting the visitor)")
            xt = box["x"] + box["w"] * .15
            if touch:
                await cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": xt, "y": y, "id": 1}]})
                await cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
            else: await page.mouse.click(xt, y)
            await page.wait_for_timeout(500); v3 = await page.evaluate(VAL, i)
            if abs(v3 - expect(.15)) > span * .12:
                problems.append(f"[{name}] SLIDER {it['sel']} ({when}): a tap at 15% left the value at {v3:.0f}; tapping the track should jump there")
        if not touch:
            await page.evaluate(f"document.querySelector('[data-icheck=\"{i}\"]').focus()")
            v4 = await page.evaluate(VAL, i); await page.keyboard.press("ArrowRight"); await page.wait_for_timeout(200)
            if await page.evaluate(VAL, i) == v4:
                problems.append(f"[{name}] SLIDER {it['sel']}: ArrowRight did not change the value")
    if OUT:
        os.makedirs(OUT, exist_ok=True); await page.screenshot(path=os.path.join(OUT, f"interaction-{name}.png"))
    await b.close()

async def main():
    problems = []
    async with async_playwright() as p:
        await run(p, "phone", 390, 844, True, problems)
        await run(p, "desktop", 1440, 900, False, problems)
    if problems:
        print(f"{len(problems)} interaction problem(s):"); [print(" -", x) for x in problems]; sys.exit(1)
    print("interaction check passed: every control is reachable, big enough, and sliders follow touch, mouse and keys")

asyncio.run(main())
