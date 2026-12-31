import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[2])); mode=sys.argv[1]
if mode=='phi3':
    w1=w2=w3=0; n=0; sk=0
    for t in range(70):
        lam=10**rng.uniform(-1,2,3); r=rng.uniform(-2,4,3); J=rng.uniform(0,1.5,3)*(rng.random(3)<.8); f=rng.uniform(0,1,3)*(rng.random(3)<.8); f[rng.integers(3)]=1
        res=[]
        for m,sc in ((81,1.),(97,1.12)):
            ax=[]
            for i in range(3):
                re=r[i]-3; B=np.sqrt(max(-12*re/lam[i],0))+(24*36/lam[i])**.25
                ax.append(np.linspace(-B*sc,B*sc,m))
            x,y,z=np.meshgrid(*ax,indexing='ij'); P=[x,y,z]
            E=sum(-lam[i]*P[i]**4/24-r[i]*P[i]**2/2 for i in range(3))+J[0]*x*y+J[1]*y*z+J[2]*x*z
            p=np.exp(E-E.max()); p/=p.sum(); Y=sum(f[i]*P[i] for i in range(3)); ex=lambda g:(p*g).sum()
            y2=ex(Y**2); u=3*y2**2-ex(Y**4)
            s=0
            for i in range(3):
                h=ex(P[i]*Y); D=(ex(P[i]**2*Y**2)-ex(P[i]**2)*y2)/2
                if h>1e-9: s+=lam[i]*D**3/h**2
            # deletion of site 0, with source on 1,2
            E0=E-J[0]*x*y-J[2]*x*z; q=np.exp(E0-E0.max()); q/=q.sum(); W=f[1]*y+f[2]*z
            d=ex(W*W)-(q*W*W).sum(); b=ex(W*x)**2/ex(x*x)
            # GKS/two pairings and Lebowitz on (0,1,2,2)
            res.append((s/u,d/b if b>1e-8 else 0, d))
        a,b=res
        if abs(a[0]-b[0])>1e-5: sk+=1; continue
        n+=1; w1=max(w1,b[0]); w2=max(w2,b[1]); w3=min(w3,b[2])
    print('phi3 cases',n,'skipped',sk,'max ratio Thm2',w1,'max ratio Lemma3.1',w2,'min diff',w3)
else:
    N=16; S=(((np.arange(65536)[:,None]>>np.arange(N))&1)*2-1).astype(float); w=0; wf=0
    for t in range(12):
        ed=[]
        for i in range(4):
            for j in range(4): ed+= [(4*i+j,4*i+(j+1)%4),(4*i+j,4*((i+1)%4)+j)]
        K=rng.uniform(0,.9,len(ed))*(rng.random(len(ed))<.85) if t%3 else np.full(len(ed),rng.uniform(.1,.6))
        en=sum(k*S[:,a]*S[:,b] for k,(a,b) in zip(K,ed)); f=rng.uniform(0,1,N)*(rng.random(N)<.5) if t%2 else np.ones(N)
        Y=S@f; p=np.exp(en-en.max()); p/=p.sum(); y2=p@Y**2; J=(3*y2**2-p@Y**4)/2
        h=S.T@(p*Y); s=f*h
        for k,(a,b) in zip(K,ed):
            c=k*(p@(S[:,a]*S[:,b]*Y**2)-p@(S[:,a]*S[:,b])*y2)/2; s[a]+=c; s[b]+=c
        ok=h>1e-9; w=max(w,(s[ok]**3/h[ok]**2).sum()/J)
        M=S.sum(1)
        for hh in (.02,.2,1):
            l=en+hh*M; p=np.exp(l-l.max()); p/=p.sum(); m=p@M; v=p@(M-m)**2; k3=p@(M-m)**3; mt=p@(en*M)-(p@en)*m
            wf=max(wf,2*(hh*v+mt)**3/(-m*m*k3))
    print('ising 4x4 max ratio Thm1',w,'field form',wf)
