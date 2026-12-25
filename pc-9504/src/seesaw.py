"""Heuristic (not a certificate): local maxima of sum_i <v_i|P_{V_{g_i}}|v_i> over orthonormal bases and labels.
usage: seesaw.py d eps starts seed"""
import sys, numpy as np
def seedG(d, eps):
    j=np.arange(d); w=np.exp(2j*np.pi/d); z=0 if d==5 else np.exp(1j*np.pi/4)/2
    u=4*w**j+w**(2*j)+z*w**(3*j)
    n=1/np.sqrt(1+eps**2*abs(u)**2)
    return np.stack([n*(1+eps*u),n*w**j*(1-eps*u)],1)/np.sqrt(2)
def projs(G):
    d=G.shape[0]; Q,_=np.linalg.qr(G); w=np.exp(2j*np.pi/d); out=[]
    for a in range(d):
        for b in range(d):
            out.append(np.roll((w**(b*np.arange(d)))[:,None]*Q,a,axis=0))
    return np.array(out)               # d^2 x d x 2
def run(B,d,rng,start=None,it=3000):
    M=start if start is not None else np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    old=-1
    for k in range(it):
        c=np.einsum('gjr,ji->gri',B.conj(),M); val=(abs(c)**2).sum(1)
        lab=val.argmax(0); v=val.max(0).sum()
        T=np.stack([B[lab[i]]@c[lab[i],:,i] for i in range(d)],1)
        U,s,Vh=np.linalg.svd(T); M=U@Vh
        if v-old<1e-13: break
        old=v
    return v,lab,M
if __name__=="__main__":
    d=int(sys.argv[1]); eps=float(sys.argv[2]); n=int(sys.argv[3]); rng=np.random.default_rng(int(sys.argv[4]))
    G=seedG(d,eps); S=sum(np.outer(w:=np.exp(2j*np.pi*b*np.arange(d)/d)[:],1) *0 for b in range(d))
    B=projs(G); w=np.exp(2j*np.pi/d); F=np.eye(d,dtype=complex); F=np.array([[w**(j*k) for k in range(d)] for j in range(d)])/np.sqrt(d)
    best=-1
    for s in range(n):
        st=None
        if s%2: # start near a coordinate-type configuration in the Fourier basis with random pair rotations
            M=F.copy(); k=int(rng.integers(d))
            while k<2*d-1 and rng.random()<.8:
                i=k%d; j=(k+1)%d; q=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
                M[:,[i,j]]=M[:,[i,j]]@q; k+=2
            st=np.linalg.qr(M+eps*(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/np.sqrt(d))[0]
        v,l,M=run(B,d,rng,st)
        if v>best: best=v; bl=[divmod(int(x),d) for x in l]
    print(f"d={d} eps={eps} starts={n} best={best:.9f} deficit={d-best:.3e} deficit/eps^2={(d-best)/eps**2:.4f} labels={bl}",flush=True)
