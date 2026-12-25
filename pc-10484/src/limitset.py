import numpy as np, sys
t=float(sys.argv[1]); d=3; rng=np.random.default_rng(3); R=[]; gap=[]
def rv(v): return np.r_[v.real.ravel(),v.imag.ravel()]
I=np.eye(d); X=np.einsum('ac,bd->abcd',I,I); Y=np.einsum('ad,bc->abcd',I,I)
T=np.exp(1j*t)*X-np.exp(-1j*t)*Y
for _ in range(1200):
    q,_=np.linalg.qr(rng.normal(size=(d,2))+1j*rng.normal(size=(d,2)))
    ph=np.exp(2j*np.pi*rng.random()); a=q[:,0]; b=np.tan(t)*ph*a+np.sqrt(1-np.tan(t)**2)*q[:,1]
    W=np.exp(1j*t)*np.outer(a,b)-np.exp(-1j*t)*np.outer(b,a)      # sum a_a b_b T_abcd = W_cd
    u,s,vh=np.linalg.svd(W); c=u[:,0].conj(); e=vh[0].conj()
    v=np.einsum('a,b,c,d->abcd',a,b,c,e).conj()                 # <v,T> = s[0] > 0
    o=np.vdot(v,T); assert abs(o-1/np.cos(t))<1e-9; gap.append(s[0]-s[1]); R.append(rv(v))
s=np.linalg.svd(np.array(R),compute_uv=0)
print('t',t,'sv gap',min(gap),max(gap)); print('sv/s0 idx 128..140',np.array2string(s[126:140]/s[0],precision=3)); print('ranks',[(e,int((s>e*s[0]).sum())) for e in (1e-2,1e-3,1e-5,1e-8,1e-11)])
