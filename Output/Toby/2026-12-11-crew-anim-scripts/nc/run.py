import sys, re, glob
from core import *
import clips_yama, clips_other, clips_rest
METRICS_ONLY='--metrics' in sys.argv
ZONES=['th','asia','west','cyberhell']
GROUPS=[('yama','01-yama-rig'),('nira','02-nira-rig'),('worker','03-worker-rig'),('combat','04-combat-atlas'),('story','05-story-walk'),('minigame','06-minigames')]
def family(c):
    i=c['id']
    if c['group']=='yama':
        for p in ['yama-book-walk','yama-book-idle','yama-combat-idle','yama-combat-hurt','yama-tea','yama-sword']:
            if i.startswith(p): return p
    if c['group']=='worker':
        if 'side-walk' in i: return 'worker-side-walk'
        if 'meal' in i: return 'worker-meal-eat'
        m=re.match(r'worker-rig-([a-zA-Z]+)-',i); return 'worker-rig-'+m.group(1)
    if c['group']=='story':
        return 'story-side' if '-side-' in i else 'story-vertical'
    if c['group']=='combat':
        return 'combat'
    return c['group']
def frame_at(c,t):
    total=sum(c['durs']);
    t=t%total if c.get('loop',True) or True else min(t,total-1)
    for i,d in enumerate(c['durs']):
        if t<d: return c['frames'][i]
        t-=d
    return c['frames'][-1]
def label_lines(c):
    return [c['title'],c['src'],c['note']]
def render_individual(c,path):
    f0=c['frames'][0]; H=f0.height; s=min(1.0,320/H)
    fr=[]
    for f in c['frames']:
        ff=f.resize((max(1,int(f.width*s)),max(1,int(f.height*s))),Image.LANCZOS) if s<1 else f
        fr.append(ff)
    W=max(fr[0].width,560)
    ft=font(13)
    imgs=[]
    base=int(c['ay']*s)
    for ff in fr:
        canvas=Image.new('RGBA',(W,ff.height),BG); canvas.alpha_composite(ff,((W-ff.width)//2,0))
        dr=ImageDraw.Draw(canvas); dr.line([((W-ff.width)//2,base),((W+ff.width)//2,base)],fill=(70,70,78))
        full=Image.new('RGBA',(W,ff.height+3*20+8),BG); full.alpha_composite(canvas,(0,0))
        d2=ImageDraw.Draw(full)
        for k,l in enumerate(label_lines(c)):
            text_c(d2,W/2,ff.height+4+k*20,l,ft,(235,235,235) if k==0 else (160,160,170))
        imgs.append(full)
    save_gif(imgs,c['durs'],path)
def render_overview(cs,path,title,max_w=1700,cols=4):
    # order: by variant then zone
    def zk(c):
        m=re.search(r'-(th|asia|west|cyberhell)$',c['id']); return ZONES.index(m.group(1)) if m else 0
    cs=sorted(cs,key=lambda c:(re.sub(r'-(th|asia|west|cyberhell)$','',c['id']),zk(c)))
    cw=max(c['frames'][0].width for c in cs); ch=max(c['frames'][0].height for c in cs)
    s=min(1.0,(max_w/cols)/cw, 300/ch)
    for attempt in range(4):
        cellw=int(cw*s); cellh=int(ch*s); lab=46
        rows=(len(cs)+cols-1)//cols
        W=cellw*cols; Hh=(cellh+lab)*rows+30
        total=max(sum(c['durs']) for c in cs); total=min(total,3000); step=40 if total>600 else 20
        ticks=list(range(0,int(total),step)) or [0]
        scaled=[[f.resize((max(1,int(f.width*s)),max(1,int(f.height*s))),Image.LANCZOS) for f in c['frames']] for c in cs]
        frames=[];ft=font(12)
        for t in ticks:
            im=Image.new('RGBA',(W,Hh),BG); dr=ImageDraw.Draw(im)
            dr.text((6,6),title,font=font(15),fill=(255,220,140))
            for k,c in enumerate(cs):
                r,cc=divmod(k,cols); x=cc*cellw; y=30+r*(cellh+lab)
                tt=t%sum(c['durs']); idx=len(c['durs'])-1; acc=0
                for i,d in enumerate(c['durs']):
                    if tt<acc+d: idx=i;break
                    acc+=d
                f=scaled[k][idx]
                im.alpha_composite(f,(x+(cellw-f.width)//2,y+int((cellh-f.height))))
                by=y+cellh-int((c['frames'][0].height-c['ay'])*s); dr.line([(x+4,by),(x+cellw-4,by)],fill=(60,60,66))
                nm=re.sub(r'^(combat-|story-|worker-|yama-|mg-|nira-)','',c['id']); nm=nm.replace('crew-','').replace('boss-','')
                parts=nm.split('-'); l1='';l2=''
                for p_ in parts:
                    if len(l1)+len(p_)+1<=max(12,int(cellw/6.6)) and not l2: l1+=('-' if l1 else '')+p_
                    else: l2+=('-' if l2 else '')+p_
                text_c(dr,x+cellw/2,y+cellh+2,l1,ft,(210,210,220)); text_c(dr,x+cellw/2,y+cellh+16,l2,ft,(210,210,220))
            frames.append(im)
        durs=[step]*len(frames)
        save_gif(frames,durs,path)
        sz=os.path.getsize(path)
        if sz<5.5e6: return sz
        s*=0.8
    return sz
def tighten(c,pad=12,pb=10):
    fr=c['frames']; x0=y0=10**9; x1=y1=-1
    for f in fr:
        bb=f.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox()
        if bb: x0=min(x0,bb[0]);y0=min(y0,bb[1]);x1=max(x1,bb[2]);y1=max(y1,bb[3])
    ay=int(round(c['ay'])); y1=max(y1,ay)
    box=(max(0,x0-pad),max(0,y0-pad),min(fr[0].width,x1+pad),min(fr[0].height,y1+pb))
    c['frames']=[f.crop(box) for f in fr]; c['ay']=ay-box[1]
def main():
    allc=yama=None
    clips=clips_yama.yama_clips()+clips_other.nira_clips()+clips_other.worker_clips()+clips_rest.atlas_clips()+clips_rest.story_clips()+clips_rest.minigame_clips()
    for c in clips:
        c['border0']=border_touch(c['frames']); tighten(c)
    metrics=[]
    byg={}
    for c in clips: byg.setdefault(c['group'],[]).append(c)
    for g,folder in GROUPS:
        d=OUT+folder+'/'; os.makedirs(d,exist_ok=True)
        for c in byg.get(g,[]):
            if not METRICS_ONLY: render_individual(c,d+c['id']+'.gif')
            fr=c['frames']; loop=c.get('loop',True)
            ii=cyc_iou(fr) if loop else None
            if not loop and len(fr)>1:
                m=[amask(f) for f in fr]; v=[iou(m[i],m[i+1]) for i in range(len(m)-1)]; ii={'min':min(v),'mean':sum(v)/len(v),'max':max(v)}
            li=lower_iou(fr)
            h=haze_clip(fr); fs=foot_stats(fr)
            metrics.append(dict(group=g,folder=folder,id=c['id'],src=c['src'],title=c['title'],note=c['note'],n=len(fr),durs=c['durs'],loop=loop,iou=ii,low=li,haze=h,foot=fs,empty=empty_frames(fr),border=c['border0'],size=os.path.getsize(d+c['id']+'.gif')))
        fams={}
        for c in byg.get(g,[]): fams.setdefault(family(c),[]).append(c)
        for fam,cs in ([] if METRICS_ONLY else fams.items()):
            sz=render_overview(cs,d+f'_overview-{fam}.gif',f'{fam}  ({len(cs)} clips)')
            print(g,fam,len(cs),round(sz/1e6,2),'MB')
    json.dump(metrics,open('metrics.json','w'),default=lambda o: o.item() if hasattr(o,'item') else str(o))
    print('clips',len(metrics))
if __name__=='__main__': main()
