// Smoke harness: runs the Windows build's resources/app under macOS Electron
const path = require('node:path');
const fs = require('node:fs');
const { app, BrowserWindow, session } = require('electron');
const APP = process.env.SMOKE_APP;
const OUT = process.env.SMOKE_OUT;
const STEPS = process.env.SMOKE_STEPS; // path to js file exporting async (win, helpers)
app.setPath('userData', process.env.SMOKE_UD);
const errors = [], httpErrors = [];
app.on('web-contents-created', (_e, wc) => {
  wc.on('console-message', (e) => { const l = e.level ?? e; if (String(e.level) === 'error' || e.level === 3) errors.push(e.message); });
  wc.on('render-process-gone', (_e, d) => errors.push('GONE ' + JSON.stringify(d)));
});
require(path.join(APP, 'main.cjs'));
app.whenReady().then(async () => {
  session.defaultSession.webRequest.onErrorOccurred((d) => httpErrors.push(d.url + ' ' + d.error));
  const sleep = (ms) => new Promise(r => setTimeout(r, ms));
  let win; for (let i = 0; i < 100 && !win; i++) { win = BrowserWindow.getAllWindows()[0]; await sleep(100); }
  const wc = win.webContents;
  const H = {
    sleep, wc, errors, httpErrors,
    js: (code) => wc.executeJavaScript(code, true),
    shot: async (name) => { const img = await wc.capturePage(); fs.writeFileSync(path.join(OUT, name), img.toJPEG(80)); },
    key: async (k, ms = 80) => { wc.sendInputEvent({ type: 'keyDown', keyCode: k }); await sleep(ms); wc.sendInputEvent({ type: 'keyUp', keyCode: k }); },
    hold: async (k, ms) => { wc.sendInputEvent({ type: 'keyDown', keyCode: k }); await sleep(ms); wc.sendInputEvent({ type: 'keyUp', keyCode: k }); },
    click: async (x, y) => { wc.sendInputEvent({ type: 'mouseMove', x, y }); wc.sendInputEvent({ type: 'mouseDown', x, y, button: 'left', clickCount: 1 }); await sleep(50); wc.sendInputEvent({ type: 'mouseUp', x, y, button: 'left', clickCount: 1 }); },
  };
  let result = {};
  try { result = await require(STEPS)(win, H) || {}; } catch (e) { result = { harness_error: String(e && e.stack || e) }; }
  result.page_errors = errors; result.http_errors = httpErrors;
  fs.writeFileSync(path.join(OUT, 'result.json'), JSON.stringify(result, null, 2));
  app.exit(0);
});
