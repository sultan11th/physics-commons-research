import sys; sys.path.insert(0,sys.argv[1])
import allsdp2
from allsdp2 import *
def lb(S):
    try:
        v,z,X,gap,it=ipm2([A0[i] for i in S],[A[i] for i in S],B@c,mu=1e-1,end=1e-8); return v+c@y0-gap
    except Exception as e: return 0
if __name__=='__main__':
    t0=time.time(); S=[i for i in range(len(bl)) if bl[i][0][0]<=20]; print(lb(S))
    with Pool(12) as pool:
        while time.time()-t0<80:
            r=pool.map(lb,[[s for s in S if s!=i] for i in S],chunksize=1); ok=[(bl[i][1].shape[1]**2*(bl[i][0][0]+2),x,i) for i,x in zip(S,r) if x>.25143622]
            if not ok: break
            i=max(ok)[2]; S.remove(i); print('drop',bl[i][0],[x for a,x,j in ok if j==i][0],flush=True)
    print([(bl[i][0],bl[i][1].shape[1]) for i in S],lb(S)); pickle.dump(S,open(sys.argv[1]+'/allS.pkl','wb'))
