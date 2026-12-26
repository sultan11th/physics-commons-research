# usage: python3 gen_lower.py BLOCK M0 LO HI K OUTDIR   (blocks used: C 0.0705 1 2 450, B 0.07006 2 3 450, A 0.0698 3 4 450)
import sys,json,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sdp import run
import numpy as np
from bound import *
from fractions import Fraction as Fr
SC=10**8; sig={'1':'1.3767','2':'2.2638','3':'2.2769','4':'2.7441'}
i,M0,lo,hi,K2=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],int(sys.argv[5])
R=run(float(M0),60,180,40,.1); al1=round(float(R['alpha'])/pi*SC); p=np.round(R['p']*2*pi*SC)
x=np.linspace(0,pi/2,20001); mn=polyks(p/SC,x).min(); p[0]+=np.ceil((1e-6-mn)*SC)
al=al1/SC*pi; pk=p/SC/2/pi; out=dict(alpha=al1,p=[int(v) for v in p],ends=[])
for e in (lo,hi):
    s=2*pi*float(sig[e]); a,F=qp(al,pk,s,K2); a=np.round(a*SC)/SC; v,m0=bound(al,pk,s,a,L=20000)
    out['ends'].append(dict(sigma=sig[e],m0=round(m0*SC),a=[int(round(t*SC)) for t in a]))
    print(i,M0,"M=%.6f bound %.8f"%(1/s,v),"m0",m0,"pmin",mn,flush=True)
json.dump(out,open(os.path.join(sys.argv[6],f"low_{i}.json"),"w"))
