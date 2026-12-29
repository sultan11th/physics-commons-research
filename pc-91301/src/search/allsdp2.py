import sys; sys.path.insert(0,sys.argv[1])
from allsdp import *
from ipm2 import ipm2
with Pool(12) as pool: Y=np.array(pool.map(hv,range(400)))
y0=Y.mean(0); U,s,Vt=np.linalg.svd(((Y-y0)/abs(Y).mean(0))[:,1:],full_matrices=False); print('whiten',s[0]/s[-1])
B=np.zeros((87,88)); B[:,1:]=(Vt/s[:,None])*0; B[:,1:]=(s[:,None]*Vt)*abs(Y).mean(0)[1:]/20   # y=y0+z B
A0=[];A=[]
for _,C in bl:
    d=1/np.sqrt(np.tensordot(y0,C,1).diagonal()); A0.append(np.tensordot(y0,C,1)*d[:,None]*d); A.append(np.tensordot(B,C,1)*d[:,None]*d)
def val(S):
    try: v,z,X,gap,it=ipm2([A0[i] for i in S],[A[i] for i in S],B@c,mu=1e-1,end=1e-10); return '%.10f gap %.0e it %d'%(v+c@y0,gap,it)
    except Exception as e: return repr(e)[:60]
if __name__=='__main__':
    t0=time.time(); n=len(bl); fam=[[i for i in range(n) if bl[i][0][0]<=J] for J in range(10,37,2)]+[[i for i in range(n) if bl[i][0][1]==s] for s in 'SD']
    with Pool(12) as pool:
        for S,v in zip(fam,pool.map(val,fam,chunksize=1)): print(bl[S[-1]][0],len(S),v)
    print(time.time()-t0)
