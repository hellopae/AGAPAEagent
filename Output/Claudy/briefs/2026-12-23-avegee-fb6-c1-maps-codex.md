# FB6-C1 — zone 1 braziers / pillar / bridge, zone 2 buildings (Codex)
Codes: ZA1 ZA3 ZA4 ZA5 · ZB2 ZB6a ZB6b · EV5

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
- Covering rule from the owner (still in force): Yama walks right up to the real base of things, and what stands in front covers him exactly as painted - never "legs only".

## Work
1. **ZA1** (z1-1, z1-2 = ป่าดาบ; z1-6 = โลกันต์) Yama looks as if he stands on top of a brazier: his feet/body overlap the bowl or pedestal. Cause to confirm: the floor behind/beside the pedestal is still walkable up to the bowl. Required for **every brazier in all 11 zone 1 rooms** (use the 60-flame list in `src/route-blockout/room-flames.js`): at every reachable point either (a) he is in front, feet below the pedestal's base, or (b) he is behind and pedestal + bowl cover him completely to the painted outline, with his feet never drawn on bowl, flame or pedestal. Where (b) is impossible because the pedestal stands on the rail/wall, close that small piece of floor (pedestal footprint + half of Yama's width). Write a test that samples all reachable points around each brazier.
2. **ZA3** (z1-3 กระทะทองแดง) the three fires under the big pans are squashed flat. Give wide, low hearths their own flame shape (several flames side by side at natural proportions, clipped by the hearth mouth) instead of one flame stretched. No flame anywhere may be drawn with a width:height ratio more than ±15 % off its source frame; test it for all 60.
3. **ZA4** (z1-4) left pavilion of the pan room: Yama fits between the pillar and the jars and shows through as a strip. Close that pocket; survey all rooms for pockets narrower than Yama's body between two covering pieces and close them.
4. **ZA5** (z1-5) the wooden bridge to the snow side of the zone 1 town. The owner allows removing the rail. Do that: repaint the bridge without front and back rails (deck with a clean plank edge, low posts at the ends at most, same style and light), Yama walks the middle of the deck with both feet on planks at every x, nothing covers him. Same for any other bridge of the town with this problem. Keep the old picture for rollback.
5. **EV5** (e5) at the gate terrace of border 1-2 Yomathat and Nira stand on top of the rail. Followers and guides must obey the same walk floor and the same covering as Yama - standing, walking, photo mode, on arrival - on borders 1-2, 2-3, 3-4. Check `dungeonFollowerRest`, `dungeonCompanionPoint`, `follow` in `src/dungeon-view.js`.
6. **ZB2** (z2-2) Nira standing on the pavilion floor of the zone 2 court has no ground shadow. Give every standing character there the same shadow as Yama; check all people who stand on raised floors in zones 1-4.
7. **ZB6a** (z2-6, right side) the small tall house right of the stairs is much too small. Enlarge it so its door fits Yama as the neighbouring houses do (the owner drew the wanted outline: roof top at 1225,430 and base ~1140-1345 at y 650 in the 1600-px picture, i.e. about 2.3x). Redraw at that size, do not upscale; walk floor, base, cover, shadow and light updated.
8. **ZB6b** (z2-6, left) the zone 2 canteen is too saturated and golden beside the other buildings. Draw it again with ImageGen in the materials and tones of the other zone 2 houses (dark grey-green tiles, weathered brown wood, muted lanterns), same place, same size, same open kitchen, so it reads as one town. Compare in one picture beside two neighbours.

9. **Left over from EF2** the cutouts of the zone 2 gate court and the zone 1-2 towns still carry strips of floor above the rail edge: fix all 14 reachable ones (and the unreachable ones if cheap) from the survey `/Users/agapae/agapae-work/.claude-worktrees/.codex-worktrees/20261222T192303Z-c7e1b54a/output/coordination/2026-12-22-blockout/EF2/others.md`, same method as EF2.

## Accept
Tests per item, before/after pictures for each, list of all closed floor pockets with pixel counts (total walk floor of the 11 rooms must not fall by more than 3 %).
