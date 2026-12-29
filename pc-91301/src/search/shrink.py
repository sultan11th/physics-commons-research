import sys; sys.path.insert(0,sys.argv[1])
import warnings; warnings.filterwarnings('ignore')
from dual2 import *
def f(S):
    try: r=center(S)
    except Exception as e: return None
    return None if r is None else (r[0],r[2],min(e[0] for _,e in r[1]))
def run(seed):
    R=np.random.default_rng(seed); S=[i for i,b in enumerate(bl) if b[0][0]<=(12 if seed%2 else 20) and V[i].shape[1]]
    ch=True
    while ch:
        ch=False
        o=sorted(S,key=lambda i:-V[i].shape[1]*(1+.8*R.random())) if seed%4<2 else list(R.permutation(S))
        for i in o:
            T=[s for s in S if s!=i]; r=f(T)
            if r and r[0]<-1e-7: S=T; ch=True
    return sum(V[i].shape[1]*(V[i].shape[1]+1)//2 for i in S),[(bl[i][0],len(bl[i][1]),V[i].shape[1]) for i in S],f(S),[int(i) for i in S]
if __name__=='__main__':
    t0=time.time()
    with Pool(12) as pool:
        out=[]
        for r in pool.imap_unordered(run,range(24)): out.append(r)
    out.sort(key=lambda r:r[0]); print(time.time()-t0)
    for r in out[:6]: print(r[:3])
    pickle.dump(out,open(sys.argv[1]+'/shrink.pkl','wb'))
