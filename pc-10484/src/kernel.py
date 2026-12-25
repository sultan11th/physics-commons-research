# real span of the phase-fixed maximisers of psi versus the tangent space of the local unitary orbit
import numpy as np, sys
def T_(d):
    I=np.eye(d); return np.einsum('ac,bd->abcd',I,I)-np.einsum('ad,bc->abcd',I,I)
def qr(rng,m,n):
    q,_=np.linalg.qr(rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))); return q
rng=np.random.default_rng(1)
for d in map(int,sys.argv[1:] or ['3']):
    T=T_(d).astype(complex); T/=np.linalg.norm(T); R=[]
    for _ in range(3*2*d**4):
        P=qr(rng,d,2); U=qr(rng,2,2); Q=P.conj()@U
        v=np.einsum('a,b,c,d->abcd',P[:,0],P[:,1],Q[:,0],Q[:,1])
        o=np.vdot(v,T); v=v*(o/abs(o)); R.append(np.r_[v.real.ravel(),v.imag.ravel()])
    s=np.linalg.svd(np.array(R),compute_uv=0); r=int((s>1e-8*s[0]).sum())
    G=[1j*T]
    for k in range(4):
        for i in range(d):
            for j in range(d):
                for z in (1,1j):
                    H=np.zeros((d,d),complex); H[i,j]+=z; H[j,i]+=np.conj(z)
                    G.append(1j*np.moveaxis(np.tensordot(H,T,axes=(1,k)),0,k))
    G=np.array([np.r_[g.real.ravel(),g.imag.ravel()] for g in G]); t=np.linalg.matrix_rank(G,tol=1e-9)
    print('d',d,'real dim',2*d**4,'span of maximisers',r,'kernel',2*d**4-r,'orbit tangent dim',t,'gap',s[r-1]/s[0],s[r:r+1],'tangent orth',abs(np.array(R)@G.T).max(),flush=True)
