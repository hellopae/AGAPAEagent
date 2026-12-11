import json, os, sys
from lib import *
OUT='/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/2026-12-11-crew-anim/'
os.makedirs(OUT,exist_ok=True)
d=json.load(open('../sheets.json'))
ZONES=['th','asia','west','cyberhell']
ZN={'th':'โซน 1 th','asia':'โซน 2 asia','west':'โซน 3 west','cyberhell':'โซน 4 cyberhell'}
CH_ORDER=['taan','plerng','dam','kan','boon','guard','nira']
POSES=['ข้าง','เดินลง (หน้า)','เดินขึ้น (หลัง)']
POSE_SHORT=['ข้าง','ลง','ขึ้น']

def poses_frames(info,K,n):
    """list of n ticks; each = [side,down,up] RGBA cells"""
    nside=8 if info['rig'] else 4
    out=[]
    for t in range(n):
        si=t*nside//n; vi=t*4//n
        out.append([side_cell(info,si,K),vert_cell(info,vi,0,K),vert_cell(info,vi,1,K)])
    return out
def save_gif(frames,durs,path):
    pal=[f.convert('RGB').quantize(colors=255,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE) for f in frames]
    pal[0].save(path,save_all=True,append_images=pal[1:],duration=durs,loop=0,disposal=2,optimize=False)
def text_c(dr,cx,y,s,f,fill=(235,235,235)):
    w=dr.textlength(s,font=f); dr.text((cx-w/2,y),s,font=f,fill=fill)
def ticks_for(info_list):
    n=8 if any(i['rig'] for i in info_list) else 4
    return n, TICK4*4/n

report={}
# ---------- per character
K=2
CW,CH,PB=cell_dims(K)
fl=font(20); fn=font(26)
border_issues=[]
for z in ZONES:
    for k in CH_ORDER:
        info=d[f'{z}:{k}']
        n,tick=ticks_for([info])
        fr=poses_frames(info,K,n)
        W=CW*3; H=CH+34+40
        frames=[]
        for t in range(n):
            im=Image.new('RGBA',(W,H),BG); dr=ImageDraw.Draw(im)
            for p in range(3):
                c=fr[t][p]; im.alpha_composite(c,(p*CW,0))
                if touches_border(c): border_issues.append((z,k,p,t))
                text_c(dr,p*CW+CW/2,CH+4,POSES[p],fl,(190,190,200))
            dr.line([(0,CH-PB),(W,CH-PB)],fill=(70,70,78),width=1)
            text_c(dr,W/2,CH+34,f'{k}  ·  {info["name"]}  ·  {ZN[z]}',fn)
            frames.append(im)
        save_gif(frames,fit_lines_ms(n,tick),OUT+f'{z}-{k}.gif')
print('individual done; border issues:',border_issues)
json.dump(border_issues,open('border.json','w'))

# ---------- per zone (portrait: 7 rows x 3 poses)
K=1.5; CW,CH,PB=cell_dims(K); NAMEW=170; HDR=34
fl=font(18); fn=font(20)
allinfo=[d[f'{z}:{k}'] for z in ZONES for k in CH_ORDER]
for z in ZONES:
    n=8; tick=TICK4*4/n
    cache={k:poses_frames(d[f'{z}:{k}'],K,n) for k in CH_ORDER}
    W=NAMEW+CW*3; H=HDR+CH*7
    frames=[]
    for t in range(n):
        im=Image.new('RGBA',(W,H),BG); dr=ImageDraw.Draw(im)
        for p in range(3): text_c(dr,NAMEW+p*CW+CW/2,6,POSES[p],fl,(190,190,200))
        for r,k in enumerate(CH_ORDER):
            y=HDR+r*CH
            for p in range(3): im.alpha_composite(cache[k][t][p],(NAMEW+p*CW,y))
            dr.line([(0,y+CH-PB),(W,y+CH-PB)],fill=(58,58,64),width=1)
            dr.text((8,y+CH-PB-52),k,font=fl,fill=(150,150,160))
            dr.text((8,y+CH-PB-28),d[f'{z}:{k}']['name'],font=fn,fill=(240,240,240))
        frames.append(im)
    save_gif(frames,fit_lines_ms(n,tick),OUT+f'zone-{z}-all.gif')
    print('zone',z,os.path.getsize(OUT+f'zone-{z}-all.gif')/1e6,'MB')

# ---------- all (4 zones x 7 chars, each 3 poses)
K=0.9; CW,CH,PB=cell_dims(K); LEFTW=74; HDR=44; LAB=34
fl=font(12); fn=font(15); fz=font(15)
n=8; tick=TICK4*4/n
cache={(z,k):poses_frames(d[f'{z}:{k}'],K,n) for z in ZONES for k in CH_ORDER}
W=LEFTW+CW*3*7; H=HDR+(CH+LAB)*4
frames=[]
for t in range(n):
    im=Image.new('RGBA',(W,H),BG); dr=ImageDraw.Draw(im)
    for c,k in enumerate(CH_ORDER):
        gx=LEFTW+c*CW*3
        text_c(dr,gx+CW*1.5,4,k,fn,(255,220,140))
        for p in range(3): text_c(dr,gx+p*CW+CW/2,26,POSE_SHORT[p],fl,(150,150,160))
        if c: dr.line([(gx,HDR-4),(gx,H)],fill=(55,55,62))
    for r,z in enumerate(ZONES):
        y=HDR+r*(CH+LAB)
        dr.text((6,y+CH//2-8),f'zone\n{z}',font=fz,fill=(255,220,140))
        for c,k in enumerate(CH_ORDER):
            gx=LEFTW+c*CW*3
            for p in range(3): im.alpha_composite(cache[(z,k)][t][p],(gx+p*CW,y))
            text_c(dr,gx+CW*1.5,y+CH+4,d[f'{z}:{k}']['name'],fn)
        dr.line([(LEFTW,y+CH-PB),(W,y+CH-PB)],fill=(58,58,64),width=1)
    frames.append(im)
save_gif(frames,fit_lines_ms(n,tick),OUT+'crew-guard-all.gif')
print('all',W,H,os.path.getsize(OUT+'crew-guard-all.gif')/1e6,'MB')
