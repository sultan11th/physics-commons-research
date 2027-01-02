# Simulation of the decoder of Lemma 7 of proof.md for an explicit random S (illustration, not part of the proof).
# usage: decoder.py k Q |S| T pop iters seed alpha
import sys, numpy as np
k,Q,n,T,pop,iters,seed=map(int,sys.argv[1:8]); al=float(sys.argv[8]); rng=np.random.default_rng(seed)
j0=int(np.ceil(0.05*Q+0.5)); sel=rng.choice(np.arange(j0,(Q-1)//2+1),n//2,replace=False)
S=np.sort(np.concatenate([sel,Q-sel]))
g=np.zeros(pop); ok=np.ones(pop,bool)
def cen(x): return (x+Q/2)%Q-Q/2
for it in range(iters):
    ng=np.zeros(pop); nk=np.zeros(pop,bool); wrong=0
    for v in range(pop):
        N=rng.poisson(2*al); ch=[i for i in rng.integers(0,pop,N) if ok[i]]
        if len(ch)<k: continue
        ch=ch[:k]; s=S[rng.integers(len(S),size=k)]+rng.random(k)-.5
        c=s+g[ch]
        y0=np.sort((c[0]-S)%Q); cand=y0
        rows=[(y,) for y in y0]
        for i in range(1,k):
            yi=np.sort((c[i]-S)%Q); ye=np.concatenate([yi-Q,yi,yi+Q]); out=[]
            for tup in rows:
                a=np.searchsorted(ye,tup[0]-T); b=np.searchsorted(ye,tup[0]+T,'right')
                for z in ye[a:b]:
                    if all(abs(cen(z-t))<=T for t in tup): out.append(tup+(z,))
            rows=out
            if not rows: break
        if len(rows)==1:
            t=rows[0]; ng[v]=cen(t[0]+np.mean([cen(z-t[0]) for z in t])); nk[v]=True
    g,ok=ng,nk
    if it%5==4 or it==iters-1:
        q=ok.mean(); near=(np.abs(g[ok])<=T).mean() if ok.any() else 0
        v=(g[ok][np.abs(g[ok])<=T]**2).mean() if ok.any() else 0
        print(f"k={k} Q={Q} |S|={len(S)} alpha={al} it={it+1} q={q:.3f} right={near:.4f} var={v:.3f}",flush=True)
