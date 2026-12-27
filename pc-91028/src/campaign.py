"""Random root counts in the right half disk. usage: campaign.py SRC_DIR SEED N"""
import sys, numpy as np
sys.path.insert(0,sys.argv[1])
from lab import count
rng=np.random.default_rng(int(sys.argv[2])); tau=1.0384; bad=0; done=0; mx=0
kj=np.pi*(np.arange(1,400)-.5)
for i in range(int(sys.argv[3])):
    eps=np.exp(rng.uniform(np.log(.025),np.log(.15))); lam=np.exp(rng.uniform(np.log(.34),np.log(10)))
    if lam*eps**3>=eps/2: continue
    s=eps*rng.uniform(.5,1)
    if rng.uniform()<.6:   # aim the centre at the first tip node of a mode, half of these with the narrowest patch
        c=kj[(tau/kj>eps/2)&(tau/kj<eps)]
        if len(c):
            k=c[0] if rng.uniform()<.5 else rng.choice(c)
            s=tau/k*(1+rng.uniform(-1,1)*1.5/k**2)
            if rng.uniform()<.5: lam=rng.uniform(.34,.4)
    if not eps/2<=s<=eps: continue
    gam=10**rng.uniform(-3,12); chi=1. if rng.uniform()<.6 else rng.uniform(0,1)
    J=int(np.ceil(1.7/eps))+4
    try: n,R=count(chi,s,lam*eps**3,gam,J)
    except RuntimeError as e: print('FINE',lam,eps,s,gam,chi,flush=True); bad+=1; continue
    done+=1; mx=max(mx,abs(n-round(n)))
    if round(n)!=0: bad+=1; print('ROOT',n,lam,eps,s,gam,chi,J,flush=True)
print('SUMMARY seed',sys.argv[2],'counts',done,'nonzero_or_failed',bad,'max_nonint %.1e'%mx)
