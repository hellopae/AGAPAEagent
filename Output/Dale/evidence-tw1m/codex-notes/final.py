from build import *
@lru_cache(None)
def decode(name):
 a=np.array(Image.open('raw/'+name+'.png').convert('RGBA').resize((400,360) if name=='neck' else (384,384),1))
 r,g,b,_=a.astype(int).transpose(2,0,1)
 bg=(b>g+3)&(g>r+3)&(b>r+10)
 a[bg,3]=np.clip((100-r[bg])*2.9,0,255)
 a[bg&(a[:,:,3]<255),:3]=[11,8,12]
 a[a[:,:,3]<42]=0
 return a
def blend(out,a,m):
 t=np.clip(distance_transform_edt(m)/3,0,1)
 t[m&((a[:,:,3]<255)|(out[:,:,3]<255))]=1
 out[m]=np.rint(t[m,None]*a[m]+(1-t[m,None])*out[m])
def fillgap(a,m):
 if not m.any():return
 ink=(lum(a)<30)&(a[:,:,3]==255)
 yi,xi=distance_transform_edt(~ink,return_distances=False,return_indices=True)
 a[m]=a[yi[m],xi[m]]
@lru_cache(None)
def fixed(n):
 z=zone(n)
 u,h,m=upper(n)
 u=u.copy();h=h.copy()
 if n=='th-shards':u[(X<111)&(Y<142)]=0
 k=fresh.index(n)
 x=k%2*200;y=k//2*72
 a=np.zeros_like(u)
 a[105:177,85:285]=decode('neck')[y:y+72,x:x+200]
 l,r={'th':(100,174),'asia':(138,207),'west':(123,222),'cyberhell':(148,212)}[z]
 if n=='asia-thorns':l=182
 neck=(X>=l)&(X<=r)&(Y>128)&~m&binary_dilation(m,iterations=6)&(Y<=159)
 if z=='cyberhell':neck&=~read('masks/'+n+'-rune.png').astype(bool)
 if n=='th-shards':neck&=X<143
 if n=='cyberhell-shards':neck&=X<197
 blend(u,a,neck)
 if n=='th-shards':u[(X<111)&(Y<142)]=0
 if n=='th-thorns':u[(X>=203)&(X<216)&(Y<line([(203,145),(206,143),(210,138),(215,134)]))]=0
 if z=='cyberhell':u[(X<150)&(Y<153)]=0
 solid=(u[:,:,3]>=128)|m
 holes=binary_fill_holes(solid)&~solid&(Y<176)
 fillgap(u,holes);neck|=holes
 contact=m&binary_dilation((u[:,:,3]>0)&~m,np.ones((3,3)))
 corr=contact&(lum(h)>35)
 fillgap(h,corr)
 return over(u,h),m,u,neck|corr
def protection(n):
 p={
 'th-carry':[(0,205),(96,200),(126,204),(186,205),(320,210)],
 'th-thorns':[(0,226),(92,226),(102,220),(106,215),(109,214),(121,211),(172,208),(196,208),(320,210)],
 'th-shards':[(0,202),(109,202),(125,210),(143,221),(162,230),(193,235),(320,240)],
 'asia-thorns':[(0,204),(135,204),(152,207),(192,216),(205,216),(211,211),(219,214),(225,224),(232,242),(320,248)],
 'asia-carry':[(0,203),(146,207),(166,211),(200,213),(222,211),(320,213)],
 'west-carry':[(0,220),(170,218),(201,219),(226,220),(320,219)],
 'west-thorns':[(0,236),(119,236),(125,225),(130,213),(138,206),(217,214),(234,211),(320,220)],
 'west-shards':[(0,216),(158,215),(177,225),(195,237),(217,246),(320,250)],
 'cyberhell-carry':[(0,211),(146,206),(184,212),(230,213),(320,217)],
 'cyberhell-shards':[(0,210),(149,210),(168,222),(192,226),(219,232),(320,232)]}[n]
 return Y<=line(p)
def lineleft(p,s):return np.interp(Y-s,*zip(*p))
def build(n,i):
 z=zone(n)
 s=dy[i-1]
 f,top,lower=prelim(n,i)
 t,h,u,neck=fixed(n)
 f[:176]=shift(t,y=s)[:176];top[:176]=f[:176]
 x=58 if z=='th' else 84
 a=np.zeros_like(f)
 j=(i-1)%2*192;k=(i-1)//2*96
 a[176:272,x:x+192]=decode(n+'-hip')[k:k+96,j:j+192]
 bottom={
 'th':[(58,239),(82,242),(92,246),(119,249),(127,240),(145,239),(168,237),(207,230),(249,230)],
 'asia':[(84,252),(119,253),(141,256),(163,251),(180,257),(196,253),(204,234),(234,232),(254,226)],
 'west':[(84,245),(113,248),(138,251),(159,253),(186,256),(208,256),(226,248),(244,237),(275,235)],
 'cyberhell':[(84,244),(139,242),(148,239),(166,240),(184,237),(199,231),(228,230),(261,227)]}[z]
 high={'th':205,'asia':203,'west':212,'cyberhell':207}[z]
 lock=shift(protection(n),y=s)&(top[:,:,3]>0)
 waist=(X>x+1)&(X<x+190)&(Y>=high+s)&(Y<=line(bottom))&~lock
 # opaque contact ink at hand / belt and underside of basket
 for xx,yy in {'th-thorns':[(99,219),(100,219),(101,219),(100,221)],'west-shards':[(252,244),(253,244)],'cyberhell-shards':[(144,207),(146,208),(148,209),(149,210)]}.get(n,[]):
  f[yy+s,xx]=top[yy+s,xx]=[11,8,12,255]
 if z=='th':
  # Retain complete bare lead and trailing legs beneath the edited hem
  bottom=line([(58,244),(78,246),(95,249),(110,248),(127,239),(154,240),(181,241),(207,235)])
  if i==2:bottom=np.where(X<102,252,bottom)
  if i==6:bottom=np.where(X<108,247,bottom)
  if i in [3,7]:bottom=np.where(X>156,233,bottom)
  waist=(X>x+1)&(X<x+190)&(Y>=high+s)&(Y<=bottom)&~lock
  if n=='th-thorns':
   # isolate hand outline from the image edit and restore clean pouch from the matching belt
   # Keep every finger from F1, including the silhouette below the closed fist
   if i in [3,6]:
    q=7 if i==3 else 5
    ref=decode(n+'-hip')[(q-1)//2*96:(q-1)//2*96+96,0:192]
    a[198:248,66:125]=ref[22:72,8:67]
   region=(X<lineleft([(203,106),(218,100),(225,96),(230,92),(236,81),(241,75)],s))&(Y<237+s)&~lock
   a[region]=0
   a[(X<=95)&(Y<226+s)&~lock]=0
   if i==3:a[(X<lineleft([(222,99),(230,93),(235,94),(240,91),(244,84)],s))&(Y<243+s)&~lock]=0
 if z=='asia':
  waist|=(Y>=210+s)&(Y<=245)&(X>199)&(X<240)&~lock
  if n=='asia-thorns':
   # remove the duplicate trouser outline behind the fist
   arm=shift(polygon([(206,193),(240,182),(273,203),(276,250),(234,250),(232,226),(218,214),(209,209)]),y=s)
   lock&=~((X>=212)&(Y>=210+s)&~arm)
   waist|=(X>=210)&(X<=234)&(Y>=209+s)&(Y<=246)&~arm
   # cut along pants in regenerated image, never through the fingers
   a[(X>217)&(Y<225+s)&(X<230)&~arm&(a[:,:,1]>a[:,:,0])]=0
  if i==4:waist|=(X>104)&(X<166)&(Y>240)&(Y<=258)
 if z=='west':
  waist|=(X>=212)&(X<270)&(Y>=221+s)&(Y<=247)&~lock
  if n=='west-thorns':
   a[(X<=122)&(Y<237+s)]=0
   if i==4:
    a[222:258,106:166]=decode('west-thorns-hip')[334:370,214:274]
   if i==6:
    a[222:258,201:254]=decode(n+'-hip')[238:274,117:170]
  if i in [2,4,6]:waist|=(X>100)&(X<260)&(Y>=235)&(Y<=257)&~lock
  if i==6:waist|=(X>134)&(X<190)&(Y>242)&(Y<=259)&~lock
 if z=='cyberhell':
  waist|=(X>=110)&(X<=245)&(Y>=215+s)&(Y<=238)&~lock
 if z=='west' and i in [3,7]:waist|=(X>=206)&(X<=254)&(Y>=226)&(Y<=244)&~lock
 if z=='cyberhell':
  if i==4:
   a[214:246,108:164]=decode(n+'-hip')[38:70,24:80]
   a[(X<138)&(Y<242)]=0
  if i in [5,6]:
   src=decode(n+'-hip')[:96,:192]
   base=np.zeros_like(a)
   base[176:272,84:276]=src
   band=(Y>=203)&(Y<=line([(135,233),(151,242),(166,250),(181,249),(191,242),(218,231),(226,228)]))&(X>=128)&(X<231)
   
   blend(a,base,band)
   
  if i in [4,5,6]:waist|=(X>=96)&(X<=206)&(Y>=228)&(Y<=251)&~lock
  if i in [2,8]:waist|=(X>=126)&(X<160)&(Y>=229)&(Y<=245)&~lock
 if z=='asia' and i==7:waist&=(X<163)|(Y<241)
 waist&=~lock&(Y<259)
 w=np.array(walk(z,i))
 edge={'th':229,'asia':229,'west':231,'cyberhell':230}[z]
 restore=(Y>=edge)&~waist&~lock
 f[restore]=w[restore]
 top[restore]=0
 if z=='west':f[(X<115)&(Y<244)&(Y>=220+s)&~lock&~waist]=0
 if z=='cyberhell' and i==6:f[(X<132)&(Y>=234)&(Y<=246)]=0
 # finish under the hem along a curve inside the cloth, preserve supporting leg
 if z=='west' and n=='west-thorns' and i in [4,6]:
  sel=(X<160) if i==4 else (X>205)
  if i==4:
   a[221:258,105:167]=decode(n+'-hip')[141:178,213:275]
  if i==6:
   a[222:258,201:254]=decode(n+'-hip')[238:274,309:362]
  left=lineleft([(240,130),(245,134),(250,139),(257,145)],0)
  right=lineleft([(239,240),(243,233),(246,229),(254,225),(257,222)],0)
  cap=(X<left) if i==4 else (X>right)
  a[cap&sel&(Y>=240)]=0
  fillgap(a,sel&~cap&binary_dilation(cap,iterations=2)&(Y>=241)&(a[:,:,3]>120))
 if z=='cyberhell' and i in [4,5,6]:
  left=lineleft([(230,145),(236,149),(243,145),(248,142),(252,138)],0)
  if i==4:left=lineleft([(230,144),(236,146),(240,144),(246,149)],0)
  cap=X<left
  a[cap&(Y>=235)]=0
  fillgap(a,~cap&binary_dilation(cap,iterations=2)&(Y>=235)&(a[:,:,3]>120))
  if i==6:
   q=(X>=134)&(X<154)&(Y>=244)&(Y<=251)
   a[q]=w[q]
 if n=='th-thorns' and i==6:
  cap=X<lineleft([(224,96),(230,94),(234,92),(239,87),(244,81)],s)
  fillgap(a,~cap&binary_dilation(cap,iterations=2)&(Y>=224)&(a[:,:,3]>120))
 if z=='cyberhell' and i in [5,6]:
  left=lineleft([(232,148),(236,150),(240,151),(244,150),(248,145)],0)
  right=lineleft([(225,225),(229,226),(233,225),(238,224),(242,227)],0)
  edge=((X<left)&(Y>=234)&(Y<246))|((X>right)&(Y>=224)&(Y<239))
  a[edge]=0
  rim=(binary_dilation(edge,iterations=2)&~edge)&(((X<156)&(Y>=234)&(Y<=245))|((X>220)&(Y>=224)&(Y<238)))
  a[rim&(a[:,:,3]>90)]=[15,10,14,255]
 blend(f,a,waist)
 mask=f[:,:,3]>=128
 c,num=label(mask,np.ones((3,3)))
 stray=mask&(c!=np.argmax(np.bincount(c.ravel())[1:])+1)
 holes=binary_fill_holes(mask)&~mask&(Y<259)
 if holes.any() and holes.sum()<10 and not (z=='west' and i==8):
  fillgap(f,holes);waist|=holes;holes[:]=False
 if stray.any():print(n,i,'stray',stray.sum(),(X[stray].min(),Y[stray].min(),X[stray].max(),Y[stray].max()))
 if holes.any() and not (z=='west' and i==8):print(n,i,'holes',holes.sum(),(X[holes].min(),Y[holes].min(),X[holes].max(),Y[holes].max()))
 return f,top,waist,lock
def inspect(ns):
 for n in ns:
  p=Image.new('RGB',(880,4*218))
  for j in range(8):
   f=build(n,j+1)[0]
   p.paste(grid(f,(56,164,276,273),2,False),(440*(j%2),218*(j//2)))
  p.save('check-'+n+'.png')
if __name__=='__main__':
 import sys
 inspect(sys.argv[1:] or fresh)
