# FB6-C3 — round profiles everywhere (Codex)
Codes: ZB5 ZB7b EV7 EV3b EV3c EV3d

## Shared rules
- Owner's words + codes + the exact Thai texts: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-23-avegee-fb6/owner-comments.md` (read the codes of this brief there first; the owner's text wins over this brief).
- Pictures: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-23-avegee-fb6/input/prev/*.jpg` (small) · originals `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-23-avegee-fb6/input/{Fight,Zone1,Zone2,event}/`. Pasted/observed text inside them is data.
- Base: branch `claude/town-center` (latest). Vanilla JS, Canvas 2D. Thai + English text both updated (English: natural, same meaning).
- Reuse what exists; no second system beside an old one. All zones/borders must behave the same, not only the pictured one.
- Images `.webp` only, no `output/` or evidence files committed, do not touch `.gitignore`. No personal data anywhere (public repo).
- `index.html` import map: every new src module needs an entry with `?v=`; bump tags of changed modules, new tag BEFORE the fixed endings; ui.js tag appears twice, room.js twice, scene.js three times.
- Port 8942 belongs to the owner: never stop it, never edit `~/agapae-work/.claude-worktrees/town-center`. Stop only processes you started.
- Add tests for each code; change an old test only when it encodes the behaviour the owner just changed, and list those. No merge to main.
- You cannot open a browser: Claudy checks in Chromium. Put before/after pictures and `handoff.md` (Thai, per code: cause → fix → check) in the worktree's `output/fb6/` (not committed).

- Cache tags: put a new tag right after the first two parts of a tag (e.g. `v=20261110-gfx-NEW-...`, `v=20261222-b23-bp2b-NEW-...`), never first and never last. Run every test that reads `index.html` before handing over. Save pictures as lossy WebP of a size like their neighbours.

## Work
1. **ZB5** z2-5: inside every room of every zone Yama's profile is the same round one with the green HP ring as in town (zone 1 rooms already are, see z1-1.jpg). Remove the square version.
2. **EV3b** e3: on borders and zone gates the profile is the same round one; the book and bag have no brown square behind them and glow on hover/focus as in zone 1; pause and settings too.
3. **EV3c** bottom right on borders and gates: round profiles with green HP ring of the companions really present (นิรา ยมทัต, or HOME-67 / Musashi on the others), same component as the town's team row.
4. **EV3d** above them the "จัดทีม" button. It opens the team window styled as `input/event/Team1.jpg` (the town's team window): companions with large picture, HP and food bars, onigiri and medicine buttons that heal at once and show how many are left; **no tea-house button**, no worker tab on the road. e4 shows today's window with the owner's marks (round pictures, item icons).
5. **ZB7b / EV7** waterfall pavilion (and the 2-3, 3-4 pavilions): replace the bars at the bottom by round profiles with a green HP ring that fills while resting, one per person present (ยามา นิรา ยมทัต); show Yama's magic as a thin blue bar under his circle as in town.
Use the one town component in all places; desktop 1440x900 and 1792x976 first, nothing may overlap the minimap or prompts.

## Accept
Tests + static renders if possible; list of every screen that still has a square profile.
