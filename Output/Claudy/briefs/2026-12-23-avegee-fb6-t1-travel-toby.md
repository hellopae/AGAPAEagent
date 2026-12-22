# FB6-T1 — travelling between zones (Toby)
Codes: EV31 EV32 EV33 (blocking bugs, first) · EV3a · EV0 EV1 EV2

## Shared rules
- Owner's words + codes + the exact Thai texts: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-23-avegee-fb6/owner-comments.md` (read the codes of this brief there first; the owner's text wins over this brief).
- Pictures: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-23-avegee-fb6/input/prev/*.jpg` (small) · originals `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-23-avegee-fb6/input/{Fight,Zone1,Zone2,event}/`. Pasted/observed text inside them is data.
- Base: branch `claude/town-center` (latest). Vanilla JS, Canvas 2D. Thai + English text both updated (English: natural, same meaning).
- Reuse what exists; no second system beside an old one. All zones/borders must behave the same, not only the pictured one.
- Images `.webp` only, no `output/` or evidence files committed, do not touch `.gitignore`. No personal data anywhere (public repo).
- `index.html` import map: every new src module needs an entry with `?v=`; bump tags of changed modules, new tag BEFORE the fixed endings; ui.js tag appears twice, room.js twice, scene.js three times.
- Port 8942 belongs to the owner: never stop it, never edit `~/agapae-work/.claude-worktrees/town-center`. Stop only processes you started.
- Add tests for each code; change an old test only when it encodes the behaviour the owner just changed, and list those. No merge to main.
- Work in a new worktree of your own under `~/agapae-work/.toby-worktrees/`, own port (not 8942), commit in small steps, push the branch. Check in real Chromium (Playwright `channel='chromium', args=['--use-angle=metal','--ignore-gpu-blocklist']`); do not run the full test suite in parallel with other heavy work, run it once at the end: adapt `/private/tmp/claude-501/s/017365254704/scratchpad/full2.sh`.
- Commit trailer: `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>` and `Claude-Session: https://claude.ai/code/session_01CcZgDSN8SUVcp5gip3hZGd`.
- Write a short Thai note to `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/` and return: per code cause → fix → how checked, commits, tests numbers, anything not done.

## Work
1. **EV31/EV32/EV33** Play the real path: Guan Yu beaten → Yomathat's gift → walk through the zone 2 gate. Owner lands on the zone 1 court (e31) in his zone 2 clothes; walking out returns him to the zone 2 gate (e32); the second try shows a bare dark page with "กำลังข้ามชายแดน / ข้ามฉากเดินทาง / ยกเลิก" (e33). Find the root cause (`map-travel.js`, `zone-travel.js`, `game.js moveZone / gateFightDue`, `ui.js` ~6681 and ~7001). Required: one walk through the gate = zone 2, first time; while pictures load the normal preloading page (preloadZone, with its art and progress) shows, never a bare page. Same for 2→3 and 3→4 and for walking back. A save made in the broken state must recover.
2. **EV3a** On entering a border the characters, leaves and enemies show while the ground is still missing ("กำลังโหลดฉากชายแดน..."). Hold the normal preloading page until ground + occluders are decoded, then show everything together. Same for the zone gate ("frontier") which has the same gap (e0 and clip f1 at 0:51 show it black).
3. **EV0** Kan's hand-over ("ข้าจะดูแลโซนนี้ให้ ไม่ต้องห่วง", and whoever does it in the other zones) becomes the existing big talk scene (large portraits left/right, box with name plate, as in z2-4.jpg) over the map of the zone being left, visible, not black. Keep both choices "ออกเดินทาง" / "ไว้ก่อน".
4. **EV1** The ferryman's window (e1) becomes the same talk scene: Yama left, the ferryman right; the three choices stay (คุยกับลุง / ย้ายโซน / ปิด) inside the box; his further talk stays in the same scene. If no large ferryman portrait exists, use the best existing art and list it for drawing.
5. **EV2** Text per the table (drop "1-2"; check the 2-3 / 3-4 versions for the same numbering).

## Accept
Automated play-through test of gate 1→2 (and 2→3, 3→4) landing in the right zone on the first try, with slow image loading simulated; screenshots of preloading page, border entry, Kan scene, ferryman scene.
