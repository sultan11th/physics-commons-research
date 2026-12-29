"""numerical tests of Lemma 2.1 and Lemma 5.1"""
import numpy as np, itertools, math
rng=np.random.default_rng(11)
# --- Lemma 2.1: random hyperedge F, random even supermodular M
def l21(n,trials):
    w1=-9; w2=9
    S=np.array(list(itertools.product((-1,1),repeat=n)))
    for _ in range(trials):
        # M even supermodular: sum over random pair ferro + log of even mixture marginals: logcosh of nonneg combos + -logsum? use log(Z(s)Z(-s)) of a random ferro with fields b(1+s)
        m=rng.integers(1,4); A=rng.exponential(1,(m,n)); M=np.log(np.cosh(S@A.T)).sum(1)*rng.uniform(0,2)
        k=n; V=np.array(list(itertools.product((-1,1),repeat=k))); J=np.triu(rng.exponential(.5,(k,k)),1); b=rng.uniform(0,1.5,n)
        base=np.einsum('ij,jk,ik->i',V,J,V)+V@rng.uniform(0,1,k)
        lz=np.log(np.exp(base[None]+((1+S)*b)@V.T).sum(1)); M+=lz+lz[::-1]
        g=[(a,c) for a in (-1,1) for c in (-1,1)]
        F={x:np.zeros(len(S)) for x in g}
        for _ in range(rng.integers(2,9)):
            q=rng.choice(n+2,rng.integers(2,min(n+2,5)+1),replace=False); c=rng.exponential(1)
            for x in g:
                T=np.c_[S,np.full(len(S),x[0]),np.full(len(S),x[1])][:,q]; F[x]+=c*(T==T[:,:1]).all(1)
        R=lambda U:(np.exp(F[-1,1]+U).sum()/np.exp(F[1,1]+U).sum())
        w1=max(w1,R(M)/R(0*M));
        mean=lambda U:(S*np.exp(F[1,1]+U)[:,None]).sum(0)/np.exp(F[1,1]+U).sum()
        w2=min(w2,(mean(M)-mean(0*M)).min())
    return w1,w2
print('Lemma 2.1 max ratio (<=1), min mean difference (>=0):',l21(4,1500),l21(5,500))
# --- Lemma 5.1: strip with weak collar, step along the width
def strip(a,b,Jc,K,w):
    """columns 1..a (transfer along y from -b..b), J=Jc on bonds within w of the sides, K inside; ring minus for y<0"""
    N=1<<a; s=np.arange(N); sp=[1.0-2*((s>>i)&1) for i in range(a)]
    jh=[Jc if (i<w or i>=a-w) else K for i in range(a+1)]   # horizontal bond between i-1,i
    jv=[Jc if (i<w or i>=a-w) else K for i in range(a)]
    intra=sum(jh[i]*sp[i-1]*sp[i] for i in range(1,a)); side=jh[0]*sp[0]+jh[a]*sp[a-1]
    def Z(neg):
        lg=0; v=np.exp((-1 if neg else 1)*sum(jv[i]*sp[i] for i in range(a)))
        for y in range(-b,b+1):
            v=v*np.exp(intra+(side if (y>=0 or not neg) else -side)); m=v.max(); v/=m; lg+=math.log(m)
            if y<b:
                for i in range(a):
                    v=v.reshape(-1,2,1<<i); p,q=math.exp(jv[i]),math.exp(-jv[i]); v=np.stack([p*v[:,0]+q*v[:,1],q*v[:,0]+p*v[:,1]],1)
                v=v.ravel()
        return lg+math.log((v*np.exp(sum(jv[i]*sp[i] for i in range(a)))).sum())
    return -(Z(True)-Z(False))
for Jc,K,w in ((.2,.5,1),(.44,.5,2),(.1,.6,2)):
    t=2*K+math.log(math.tanh(K)); v=[strip(a,60,Jc,K,w) for a in range(5,14)]
    print('strip collar',Jc,'inner',K,'width',w,'tau',round(t,4),'increments of -log R:',[round(y-x,4) for x,y in zip(v,v[1:])])
