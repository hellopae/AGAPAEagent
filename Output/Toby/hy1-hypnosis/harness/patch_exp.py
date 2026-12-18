R='/Users/agapae/agapae-work/.toby-worktrees/hy1-hypnosis/'
p=R+'src/battle-fx.js'; s=open(p).read()
s=s.replace("  palmFromThrone:'fx-tn-holy',","  hy_a:'fx-tn-hypa', hy_c:'fx-tn-hypc',\n  palmFromThrone:'fx-tn-holy',",1)
old="    const vortex = flipbook('fx-tn-hypno', {"
new="""    const hy = X.opts.hy;
    const A = hy === 'A' && flipbook('fx-tn-hypa', { x:t.x, y:t.feet - ch * .05, w:ch * 3.2, h:ch * 3.2, ay:.5, sq:.36, rot:k => k * 3, dur:1400, delay:d, still:.4, a:kf([[0, 0], [.12, .8], [.8, .8], [1, 0]]) }) && flipbook('fx-tn-hypa', { x:t.x, y:t.top - ch * .1, w:ch * 1.5, h:ch * 1.5, ay:.5, dur:1400, delay:d, still:.4, a:kf([[0, 0], [.12, .95], [.8, .95], [1, 0]]) });
    const Bx = hy === 'B' && flipbook('fx-tn-hypno', { x:t.x, y:t.feet + ch * .1, w:ch * 2.8, h:ch * 2.8, ay:.9, dur:1500, delay:d, still:.4, a:kf([[0, 0], [.12, .9], [.8, .9], [1, 0]]) });
    const Cx = hy === 'C' && flipbook('fx-tn-hypc', { x:t.x, y:t.top - ch * .2, w:ch * 1.6, h:ch * 1.6, ay:.5, dur:1400, delay:d, still:.4, a:kf([[0, 0], [.12, .95], [.8, .95], [1, 0]]) });
    const vortex = A || Bx || Cx || (!hy || hy === 'chosen') && flipbook('fx-tn-hypno', {"""
assert old in s; s=s.replace(old,new,1)
# the 'old' variant: skip vortex
s=s.replace("    if (!vortex) {\n      spr('fx-hypno-circle'","    if (!vortex && X.opts.hy !== 'oldlook-never') {\n      spr('fx-hypno-circle'",1)
open(p,'w').write(s)
p=R+'src/battle-fx-tex.js'; s=open(p).read()
a="  // FX2b (17 Dec 2569): also on demand"
add="".join(f"  'fx-tn-hyp{k}':{{ w:256, h:256, flip:{{ cols:8, frames:32, cell:256, pad:2 }}, path:`${{FX_DIR}}tsubunova/hyp{k}.webp`, blend:'lighter' }},\n" for k in 'ac')
s=s.replace(a,add+a,1); open(p,'w').write(s)
