from compose import *
@lru_cache(None)
def skull(z):
 if z in ('asia','cyberhell'):return head('asia-shards' if z=='asia' else 'cyberhell-thorns')
 a=np.array(walk(z,1))
 p=[(40,139),(110,140),(123,141),(140,149),(157,154),(180,159),(220,160)] if z=='th' else [(80,136),(138,138),(148,139),(150,137),(164,140),(172,141),(185,151),(206,157),(237,158),(265,155)]
 m=(Y<=line(p))&(a[:,:,3]>=128)
 a[~m]=0;a[m,3]=255
 return a,m
@lru_cache(None)
def upper(n):
 z=zone(n)
 a=gen(n).copy()
 if n=='th-thorns':a=shift(a,-1,1)
 if n.startswith('west-') and n!='west-thorns':a=shift(a,9,0)
 h,m=skull(z)
 p={'th':[(30,137),(104,138),(121,139),(144,147),(169,152),(192,148),(215,140)],'asia':[(50,138),(150,137),(169,140),(199,154),(225,157),(240,151)],'west':[(60,137),(143,138),(160,136),(169,138),(189,150),(215,155),(244,153),(267,139)],'cyberhell':[(100,145),(171,142),(186,147),(218,155),(249,155),(271,143)]}[z]
 keep=Y>=line(p)
 if n=='th-thorns':keep|=(X<85)&(Y>45)|((X<118)&(Y>=115))|((X>205)&(Y>=121))
 if n=='west-thorns':keep|=((X<=124)&(Y>=86))|((X<=150)&(Y>=120))|((X>=252)&(Y>=132))
 if n=='asia-thorns':keep|=(X<144)&(Y>=110)|((X<170)&(Y>=128))
 if n=='th-shards':keep|=(X>204)&(Y>=124)
 if n=='cyberhell-shards':keep|=(X>238)&(Y>=142)
 if n=='th-carry':keep&=~((X<113)&(Y<141))
 if n=='th-thorns':keep&=~((X>191)&(X<218)&(Y<144)&(X<211-(Y-129)*.75))
 if n=='west-carry':keep&=~((X>=231)&(Y<155))
 if n=='west-shards':keep&=~((X>=235)&(Y<152))
 if z=='cyberhell':keep&=~((X<152)&(Y<149))
 if n=='asia-carry':keep&=~((X<142)&(Y<144))
 a[~keep|m]=0
 if z=='cyberhell':
  # translate original embroidery onto the shoulder
  b=shift(np.array(walk(z,1)),6,0)
  r,g,bl,_=b.astype(int).transpose(2,0,1)
  ink=(g-r>-10)&(g>72)&(X>=145)&(X<175)&(Y>=151)&(Y<169)
  reg=(X>139)&(X<172)&(Y>146)&(Y<172)&(a[:,:,3]>127)
  remove=binary_dilation((a[:,:,1].astype(int)-a[:,:,0]>-10)&reg)&reg
  yi,xi=distance_transform_edt(remove,return_distances=False,return_indices=True)
  a[remove]=a[yi[remove],xi[remove]]
  a[(X<151)&(Y<152)]=0
  a[ink]=b[ink]
  Image.fromarray(ink).save('masks/'+n+'-rune.png')
 return a,h,m
# lower outline of the belt, pouch, tunic hem, forearms and loads
limits={
 'th':[(0,228),(80,233),(108,246),(116,243),(125,218),(140,218),(142,233),(169,235),(189,238),(320,238)],
 'west':[(0,245),(137,243),(152,249),(181,252),(190,256),(201,256),(222,246),(241,243),(320,257)],
 'asia':[(0,233),(110,235),(135,248),(151,251),(165,226),(169,254),(187,256),(192,222),(216,223),(219,240),(280,254)],
 'cyberhell':[(0,235),(145,235),(178,237),(188,230),(219,229),(241,233),(320,235)]}
def prelim(n,i):
 z=zone(n)
 a,h,m=upper(n)
 a=a.copy()
 s=dy[i-1]
 p=limits[z]
 if n=='th-shards':p=p[:5]+[(165,235),(195,238),(315,240)]
 if n=='th-thorns':p=[(0,224),(90,226),(97,235),(119,248),(128,244),(138,219),(152,219),(153,235),(186,237),(300,238)]
 if n=='asia-carry':p=p[:8]+[(216,222),(240,219),(300,219)]
 a[Y>line(p)]=0
 top=shift(over(a,h),y=s)
 w=np.array(walk(z,i))
 # exclude swinging arms, sleeves and stray hand edges
 y0={'th':210,'west':223,'asia':217,'cyberhell':220}[z]
 l={'th':[80,89,76,63,71,74,76,71],'west':[124,130,144,128,130,124,140,124],'asia':[110,141,116,94,104,105,134,106],'cyberhell':[141,147,151,128,150,148,151,136]}[z][i-1]
 r={'th':[171,172,215,212,205,185,210,175],'west':[245]*8,'asia':[220,220,240,240,240,240,208,220],'cyberhell':[238,226,244,244,224,223,218,230]}[z][i-1]
 low=(Y>=y0+s)&((X>=l)|(Y>=[243,253,244,241,247,252,249,243][i-1]))&((X<=r)|(Y>=[222,228,224,216,232,237,230,221][i-1]))
 if z=='th':low&=~((X<94)&(Y<238)&(i==2))&~((X<83)&(Y<225)&(i in [3,7]))
 if z=='asia':low&=~((X<137)&(Y<245)&(i==2))
 if z=='cyberhell':low&=~((X<155)&(Y<248)&(i in [5,6,2]))&~((X<155)&(Y<237)&(i in [3,7]))
 if z=='th':
  low&=~((X<102)&(Y<238)&(i in [4,5,8]))&~((Y<219)&(X>169)&(i in [1,2,8]))
  low&=~((Y<229)&(X<95)&(i in [3,7]))
 if z=='west':
  low&=~((X>230)&(Y<232)&(i in [2,6,8]))&~((X<150)&(Y<243)&(i in [2,6]))
  low|=(Y>=234)&(X>=102)&(X<143)&(i in [2,6])
  low|=(Y>=218)&(X>=205)&(X<260)&(i in [3,7])
 if z=='asia':
  low&=~((X<133)&(Y<246)&(i in [4,5,8]))
  low|=(Y>=236)&(X>93)&(X<147)&(i==2)
  low&=~((X>205)&(Y<221))
 if z=='cyberhell':
  low&=~((X>221)&(Y<229)&(i in [1,2,3,6,8]))
  low|=(Y>=238)&(X>=121)&(X<156)&(i in [2,4,6])
 lower=cut(w,low&(top[:,:,3]==0))
 return over(lower,top),top,lower
if __name__=='__main__':
 neck=Image.new('RGB',(400,360))
 for j,n in enumerate(fresh):
  f=prelim(n,1)[0]
  neck.paste(matte(Image.fromarray(f)).crop((85,105,285,177)),(j%2*200,j//2*72))
  sheet=Image.new('RGB',(384,384))
  for i in range(8):
   a=prelim(n,i+1)[0]
   x=58 if zone(n)=='th' else 84
   sheet.paste(matte(Image.fromarray(a)).crop((x,176,x+192,272)),(i%2*192,i//2*96))
  sheet.save('inputs/'+n+'-hip.png')
 neck.save('inputs/neck.png')
 panel([prelim(n,1)[0] for n in fresh],(0,50,320,270),1,3,'trial')
