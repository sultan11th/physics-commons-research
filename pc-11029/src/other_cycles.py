"""Other periodic orbits: golden mean, and u = (1+sqrt3)/2 -> 1+sqrt3 -> sqrt3 -> ... Usage: python3 -I other_cycles.py VERIFY_PY OUTPUT NAME"""
import sys,importlib.util
s=importlib.util.spec_from_file_location('verify',sys.argv[1]); v=importlib.util.module_from_spec(s); s.loader.exec_module(v)
from decimal import Decimal as Dc,getcontext
P=v.exact_part()[3]; getcontext().prec=190
name=sys.argv[3]
if name=='golden': u,nep,q=(1+Dc(5).sqrt())/2,6,80; visits=(3,4)
else: u,nep,q=1+Dc(3).sqrt(),7,80; visits=None
tr,cyc,ms=v.run(u,(0,1,2),nep,3.0,190,None,q)
rows,st,cres=v.star_check(tr,cyc,ms)
def uval(c): p=sorted(1-float(x) for x in c); return p[2]/p[1]
us=[uval(c) for c in cyc]
if visits is None: visits=[n for n in range(2,nep-1) if us[n]<2 and us[n-1]>2]
with open(sys.argv[2],'w') as f:
    print(name,'u:',[round(x,4) for x in us],file=f)
    for n in sorted(st): print('epoch',n,'constant in (3.1) %.3f'%st[n][0],'depth 10^%.1f'%float(st[n][1].log10()),file=f)
    for e in visits:
        x0,x1=v.centre(cyc[e],Dc('1e-2')) ; o=v.visit(e,rows,cyc,ms,x0,x1,Dc('1e-2'),P); g=o.pop('Gc')
        print('epoch',e,o,'G max %.4f'%max(a for a,b in g),'max |G-G_*| %.1e'%max(abs(a-b) for a,b in g),file=f,flush=True)
