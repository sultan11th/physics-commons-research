# exact Z2 test of the replica lemma: layer of 3 faces in a row (10 links), random potentials on blocks, free boundary
import numpy as np, itertools
rng=np.random.default_rng(3)
# links: bottom b0..2 =0,1,2 ; top 3,4,5 ; vertical 6..9
face=[(k,3+k,6+k,7+k) for k in range(3)]
V={0:(0,1),1:(1,2),2:(2,3),3:(4,5),4:(5,6),5:(6,7),6:(0,4),7:(1,5),8:(2,6),9:(3,7)}
n=10; X=1-2*((np.arange(2**n)[:,None]>>np.arange(n))&1)
fv=[np.prod(X[:,f],axis=1) for f in face]
def vs(L): return set(v for l in L for v in V[l])
worst=0; maxzero=0
for trial in range(40):
    J=rng.normal(size=3)*2
    w=np.exp(sum(J[i]*fv[i] for i in range(3)))
    sup=[face[0],face[2],face[1]] if trial%2 else [face[0],face[2],tuple(set(face[1])|set(face[0]))]
    phis=[]
    for L in sup:
        idx=sum(((X[:,l]<0).astype(int)<<k) for k,l in enumerate(L)); phis.append(rng.normal(size=2**len(L))[idx]*.7)
    dens=w*np.exp(sum(phis)); dens/=dens.sum()
    F,G=fv[0],fv[2]; cov=(dens*F*G).sum()-(dens*F).sum()*(dens*G).sum()
    W2=np.outer(dens,dens); Y=np.subtract.outer(F,F)*np.subtract.outer(G,G)
    pm=[1-np.exp(-(np.add.outer(p,p)-2*p.min())) for p in phis]
    P=0
    for R in itertools.product((0,1),repeat=3):
        pr=W2.copy()
        for a in range(3): pr*= pm[a] if R[a] else 1-pm[a]
        mem=[vs(face[0]),vs(face[2])]+[vs(sup[a]) for a in range(3) if R[a]]
        reach={0}
        for _ in range(5): reach|={j for j in range(len(mem)) if any(mem[i]&mem[j] for i in reach)}
        if 1 in reach: P+=pr.sum()
        else: maxzero=max(maxzero,abs((pr*Y).sum())/pr.sum())
    worst=max(worst,abs(cov)/(2*P))
print('max |E[Y|R]| on disconnected',maxzero,' max |Cov|/(2P)',worst)
