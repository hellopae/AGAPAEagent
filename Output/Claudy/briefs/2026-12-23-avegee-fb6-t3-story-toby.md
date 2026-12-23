# FB6-T3 — story of border 1-2 and Guan Yu (Toby)
Codes: EV8 EV9a EV9b EV14a EV14b EV15 EV17 EV18 EV21 EV22 EV23 EV24 EV27 EV28 EV29 EV30 EV34 ZB4a ZB4b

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
- Thai texts are the owner's: copy them from the table letter for letter. Places: `z1-yomathat.js`, `z2-gate.js`, `zone-introductions.js`, `i18n.js`, `e1-content.js`.

## Work
1. **EV8** e8: meeting Tanthasura at the arena becomes the big talk scene (portraits left/right) over border 1-2 where Yama stands, not the zone 1 court. New lines, reward box removed, buttons "ไว้คราวหน้า" / "เริ่มประลอง". Yomathat travels along and is Tanthasura's friend (he later helps him in the cave): read all lines Tanthasura/Yomathat say from here to the cave and report (do not rewrite) any that contradict it.
2. **EV9a** no halfway stop: waves 5→6 run on without the "ประลองปีศาจชายแดน" page. Keep the saved progress silently. **EV9b** the hell merchant stands on the road just before the turn to Tanthasura's arena, talk = his shop. Borders 2-3 and 3-4: same rule for the halfway page; merchant only where he already belongs, report it.
3. **EV14a** text + tag. **EV14b** after losing, Tanthasura is gone from the arena (he is in the cave next).
4. **EV15** after this second fight no arrest, no tribunal, no punishment (e15, e16) - it already happened after the zone 1 raid. Make sure nothing later waits for that verdict, also in old saves that stand in the middle of it.
5. **EV17 EV18 EV22 EV24 EV27 EV28 EV29 EV30 EV34 ZB4a** texts per the table. **EV23** page removed. ZB4a also: the name plate shows only the speaker's name; stage directions such as "(เสียงนอกจอ ก่อนเห็นตัว)" never appear in a name plate - check all scripts; long names shrink to fit so Thai vowels stay inside.
6. **EV21** meeting Guan Yu becomes the big talk scene over border 1-2 at the gate, Guan Yu on the right facing left, with the new text, button "เข้าไปพบ".
7. **ZB4b** "ถัดไป" in the talk box: glow on hover/focus like the other buttons of zone 1, no brown square.

8. **Left over from T2** (small): the helping Yomathat's move card and the old-style zone boss ultimate cards have recordings that nothing calls - play them like the other cut-ins, with the same waiting rules (`playSkillVoice`, `VOICE_RULES`).

## Accept
Automated play from arriving at Tanthasura to entering zone 2 with no page left out or repeated, order checked; screenshots of each changed page.
