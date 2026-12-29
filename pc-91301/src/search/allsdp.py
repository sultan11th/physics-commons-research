import sys; sys.path.insert(0,sys.argv[1])
import warnings; warnings.filterwarnings('ignore')
import pickle,numpy as np,time
from ipm import *
from multiprocessing import Pool
from quot import B22,QO
from star import tv,star
from math import comb
D=pickle.load(open(sys.argv[1]+'/all0.pkl','rb')); co=D['co']; bl=[]; q=5
for k,L in B22.items():
    m=len(L); C=np.zeros((88,m,m))
    for i in range(m):
        for j in range(i,m): C[:,i,j]=C[:,j,i]=[float(x) for x in co[q]]; q+=1
    bl.append((k,C))
def vals(f):
    g=star(f,np.conj); N=tv(f,g,9)[0]; out=[N**4]+[(-1)**L*tv(tv(f,g,9-L),tv(f,g,9-L),2*L)[0]*N*N for L in (1,2,3)]+[None]
    qf={a:tv(f,f,a) for a in QO}; qg={a:tv(g,g,a) for a in QO}
    for (J,s),L in B22.items():
        H=[]
        for a,b in L:
            r=(QO[a]+QO[b]-J)//2; x=tv(qf[a],qg[b],r); y=tv(qf[b],qg[a],r); sg=(-1)**r*(1 if s=='S' else -1); H.append([u+v*sg for u,v in zip(x,y)])
        out+=[(1 if s=='S' else -1)*tv(H[i],H[j],J)[0] for i in range(len(H)) for j in range(i,len(H))]
    o=[out[c] for c in D['pv']]; return (np.array(o)/o[0]).real
w=np.sqrt([comb(9,k) for k in range(10)])
def hv(s):
    r=np.random.default_rng(s); p=r.normal(size=10)+1j*r.normal(size=10); return vals(list(p/w))
c=np.zeros(88); c[:4]=[.25,.9,1.5,1.]
if __name__=='__main__':
    t0=time.time()
    with Pool(12) as pool: Y=np.array(pool.map(hv,range(240)))
    y0=Y.mean(0); sc=abs(Y).mean(0); Cs=[C*sc[:,None,None] for _,C in bl]; Cs,dg=scale(y0/sc,Cs); print('mineig',min(np.linalg.eigvalsh(np.tensordot(y0/sc,C,1))[0] for C in Cs),time.time()-t0)
    pickle.dump((y0,sc),open(sys.argv[1]+'/ally0.pkl','wb'))
    def val(S):
        try:
            v,y,X=ipm(y0/sc,[Cs[i] for i in S],np.eye(88)[0],c*sc,mu=1e-2,end=1e-8); return v
        except Exception as e: return repr(e)[:50]
    n=len(Cs); fam=[[i for i in range(n) if bl[i][0][0]<=J] for J in range(8,37,2)]+[[i for i in range(n) if bl[i][0][1]==s] for s in 'SD']
    print('target .2514362831740707')
    with Pool(12) as pool:
        for S,v in zip(fam,pool.map(val,fam,chunksize=1)): print(bl[S[-1]][0],len(S),v)
    print(time.time()-t0)
