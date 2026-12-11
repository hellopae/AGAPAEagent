from core import *
from clips_other import C
ZONES=['th','asia','west','cyberhell']
# ---------------- combat atlases (combat-animation-v1/manifest.json)
def atlas_clips():
    m=json.load(open(R+'img/combat-animation-v1/manifest.json'))['sprites']
    want=['crew:th:plerng:idle','boss:th:zone-boss','crew:asia:guard','crew:asia:guard:idle','boss:asia:boss-tester','crew:cyberhell:guard']
    out=[]
    for key in want:
        rec=m[key]; im=load(rec['src']); fw,fh=rec['frameWidth'],rec['frameHeight']; ax,ay=rec['anchor']
        PADX=60; W=fw+2*PADX; H=fh+40
        for mode,anim in rec['modes'].items():
            fr=[]
            for f in anim['frames']:
                cx=(f%rec['cols'])*fw; cy=(f//rec['cols'])*fh
                layer=Image.new('RGBA',(W,H),(0,0,0,0))
                layer.alpha_composite(im.crop((cx,cy,cx+fw,cy+fh)),(PADX,20))
                fr.append(layer)
            c=C('combat',f'combat-{key.replace(":","-")}-{mode}',fr,anim['durations'],rec['src'],f'{key} · {mode}',20+ay-0,
                f"{len(fr)} เฟรม {anim['durations']} ms · atlas {rec['cols']}x{rec['rows']} {fw}x{fh} · anchor {rec['anchor']}",loop=bool(anim.get('loop')))
            out.append(c)
    return out
# ---------------- story walk (side 4 frames x 690x700 + vertical 4x2)
STORY={'th:zone-boss':'img/zone-boss-walk-v1.webp','asia:zone-boss':'img/Asia/zone-boss-asia-walk-v1.webp','west:zone-boss':'img/West/zone-boss-west-walk-v1.webp',
 'cyberhell:zone-boss':'img/CyberHell/zone-boss-cyberhell-walk-v1.webp','asia:char-musashi-asia':'img/z2-events/char-musashi-asia-walk-v1.webp','west:char-home67':'img/z3-events/char-home67-walk-v1.webp'}
def story_clips():
    out=[]
    H=300; PAD=10; W=460
    K=H/700.0*0.82   # px per source px so a 700px frame becomes ~246 px (82*3)
    for key,src in STORY.items():
        z,name=key.split(':')
        im=load(src); fw,fh=690,700
        fr=[]
        for i in range(4):
            layer=Image.new('RGBA',(W,H),(0,0,0,0))
            r=im.crop((i*fw,0,(i+1)*fw,fh)); r=r.resize((int(fw*K*1.0),int(fh*K*1.0)),Image.LANCZOS)
            paste_part(layer,r,W/2-r.width/2,H-PAD-r.height)
            fr.append(layer)
        out.append(C('story',f'story-side-walk-{name}-{z}',fr,[125]*4,src,f'{name} side walk · {z}',H-PAD,'4 เฟรม 690x700 · 125 ms/เฟรม (drawStandee)'))
        vp=f'img/crew-walk-vertical/{z}/{name}.webp'
        v=load(vp); cw=v.width/4; ch=v.height/2
        for row,dn in [(0,'down'),(1,'up')]:
            fr=[]
            for i in range(4):
                layer=Image.new('RGBA',(W,H),(0,0,0,0))
                r=v.crop((int(i*cw),int(row*ch),int((i+1)*cw),int((row+1)*ch)))
                hh=(H-PAD)*0.82*(246/ (H-PAD))  # same on-screen height as side frame
                hh=246; ww=hh*cw/ch
                r=r.resize((int(ww),int(hh)),Image.LANCZOS)
                paste_part(layer,r,W/2-r.width/2,H-PAD-r.height)
                fr.append(layer)
            out.append(C('story',f'story-vertical-{dn}-{name}-{z}',fr,[14/190*1000]*4,vp,f'{name} walk {dn} · {z}',H-PAD,'4 เฟรม · 14 หน่วย/เฟรม @190 u/s = 73.7 ms'))
    return out
# ---------------- minigame strips
def strip_frames(path,cw,ch,n,cols=None,rows=1,order=None,scale=1.0):
    im=load(path); fr=[]
    cols=cols or n
    for i in (order if order is not None else range(n)):
        cx=(i%cols)*cw; cy=(i//cols)*ch
        r=im.crop((cx,cy,cx+cw,cy+ch))
        if scale!=1: r=r.resize((int(cw*scale),int(ch*scale)),Image.LANCZOS)
        fr.append(r)
    return fr
def minigame_clips():
    out=[]
    def add(cid,path,cw,ch,n,durs,title,note,order=None,cols=None,loop=True,flip=False):
        fr=strip_frames(path,cw,ch,n,cols=cols,order=order)
        if flip: fr=[mirror(f) for f in fr]
        c=C('minigame',cid,fr,durs,path,title,ch-4,note,loop=loop); out.append(c)
    # stone yard: lan-yama-carry/lift (224x256 cells, 8 each)
    add('mg-lan-yama-carry-walk','img/minigames/lan-yama-carry.webp',224,256,8,[285]*4,'lan-yama-carry · เดิน (เฟรม 4,5,6,7)','เกมเล่นเฟรม 4/5 หรือ 6/7 ตามก้าว (STRIDE .57s ต่อก้าว ≈ 285 ms/เฟรม) ตามฟังก์ชัน pose()',order=[4,5,6,7])
    add('mg-lan-yama-carry-all','img/minigames/lan-yama-carry.webp',224,256,8,[250]*8,'lan-yama-carry · ทั้ง 8 เฟรมตามลำดับไฟล์','ลำดับไฟล์ ความเร็วสมมติ 250 ms (เกมเลือกเฟรมตามสถานะ ไม่ใช่ลูปเวลา)')
    add('mg-lan-yama-lift','img/minigames/lan-yama-lift.webp',224,256,8,[170]*8,'lan-yama-lift · ยกหิน (0→7)','LIFT 1.36 วินาที / 8 เฟรม = 170 ms · ตอนวางหินเล่นย้อนกลับ',loop=False)
    add('mg-lokan-yama-jump','img/minigames/lokan-yama-jump.webp',256,256,8,[120]*8,'lokan-yama-jump · 8 เฟรม','ความเร็วสมมติ 120 ms (เกมเลือกเฟรมตามจังหวะเชือก)')
    add('mg-yama-mirror-reach','img/minigames/yama-mirror-reach.webp',320,400,4,[200]*4,'yama-mirror-reach · 4 เฟรม','ความเร็วสมมติ 200 ms (เกมเลือกเฟรมตามมุมกระจก)')
    add('mg-hero-yama-meditate','img/minigames/hero-yama-meditate-sd.webp',192,320,12,[100]*12+[100]*10,'hero-yama-meditate-sd · หายใจ 12 เฟรม','pose=round(11*(.5-.5cos(pi*breath))) → ไป-กลับ 0→11→0 ความเร็วสมมติ 100 ms',order=list(range(12))+list(range(10,0,-1)))
    # rope cast: 768x660 = 3 cols x 3 rows of 256x220
    fr=strip_frames('img/minigames/lokan-rope-cast.webp',256,220,9,cols=3)
    out.append(C('minigame','mg-lokan-rope-cast',fr,[150]*9,'img/minigames/lokan-rope-cast.webp','lokan-rope-cast · 3 คอลัมน์ x 3 แถว (ลำดับแถวต่อแถว)',216,'column=ผู้ถือเชือก frame=แถว (เกมเลือกตามจังหวะ) · แสดงทั้ง 9 ช่อง ความเร็วสมมติ'))
    return out
if __name__=='__main__':
    cs=atlas_clips()+story_clips()+minigame_clips(); print(len(cs))
    for c in cs: print(c['id'],len(c['frames']),c['frames'][0].size)
