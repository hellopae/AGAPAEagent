# FB6-C2 — drawings: Yomathat's cut-in, Plerng's charge, pavilion clothes (Codex, ImageGen)
Codes: EV26 BA6 ZB7a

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

## Work
1. **EV26** e26: Yomathat's special-move cut-in is blurry and its colours do not match. Draw it again, impressive: full scene 16:9 at the size of the best current cut-ins (compare `guard` = กระบองพิทักษ์, see `prev/f1-v2.jpg` first row), same painted pixel style, volcano-and-ruins background, dynamic low angle, flaming sword drawn across the frame. He must be exactly himself: tall adult, dark purple skin, golden crown with red gem, red horns, black-red armour with gold, red cape, shield emblem with the ledger on the chest (see `img/summon/cut-yomathat-flame-guard.webp`, e17, e30). Also the caption reads "ยมทูต / ท่าพิเศษ": show his name and the real move name "ดาบเพลิงพิฆาต" / "Flame-Slaying Sword"; check no other cut-in falls back to "ท่าพิเศษ".
2. **BA6** f1.png: "พุ่งชนเพลิง" is only fire hiding everything. Draw Plerng's charge as real frames (crouch, lunge, body-first run low to the ground, impact, recoil; same SD body, size and foot line as his current sheet) and play it: he visibly runs to the target with at most a short thin trail behind him; the burst comes only at contact, beside/behind the target, and never covers him or the target for more than ~150 ms. If Yama shares this move (f1 shows Yama's turn), do the same for Yama in every costume he can wear in battle - check `battle-dash.js`, `weapons.js`, `battle-fx.js` first.
3. **ZB7a** z2-7: in the waterfall pavilion Yama and Nira sit in zone 1 clothes although Yama wears the zone 2 costume. Seated / bracing / rising poses follow the costume really worn: `ui.js` ~6795-6850; `img/tea-rest/crew-nira-asia-sit-v1.webp` exists; draw the missing poses of Yama (all costumes) and Nira (rise). Same in the 2-3 and 3-4 pavilions.
4. **ZA5 finish** the rail-free bridge of zone 1 (merged): its right end is a square slab floating over the snow and the left corner overlaps the rock. Repaint both ends so the planks meet the ground naturally (end beam, a little snow on the snow side, leaves/stone on the gold side), add a visible front plank edge with thickness. Do not change the walk line.
Cache tags: `dungeon-view.js` tag must keep the prefix `20261222-b23-bp2b-` and its fixed ending `...-tw2-dr1b1-icons-av4dec14`; put new tags right after `bp2b-`. Run every test that reads `index.html` before handing over.
Yama's look: dark red skin, small gentle child who hugs the book; never cocky.

## Accept
Contact sheet per item at game size on the real background; alpha edges clean on light and dark; tests for the timing in item 2 and for costume choice in item 3.
