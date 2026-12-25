# largest squared product overlap of e^{it} d_ac d_bd - e^{-it} d_ad d_bc, by alternating maximisation (batched)
import numpy as np, sys
def smax(T,rng,N=4000,it=300):
    n=T.shape; V=[rng.normal(size=(N,m))+1j*rng.normal(size=(N,m)) for m in n]
    V=[v/np.linalg.norm(v,axis=1,keepdims=True) for v in V]
    S=['Nb,Nc,Nd,abcd->Na','Na,Nc,Nd,abcd->Nb','Na,Nb,Nd,abcd->Nc','Na,Nb,Nc,abcd->Nd']
    for _ in range(it):
        for k in range(4):
            o=[V[j] for j in range(4) if j!=k]
            x=np.einsum(S[k],*o,T,optimize=True).conj(); r=np.linalg.norm(x,axis=1); V[k]=x/r[:,None]
    return r.max()**2/np.linalg.norm(T)**2
if __name__=='__main__':
    rng=np.random.default_rng(0)
    for d in map(int,sys.argv[1:] or ['3']):
        I=np.eye(d); X=np.einsum('ac,bd->abcd',I,I); Y=np.einsum('ad,bc->abcd',I,I)
        for deg in (0,5,10,15,20,25,28,30,32,35,45,60,90):
            t=np.radians(deg); T=np.exp(1j*t)*X-np.exp(-1j*t)*Y
            print(d,deg,'norm2',round(np.linalg.norm(T)**2,6),'overlap',smax(T,rng,1000,200),'spec2',smax(T,rng,1000,200)*np.linalg.norm(T)**2,flush=True)
