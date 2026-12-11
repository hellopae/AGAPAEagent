from core import *
RIG=json.load(open('../rigs.json'))
ZONES=['th','asia','west','cyberhell']
def C(group,cid,frames,durs,src,title,ay,note='',loop=True,kind='anim'):
    return dict(group=group,id=cid,frames=frames,durs=durs,src=src,title=title,note=note,loop=loop,ay=ay,kind=kind)
# ---------------- nira rig idle (hybrid json)
def nira_clips():
    out=[]; S=200; W=340; H=270; PAD=14
    for z in ZONES:
        j=json.load(open(R+f'img/nira-rig-v1/{z}/nira-{z}-hybrid.json'))
        fr=[draw_parts(j['src'],p,S,W,H,W/2,H-PAD) for p in j['clips']['idle']]
        out.append(C('nira',f'nira-rig-idle-{z}',fr,[1300,320,110,430],j['src'],f'Nira rig idle · {z}',H-PAD,'4 เฟรม [1300,320,110,430] ms (จาก nira-th.json; โซนอื่นสมมติเท่ากัน)'))
    return out
# ---------------- worker rigs
WK_W=720; WK_H=520; WK_AX=WK_W/2; WK_AY=WK_H-30
def cell_layer(path, parts, dx=0):
    """parts [x,y,w,h,atX,atY] in a 320 cell whose foot is (160,320); render 1:1 onto canvas with foot at (WK_AX,WK_AY)"""
    im=load(path); layer=Image.new('RGBA',(WK_W,WK_H),(0,0,0,0))
    for (x,y,w,h,ax_,ay_) in parts:
        r=im.crop((x,y,x+w,y+h))
        paste_part(layer,r,WK_AX-160+dx+ax_,WK_AY-320+ay_)
    return layer
def scale_about_foot(layer,k):
    if abs(k-1)<1e-6: return layer
    return layer.transform(layer.size,Image.AFFINE,(1/k,0,WK_AX-WK_AX/k,0,1/k,WK_AY-WK_AY/k),resample=Image.BICUBIC)
ROWN={0:'idle',1:'walk',2:'build',3:'escort',4:'down',5:'up',6:'chopThorns',7:'collectShards',8:'repair',9:'supervise',10:'carryThorns',11:'carryShards'}
def worker_clips():
    out=[]
    v2=RIG['workerV2']
    for z in ZONES:
        if z=='th': src=RIG['thMeal']['walkSrc']; parts=RIG['thMeal']['walk']
        else: src=RIG['region'][z]['walkSrc']; parts=RIG['region'][z]['walk']
        fr=[cell_layer(src,[p]) for p in parts]
        out.append(C('worker',f'worker-side-walk-{z}',fr,[88]*8,src,f'Worker side walk · {z}',WK_AY,'8 เฟรม · เกมผูกกับระยะเดิน (distance/8) ใช้ 88 ms/เฟรม ตามโค้ด fallback'))
        if z=='th': msrc=RIG['thMeal']['src']; meal=RIG['thMeal']['parts']
        else: msrc=RIG['region'][z]['src']; meal=RIG['region'][z]['meal']
        seq=[('receive',285),('lift',170),('openMouth',155),('biteFood',170),('bittenFood',355),('swallow',400)]
        fr=[cell_layer(msrc,[meal[n]]) for n,_ in seq if n in meal]
        durs=[d for n,d in seq if n in meal]
        out.append(C('worker',f'worker-meal-eat-{z}',fr,durs,msrc,f'Worker meal (eat) · {z}',WK_AY,'receive>lift>openMouth>biteFood>bittenFood>swallow ตาม EAT_POSES'))
        rig=RIG['workerRigs'][z]; fit=(v2.get(z) or {}).get('fit') or {}
        for page in ['walk','work']:
            pg=rig[page]
            for row,frames in pg['rows'].items():
                row=int(row)
                if row in (1,10,11): continue   # 1: replaced by the 8-frame side walk; 10/11: carry rows (Codex is redrawing carry)
                f=fit.get(str(row)) or {}
                k=f.get('scale',1); dx=f.get('dx',0)
                fr=[scale_about_foot(cell_layer(pg['src'],parts,dx=dx),k) for parts in frames]
                out.append(C('worker',f'worker-rig-{ROWN[row]}-{z}',fr,[160]*4,pg['src'],f'Worker row {row} {ROWN[row]} · {z}',WK_AY,f'4 เฟรม 160 ms · fit scale {k} dx {dx}'))
    return out
if __name__=='__main__':
    cs=nira_clips()+worker_clips(); print(len(cs))
    sel=[c for c in cs if c['id'] in ('nira-rig-idle-th','worker-side-walk-th','worker-side-walk-asia','worker-meal-eat-west','worker-rig-repair-th','worker-rig-down-cyberhell')]
    hw,hh=WK_W//2,WK_H//2
    sheet=Image.new('RGBA',(hw*8,hh*len(sel)),BG)
    for r,c in enumerate(sel):
        for i,f in enumerate(c['frames'][:8]):
            f=f.resize((f.width//2,f.height//2)); sheet.alpha_composite(f.crop((0,0,hw,hh)),(i*hw,r*hh))
    sheet.convert('RGB').save('t_w.png'); print(sheet.size)
