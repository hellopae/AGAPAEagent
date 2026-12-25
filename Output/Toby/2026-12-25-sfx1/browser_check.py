#!/usr/bin/env python3
"""Open the page from disk in Chromium at 390 px, press every button, collect errors, take a screenshot."""
from playwright.sync_api import sync_playwright
from common import OUT, HERE

with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')     # Google Chrome: plays the H.264 sample clips too
    page = b.new_page(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('console', lambda m: m.type in ('error', 'warning') and errors.append(m.text))
    page.on('requestfailed', lambda r: r.failure != 'net::ERR_ABORTED' and errors.append(f'{r.url} {r.failure}'))
    page.add_init_script("""const A=window.Audio;window.__log=[];window.Audio=function(){const a=new A();window.__a=a;
      a.addEventListener('playing',()=>window.__log.push(a.src.split('/').pop()));a.addEventListener('error',()=>window.__log.push('ERROR '+a.src));return a}""")
    page.goto((OUT / 'index.html').as_uri())
    buttons = page.locator('button.snd'); n = buttons.count(); bad = []
    for i in range(n):
        btn = buttons.nth(i); name = btn.get_attribute('data-src').split('/')[-1]
        before = page.evaluate('window.__log.length')
        btn.tap()
        try:
            page.wait_for_function(f"window.__log.length>{before} && window.__a.currentTime>0.03", timeout=4000)
        except Exception:
            bad.append(name); continue
        state = page.evaluate("[window.__log.at(-1), document.querySelectorAll('.snd[aria-pressed=true]').length, window.__a.paused]")
        if state != [name, 1, False]: bad.append(f'{name} {state}')
    page.locator('#stop').tap()
    stopped = page.evaluate("window.__a.paused && !document.querySelector('.snd[aria-pressed=true]')")
    videos = page.evaluate("""async()=>{const out=[];for(const v of document.querySelectorAll('video')){v.muted=false;await v.play();
      await new Promise(r=>setTimeout(r,900));out.push([v.getAttribute('src'),+v.currentTime.toFixed(2),+v.duration.toFixed(2),v.videoWidth,
      [...document.querySelectorAll('video')].filter(o=>!o.paused).length,v.error?v.error.code:0]);v.pause();v.currentTime=0}return out}""")
    sizes = {}
    for w in (390, 360):
        page.set_viewport_size({'width': w, 'height': 844})
        sizes[w] = page.evaluate('document.documentElement.scrollWidth')
    page.set_viewport_size({'width': 390, 'height': 844})
    if page.locator('video').count():
        page.evaluate("async()=>{for(const v of document.querySelectorAll('video')){v.currentTime=13;await new Promise(r=>v.addEventListener('seeked',r,{once:true}))}}")
    page.evaluate('scrollTo(0,0)'); page.wait_for_timeout(400)
    page.screenshot(path=str(HERE / 'page-390.png'))
    b.close()
print(f'buttons {n} played {n - len(bad)} failed {bad or "none"} stop-button {stopped}')
print('videos [src, time after 0.9s, duration, width, playing at once, error]:', videos)
print('scrollWidth', sizes, 'errors', errors or 'none')
