# Population dynamics for the m=1 planted cavity recursion with a sparse cell weight f_S (illustration, not part of the proof).
# usage: popdyn.py k Q coef pop iters seed alpha [r]   |S| ~ coef*Q^(1-1/k), r (odd) grid points per cell
import sys, numpy as np
k=int(sys.argv[1]);Q=int(sys.argv[2]);coef=float(sys.argv[3]);pop=int(sys.argv[4]);iters=int(sys.argv[5])
rng=np.random.default_rng(int(sys.argv[6]));al=float(sys.argv[7]);r=int(sys.argv[8]) if len(sys.argv)>8 else 3
P=Q*r
j0=int(np.ceil(0.05*Q+0.5)); half=np.arange(j0,(Q-1)//2+1)     # Q odd, theta=pi/10
n=int(round(coef*Q**(1-1/k)/2)); sel=rng.choice(half,n,replace=False)
S=np.concatenate([sel,-sel])
offs=(S[:,None]*r+np.arange(-(r//2),r//2+1)[None,:]).ravel()
f=np.zeros(P);f[offs%P]=1.0;f*=P/f.sum();F=np.fft.rfft(f).real/P
lam=np.abs(F[1:]).max()
M=np.zeros((pop,P));M[:,0]=1.0
hist=[]
for it in range(iters):
    U=np.fft.irfft(np.fft.rfft(M,axis=1)*F,n=P,axis=1)*P; U[U<1e-9]=0   # mean-1 edge messages around the child's true value
    lu=[];lm=[];le=[];A=[]
    N=rng.poisson(2*al,pop); new=np.empty_like(M)
    for v in range(pop):
        p=np.ones(P)
        for i in rng.integers(0,pop,N[v]):
            s=offs[rng.integers(len(offs))]; x=np.roll(U[i],s); lu.append(np.log(x[0])); p*=x
            p/=p.max()
        p/=p.sum(); new[v]=p; lm.append(np.log(P*p[0])); h=r//2
        A.append(np.log(Q*(p[:h+1].sum()+(p[-h:].sum() if h else 0)))/np.log(Q))
    for _ in range(4*pop):
        a,b=rng.integers(0,pop,2); s=offs[rng.integers(len(offs))]
        le.append(np.log(np.dot(np.roll(U[a],s),M[b])))
    M=new; A=np.array(A)
    sig=al*np.mean(le)-2*al*np.mean(lu)+np.mean(lm)
    hist.append((sig,np.mean(lm),np.mean(A>1-1/k),np.mean(A)))
h=np.array(hist[iters//2:]); L=np.log(Q); b=np.log(Q/len(S))/L
print(f"k={k} Q={Q} |S|={len(S)} b={b:.3f} lam={lam:.3f} alpha={al} Sigma={h[:,0].mean():.3f}+-{h[:,0].std()/np.sqrt(len(h)):.3f} Sigma/logQ={h[:,0].mean()/L:.4f} info/logQ={h[:,1].mean()/L:.3f} P(A>1-1/k)={h[:,2].mean():.3f} last={hist[-1][2]:.3f}",flush=True)
