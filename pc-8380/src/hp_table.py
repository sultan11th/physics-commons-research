"""Best approximate table found by Gauss-Newton with 60 digit residuals and a double precision pseudo-inverse. Evidence only.
usage: python3 -I hp_table.py OUT_DIR n eps J weight rcond steps outfile [processes]   (modes n(2j+1), j < J)"""
import sys, json, numpy as np
sys.path.insert(0,sys.argv[1]); import verify as V
from decimal import Decimal as D
from multiprocessing import Pool
n=int(sys.argv[2]); eps=D(sys.argv[3]); J=int(sys.argv[4]); wt=float(sys.argv[5]); rc=float(sys.argv[6]); steps=int(sys.argv[7])
modes=[n*(2*j+1) for j in range(J)]; a={0:D(1),n:eps}
if n==5: a[15]=-5*eps**3
per=2*V.PI/(3*n); M=int(1.35*J*n*2/(3*n))+3                     # Lambda even with period 2pi/(3n): points on half a period
th=[per*(2*i+1)/(4*M) for i in range(M)]
free=np.array(modes[1:],float); W=np.exp(-wt*free)
def spread(T,pts):
    v=[x[1] for x in POOL.map(job,[(T.a,t) for t in pts],1)]; return max(v)-min(v)
def job(z):
    a,t=z; T=V.Table(a); return V.crit(T,t),V.Lambda(T,t)
POOL=Pool(int(sys.argv[9]) if len(sys.argv)>9 else 1)
rng=np.random.default_rng(1); off=[per*D(str(round(x,6))) for x in rng.random(7)]
for s in range(steps+1):
    T=V.Table(a); L=[]; A=np.zeros((M,len(free)))
    for i,(f,l) in enumerate(POOL.map(job,[(a,t) for t in th],1)):
        L.append(l)
        for k in range(3): A[i]+=2*np.sin(float(f[k+1]-f[k])/2)*np.cos(free*float((f[k]+f[k+1])/2))
    mean=sum(L)/M; res=[x-mean for x in L]; sc=max(map(abs,res))
    print("step",s,"grid %.2e off-grid %.2e"%(sc,spread(T,off)),flush=True)
    if s==steps: break
    A-=A.mean(0); b=np.array([float(-x/sc) for x in res]); y=np.linalg.pinv(A*W,rcond=rc)@b
    for k,v in zip(modes[1:],W*y): a[k]=a.get(k,D(0))+D(repr(float(v)))*sc
json.dump({"n":n,"eps":str(eps),"note":"h(q) = sum a_k cos(kq). Approximate table found by a search, evidence only","a":{str(k):str(+v.quantize(D(10)**-45)) for k,v in sorted(a.items())}},open(sys.argv[8],"w"),indent=0)
print("last",[(k,"%.1e"%a[k]) for k in modes[::6]])
