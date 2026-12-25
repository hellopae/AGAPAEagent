#!/usr/bin/env python3
"""Build Output/Review/2026-12-25-sfx-robot/index.html (opens straight from the file, no server)."""
import html
from common import OUT, MP3, SR, load
import effects, voices

e = html.escape
def sec(name): return len(load(MP3 / f'{name}.mp3')) / SR
def button(file, code, label, note=''):
    return (f'<button class="snd" data-src="mp3/{file}.mp3" aria-pressed="false"><b>{e(code)}</b>'
            f'<span>{e(label)}</span><small>{e(note) + " · " if note else ""}{sec(file):.2f} วิ</small></button>')

parts = []
video = OUT / 'sample-battle.mp4'
if video.exists():
    clips = [('sample-battle.mp4', 'ตัวอย่างใหม่ — ลดเสียงร้อง เน้นเสียงเอฟเฟกต์'), ('original-battle.mp4', 'ของเดิม V9.1 ช่วงเดียวกัน (ไว้เทียบ)')]
    parts.append('<section><h2>คลิปตัวอย่างฉากต่อสู้ (~31 วินาที)</h2><p>ภาพเดียวกันทั้งสองคลิป ต่างกันที่เสียง · '
                 'ในตัวอย่างใช้เสียง S1 S2 S3 B1 B2 B3 L1 L3 T1 T2 กับเสียงโลหะตอนหมัดเหล็ก 1 ไฟล์ · เอเลี่ยนใช้ E2 ยักษ์เหล็กใช้ R-ซี8-กลาง · '
                 'เสียงร้องเหลือ 2 ครั้งจากเดิม 11 (เฉพาะช่วงท่าประสาน)</p><div class="clips">' +
                 ''.join(f'<figure><video controls playsinline preload="metadata" src="{f}"></video><figcaption>{e(c)}</figcaption></figure>'
                         for f, c in clips if (OUT / f).exists()) + '</div></section>')

parts.append('<section><h2>1. เสียงเอฟเฟกต์ต่อสู้</h2><p>รหัสลงท้าย 0 = เสียงที่เกมใช้อยู่ตอนนี้ (ปรับความดังให้เท่ากันเพื่อเทียบ)</p>')
for letter, title, fam in effects.FAMILIES:
    parts.append(f'<h3>{e(title)} ({letter})</h3><div class="row">' +
                 ''.join(button(code, code, label, how) for code, label, _, how, _ in fam) + '</div>')
parts.append('</section>')

parts.append('<section><h2>2. เสียงหุ่นยนต์</h2><p>แปลงจากเสียงที่คุณเป้อัด (ไทย) · กด "เดิม" เทียบได้ · ตอบเช่น <code>R-ซี8-กลาง</code></p>')
for key, stem, who, about, rec, _ in voices.ROBOTS:
    parts.append(f'<h3>{e(who)}</h3><p class="about">{e(about)} · ไฟล์ {e(rec)}</p><div class="row">' +
                 button(key + '-0', stem + '-เดิม', 'ต้นฉบับ') +
                 ''.join(button(f'{key}-{n}', f'{stem}-{lv}', 'ระดับ' + lv) for n, lv in voices.LEVELS) + '</div>')
parts.append('</section>')

parts.append('<section><h2>3. เสียงเอเลี่ยน — ผู้มาเยือนจากดาวเก่า</h2><p class="about">ก้องซ้อน ลอย ๆ ไม่มีความเป็นโลหะ</p><div class="row">' +
             button('alien0', 'E0', 'ต้นฉบับ') + ''.join(button(k, c, lab) for k, c, lab in voices.ALIEN) + '</div></section>')

parts.append('<section><h2>4. ตัวที่ยังไม่แน่ใจ — คุณเป้ตัดสิน</h2><p>ทำไว้แค่ระดับอ่อน ถ้าชอบตอบรหัส ถ้าให้เป็นเสียงคนต่อไปตอบ "ไม่เอา"</p>')
for key, code, who, rec, _ in voices.UNSURE:
    parts.append(f'<h3>{e(who)}</h3><div class="row">' + button(key + '-0', code + '-เดิม', 'ต้นฉบับ') +
                 button(key + '-1', code, 'ระดับอ่อน') + '</div>')
parts.append('<p class="warn">บัฟเฟอร์ใช้ไฟล์เสียงร่วมกับลูกทีมตำแหน่งเดียวกันในโซนอื่น (skill-th-crew-boon) · ถ้าเลือกให้เป็นหุ่นยนต์ต้องแยกไฟล์ใหม่สำหรับโซน 4 ก่อน</p></section>')

rows = []
for letter, _, fam in effects.FAMILIES:
    for code, label, _, how, keys in fam:
        src = []
        for k in keys:
            title, who, lic, url, files = effects.SOURCES[k]
            link = f'<a href="{e(url)}">{e(title)}</a>' if url else e(title)
            src.append(f'{link} — {e(who)} — <b>{e(lic)}</b>' + (f'<small>{e(files)}</small>' if url else ''))
        rows.append(f'<tr><th>{code}</th><td>{"<br>".join(src)}</td></tr>')
parts.append('<section><h2>ที่มาและสิทธิ์การใช้ของเอฟเฟกต์</h2><p>มีแค่เสียงที่เขียนโค้ดสร้างเอง กับเสียงอัด CC0 (อ่านหน้า license จริง 25 ธ.ค. 2569) · ไม่มีเสียงที่ AI สร้าง</p>'
             f'<table>{"".join(rows)}</table></section>')

CSS = """:root{color-scheme:light dark}*{box-sizing:border-box}
body{font:15px/1.45 system-ui,sans-serif;margin:0 auto;max-width:860px;padding:calc(12px + env(safe-area-inset-top)) 12px calc(90px + env(safe-area-inset-bottom))}
h1{font-size:21px;margin:4px 0}h2{font-size:18px;margin:26px 0 6px;border-bottom:2px solid #8884}h3{font-size:15px;margin:14px 0 4px}
p{margin:4px 0 8px}.about,small{opacity:.7}small{display:block;font-size:12px;overflow-wrap:anywhere}.warn{border-left:4px solid #d97706;padding-left:8px}
.row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.snd{font:inherit;text-align:left;min-height:64px;padding:8px;border:1px solid #8887;border-radius:10px;background:#8881;color:inherit;cursor:pointer}
.snd b{display:block;font-size:15px}.snd span{display:block;font-size:13px}.snd[aria-pressed=true]{background:#2563eb;border-color:#2563eb;color:#fff}
.clips{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}figure{margin:0}video{width:100%;background:#000;border-radius:8px}
table{border-collapse:collapse;width:100%}th,td{border:1px solid #8886;padding:5px;text-align:left;vertical-align:top;font-size:13px}td{overflow-wrap:anywhere}
#bar{position:fixed;left:0;right:0;bottom:0;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:Canvas;border-top:1px solid #8886;display:flex;gap:10px;align-items:center}
#now{flex:1;min-width:0}#stop{font:inherit;min-width:96px;min-height:44px;border-radius:10px;border:1px solid #8887;cursor:pointer}
@media(max-width:600px){.row,.clips{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.clips{grid-template-columns:minmax(0,1fr)}}"""
JS = """const audio=new Audio(),now=document.getElementById('now'),videos=[...document.querySelectorAll('video')];let cur=null;
function clear(){if(cur)cur.setAttribute('aria-pressed','false');cur=null;now.textContent='กดปุ่มเพื่อฟัง'}
function stop(){audio.pause();clear()}
document.querySelectorAll('.snd').forEach(b=>b.addEventListener('click',()=>{stop();videos.forEach(v=>v.pause());
 cur=b;b.setAttribute('aria-pressed','true');now.textContent='กำลังเล่น '+b.querySelector('b').textContent;
 audio.src=b.dataset.src;audio.play().catch(err=>{if(err.name!=='AbortError'){console.error(err);now.textContent='เล่นไม่ได้: '+err.name}})}));
audio.addEventListener('ended',clear);
videos.forEach(v=>v.addEventListener('play',()=>{stop();videos.forEach(o=>o!==v&&o.pause())}));
document.getElementById('stop').addEventListener('click',()=>{stop();videos.forEach(v=>v.pause())});"""

OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'index.html').write_text(
    '<!doctype html><html lang="th"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
    f'<title>AVEGEE SFX1 — เลือกเสียง</title><style>{CSS}</style><h1>AVEGEE — เลือกเสียงต่อสู้และเสียงหุ่นยนต์</h1>'
    '<p>ตัวอย่างให้เลือกเท่านั้น ยังไม่ใส่ในเกมและยังไม่แก้ Trailer · กดเล่นทีละเสียง กดตัวใหม่ตัวเก่าหยุด · ตอบกลับเป็นรหัสได้เลย</p>'
    + ''.join(parts) + f'<div id="bar"><div id="now">กดปุ่มเพื่อฟัง</div><button id="stop">หยุด</button></div><script>{JS}</script></html>',
    encoding='utf-8')
print('wrote', OUT / 'index.html', 'buttons', sum(p.count('class="snd"') for p in parts))
