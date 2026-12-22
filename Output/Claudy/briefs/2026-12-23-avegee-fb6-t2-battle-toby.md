# FB6-T2 — the battle screen (Toby)
Codes: BA2 BA1 BA5 BA3 BA4 BA7 EV20 EV25 EV10 EV13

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
1. **BA2** clip `input/Fight/f1.mov` (54 s, recorded on a 3584-px-wide window): the picture stutters so much that hit and move sounds come late. Measure first (real GPU, 1792x976 at DPR 2, 4-person team, border-gate battle): frame times idle, during a normal attack, during a special; find what costs most (dimmed background layers, filters, large canvases, per-frame decode, layout), fix the largest causes, measure again the same way. Goal: no idle frame over 20 ms and at most 2 % late frames in attacks. Also at the start: 1 s with no background, then people drawn at a wrong size and place, then a jump (frames in `prev/f1-start.jpg`) - show the battle only when background and people are ready and placed. Sounds are scheduled from the blow itself, not from a late frame.
2. **BA1** a move name being spoken is never cut by the victory line: the victory line waits for the end of the spoken line (with the existing stall limit), and is dropped if the reward page has already been closed. Check the same for team-start / team-name / defeat lines and boss move names.
3. **BA5** Guan Yu sounds like a monster: he is in the pitched-down `giant` group in `FOE_VOICE` (`src/sfx.js`). Use the plain `male` recordings, as foe and as ally guard of zone 2; also check no growl/monster cue is played for him. List every other human-looking character still on `giant` for the owner to judge; do not change them.
4. **BA3** in the clip Kumphan uses "กระบองพิทักษ์", which has a cut-in but no recording. Confirm "ทวารบาลทลายโลกันต์" does speak in Thai and English in a real battle (fix if not). List all cut-ins that have no recorded name, with suggested spoken text Thai/English, so the owner can record them. Do not make voices.
5. **BA4** f2.png: a dim red vertical smear in the centre in the first seconds of every battle. Find its source (likely a warm-up draw or a cloth/fire effect layer) and remove it.
6. **BA7** f3/f4: the reward page and the "new item" window after a border or gate battle show an old gate picture / the zone 1 map. Behind them must be the place where Yama really is (the live gate, border at his spot, town or room), in both old and new map modes and all zones.
7. **EV20** e19/e20: with ดาบเขี้ยวทัณฑสูร equipped, Yama still holds a plain golden sword in battle. Show the equipped sword in every battle pose for every sword and every costume, idle and attack. If pose art is missing, list exactly which frames.
8. **EV25** Guan Yu as a foe faces right, away from the team; he must face left in all poses (as ally he faces right). See `battle-facing.js`.
9. **EV10** e10: "เลือกเป้าหมาย" is hidden behind tall foes: put the label above the foe's head, on top of all sprites, inside the frame.
10. **EV13** e13: remove Tanthasura's quote box at the bottom on victory.
BA6 (Plerng's charge) is separate, do not touch it.

## Accept
Frame-time table before/after, tests, screenshots per item.
