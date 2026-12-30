# simulation of the packing lemma: nibble at successive scales
import numpy as np, sys
A=np.array([[1,0],[0,1],[2,1],[-2,1]]); r=len(A)
v=np.array([1.0,0.62]); w=np.abs(A@v); w=w/(2*w.sum()); W=1.0
eps=float(sys.argv[1]); N=int(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3]))
G=1<<24; cnt=np.zeros(G,np.int16); used=0.; k=0
grid=lambda t: (np.floor((t%1)*G).astype(np.int64))%G
while used+eps*(cnt==0).mean()<=1 and k<200:
    U=cnt==0; u=U.mean(); L=eps*u/N; got=[]
    tot=0;acc=0
    while sum(map(len,got))<N:
        th=rng.random((400000,2)); ok=np.ones(len(th),bool)
        for a in A: ok&=U[grid(th@a)]
        got.append(th[ok]); tot+=len(th); acc+=ok.sum()
    th=np.concatenate(got)[:N]; d=np.zeros(G+1,np.int32)
    for i,a in enumerate(A):
        for s in (1,-1):
            c=(s*(th@a))%1; lo=np.round((c-w[i]*L/2)*G).astype(int); hi=np.round((c+w[i]*L/2)*G).astype(int)
            for lo_,hi_ in ((lo,hi),(lo+G,hi+G),(lo-G,hi-G)):
                l=np.clip(lo_,0,G);hh=np.clip(hi_,0,G); np.add.at(d,l,1);np.add.at(d,hh,-1)
    cnt+=np.cumsum(d[:-1]).astype(np.int16); used+=eps*u; k+=1
    if k%5==0: print(k,'u %.4f pred %.4f accept/u^r %.3f'%((cnt==0).mean(),np.exp(-eps*k),acc/tot/u**r),flush=True)
print('used',used,'once',(cnt==1).mean(),'multi',(cnt>1).mean(),'none',(cnt==0).mean(),'lower bound of lemma',used-eps)
