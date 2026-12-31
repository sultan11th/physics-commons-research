"""Long run: the same point x0 of S_1 in its two returning epochs 1 and 5. Usage: python3 -I two_visits.py PATH_TO_verify.py OUTPUT 1,5"""
import sys,importlib.util
s=importlib.util.spec_from_file_location('verify',sys.argv[1]); v=importlib.util.module_from_spec(s); s.loader.exec_module(v)
from decimal import Decimal as Dc,getcontext
P=v.exact_part()[3]; L0,PREC,QS=5.0,280,135   # QS above the depth of epoch 5, so that the start error 10^(-2 QS) is below the square of that depth
getcontext().prec=PREC
tr,cyc,ms=v.run(1+Dc(2).sqrt(),(0,1,2),7,L0,PREC,None,QS)
rows,st,cres=v.star_check(tr,cyc,ms); x0,x1=v.centre(cyc[1],Dc('0.05'))
with open(sys.argv[2],'w') as f:
    for n in sorted(st): print('epoch',n,'constant in (3.1)','%.3f'%st[n][0],'depth 10^%.1f'%float(st[n][1].log10()),file=f)
    for e in [int(a) for a in sys.argv[3].split(',')]:
        o=v.visit(e,rows,cyc,ms,x0,x1,Dc('0.05'),P); g=o.pop('Gc')
        print('x0 in epoch',e,o,'G max %.4f'%max(a for a,b in g),'max |G-G_*| %.1e'%max(abs(a-b) for a,b in g),file=f,flush=True)
