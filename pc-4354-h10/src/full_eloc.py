# Full local energies in double precision with the independent evaluator ref_amp.py. All amplitudes are stored.
# usage: full_eloc.py PASSFILE NETWORK OUT NPROC   chains: the 3 largest |e| of the pass and 9 at equal steps
import sys,os,numpy as np,multiprocessing as mp
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import ref_amp as R
D={};e={}
for l in open(sys.argv[1]):
    t=l.split()
    if t[0]=='C':D[int(t[1])]=np.array([int(c,16)>>s&1 for c in t[2] for s in(3,2,1,0)],int).reshape(2,256)
    elif t[0]=='X':e[int(t[1])]=float(t[3])
A=R.load(sys.argv[2]);ids=sorted(e);big=sorted(ids,key=lambda c:-abs(e[c]))[:3];sel=big+[c for c in ids[70::140] if c not in big][:9]
def hops(x):
    o=[(0,-1,-1)]
    for sp in(0,1):
        for i in range(256):
            if x[sp,i]:
                a,b=divmod(i,16)
                for j in(((a+1)%16)*16+b,((a-1)%16)*16+b,a*16+(b+1)%16,a*16+(b-1)%16):
                    if not x[sp,j]:o.append((sp,i,j))
    return o
def one(t):
    c,(sp,i,j)=t;y=D[c].copy()
    if i>=0:y[sp,i]=0;y[sp,j]=1
    s,l=R.amp(A,y.reshape(2,16,16));return '%d %d %d %d %d %.9f\n'%(c,sp,i,j,s,l)
J=[(c,h) for c in sel for h in hops(D[c])];print(len(sel),'chains',len(J),'amplitudes',flush=True)
with mp.Pool(int(sys.argv[4])) as p:r=p.map(one,J,chunksize=2)
open(sys.argv[3],'w').write('# chain spin from to sign log|psi| (double precision, from = -1 is the configuration itself)\n'+''.join(r));print('END',flush=True)
