#!/usr/bin/env python3
"""Render the sounds the game plays today with the game's own src/sfx.js (OfflineAudioContext in Chromium).
The worktree is only read: files are served to the page through request interception."""
import mimetypes
import numpy as np
from playwright.sync_api import sync_playwright
from common import GAME, WORK, SR

JS = """async ([call]) => {
  let seed = 7; Math.random = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const ac = new OfflineAudioContext(1, 44100 * 2, 44100); ac.resume = () => Promise.resolve();
  window.AudioContext = function () { return ac; };
  const m = await import('/src/sfx.js?' + call);
  m.unlock();
  if (call === 'hit') m.sfx('hit'); else m.playUltimate('boss');
  const buf = await ac.startRendering();
  return Array.from(buf.getChannelData(0));
}"""

def serve(route):
    rel = route.request.url.split('avegee.local/', 1)[1].split('?')[0]
    if not rel:
        return route.fulfill(body='<!doctype html>', content_type='text/html')
    path = GAME / rel
    if not path.is_file():
        return route.fulfill(status=404, body='')
    route.fulfill(body=path.read_bytes(), content_type=mimetypes.guess_type(str(path))[0] or 'text/javascript')

(WORK / 'cur').mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    for call in ('hit', 'boss'):
        page = browser.new_page()
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.route('http://avegee.local/**', serve)
        page.goto('http://avegee.local/')
        x = np.array(page.evaluate(JS, [call]), np.float32)
        assert not errors, errors
        end = np.nonzero(np.abs(x) > 1e-4)[0][-1] + 200
        np.save(WORK / 'cur' / f'{call}.npy', x[:end])
        print(call, 'seconds', round(end / SR, 3), 'peak', round(float(np.abs(x).max()), 3))
        page.close()
    browser.close()
