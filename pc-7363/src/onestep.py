# One vertex step with calibrated synthetic child posteriors (uniform on a random list of L cells containing the truth, or on a block of L cells).
# Compares A' with sum_i min(b,(A_i-1+b)_+), b=log(Q/|S|)/log Q. Illustration of Lemmas 3 and 8. usage: onestep.py Q seed
import sys, numpy as np
Q=int(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2])); r=3; P=Q*r; lQ=np.log(Q)
n=int(Q**(2/3)/2); j0=int(np.ceil(.05*Q+.5)); sel=rng.choice(np.arange(j0,(Q-1)//2+1),n//2,replace=False); S=np.concatenate([sel,-sel])
offs=(S[:,None]*r+np.arange(-1,2)[None,:]).ravel(); f=np.zeros(P); f[offs%P]=1; f*=P/f.sum(); F=np.fft.rfft(f).real/P; b=np.log(Q/len(S))/lQ
def child(d,block):
    L=max(1,int(round(Q**d))); m=np.zeros(Q)
    if block: m[(np.arange(L)-rng.integers(L))%Q]=1
    else: m[rng.choice(Q,L,replace=False)]=1; z=rng.choice(np.flatnonzero(m)); m=np.roll(m,-z)
    return np.repeat(np.roll(m,0),r)/(r*L), L
for ds in ([0],[0,0],[0,0,0],[.1,.1],[.1,.1,.1],[.2,.2,.1],[.3,0,0],[.5,0,0],[.7,0,0],[.7,.7,.7,0],[.9]*6):
    for block in (0,1):
        out=[]; pred=sum(min(b,max(0,1-np.log(max(1,round(Q**d)))/lQ-1+b)) for d in ds)
        for t in range(12):
            p=np.ones(P)
            for d in ds:
                m,L=child(d,block); m=np.roll(m,-1)
                u=np.fft.irfft(np.fft.rfft(m)*F,n=P)*P; u[u<1e-9]=0; p=p*np.roll(u,offs[rng.integers(len(offs))]); p/=p.max()
            p/=p.sum(); out.append(np.log(Q*(p[0]+p[1]+p[-1]))/lQ)
        print(f"Q={Q} b={b:.3f} D={ds} {'block' if block else 'list '} bound={min(1,pred):.3f} A'={np.mean(out):.3f} max={max(out):.3f}")
