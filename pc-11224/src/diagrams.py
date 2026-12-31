# all diagrams with projectors at orthogonal momenta (mod a prime) against the closure. usage: diagrams.py 1,2,3 processes
import sys, random
from itertools import product
P=(1<<61)-1
inv=lambda a: pow(a%P,P-2,P)
def trees(L):               # ordered binary trees, leaf=None, node=(advector,carried)
    if L==1: return [None]
    return [(a,b) for i in range(1,L) for a in trees(i) for b in trees(L-i)]
def pairings(l):
    if not l: yield []; return
    a=l[0]
    for i in range(1,len(l)):
        for r in pairings(l[1:i]+l[i+1:]): yield [(a,l[i])]+r
def flat(t):
    nodes=[]                # (left,right), refs: ('n',i) or ('l',i); children before parents
    c=[0]
    def rec(t):
        if t is None: c[0]+=1; return ('l',c[0]-1)
        a=rec(t[0]); b=rec(t[1]); nodes.append((a,b)); return ('n',len(nodes)-1)
    rec(t); return nodes
def timefac(nodes,par,mom,leafpar,pairs,x):
    N=len(nodes); full=(1<<N)-1
    child=[0]*N
    for i in range(N):
        if par[i] is not None: child[par[i]]|=1<<i
    en=[sum(c*c*x[j] for j,c in enumerate(m) if j) for m in mom]
    f={0:1}
    for size in range(N):
        g={}
        for S,val in f.items():
            for v in range(N):
                if S>>v&1 or (child[v]&~S): continue
                T=S|1<<v
                g[T]=(g.get(T,0)+val)%P
        for S in g:
            if S!=full:
                E=sum(en[i] for i in range(N) if S>>i&1 and not S>>par[i]&1)
                for j,(a,b) in enumerate(pairs):
                    if (S>>leafpar[a]&1)!=(S>>leafpar[b]&1): E+=x[j+1]
                g[S]=g[S]*inv(E)%P
        f=g
    return f[full]
# series in theta mod theta^3, p=theta*phat. vector = [coef list for phat,k1..kn,e0], each a triple
def tm(a,b): return (a[0]*b[0]%P,(a[0]*b[1]+a[1]*b[0])%P,(a[0]*b[2]+a[1]*b[1]+a[2]*b[0])%P)
Z=(0,0,0)
def amp(nodes,mom,lm,lv,x,n,proj):
    G=[1]+x[1:]+[1]
    dim=n+2
    def dotK(K,V):          # K integer form, component 0 carries theta
        s0=s1=s2=0
        for j in range(1,n+1):
            if K[j]:
                c=K[j]*x[j]; v=V[j]; s0+=c*v[0]; s1+=c*v[1]; s2+=c*v[2]
        if K[0]:
            v=V[0]; s1+=K[0]*v[0]; s2+=K[0]*v[1]
        return (s0%P,s1%P,s2%P)
    val=[]
    for i,(a,b) in enumerate(nodes):
        ka,va=(mom[a[1]],val[a[1]]) if a[0]=='n' else (lm[a[1]],lv[a[1]])
        kb,vb=(mom[b[1]],val[b[1]]) if b[0]=='n' else (lm[b[1]],lv[b[1]])
        s=dotK(kb,va)
        if s==Z: return Z
        V=[tm(s,c) for c in vb]
        if proj and i<len(nodes)-1:
            K=mom[i]; t=dotK(K,V)
            if t!=Z:
                k2=sum(K[j]*K[j]*x[j] for j in range(1,n+1))%P; iv=inv(k2)
                q=(iv,0,(-K[0]*K[0]*iv*iv)%P) ; t=tm(t,q)
                for j in range(1,n+1):
                    if K[j]: V[j]=tuple((V[j][r]-K[j]*t[r])%P for r in range(3))
                if K[0]: V[0]=(V[0][0],(V[0][1]-K[0]*t[0])%P,(V[0][2]-K[0]*t[1])%P)
        val.append(V)
    return val[-1][n+1]
def closure(n,x,w=None):
    # coefficient of w1..wn in D'(inf)/2, D''=2 tau sum w_j exp(-x_j D). functions: {subset: {(rate,power):coef}}
    full=(1<<n)-1
    D={0:{(0,1):2}}
    def mul(f,g):
        h={}
        for (a,i),c in f.items():
            for (b,j),d in g.items():
                k=((a+b)%P,i+j); h[k]=(h.get(k,0)+c*d)%P
        return h
    def integ(f):           # int_0^tau
        h={}
        def add(k,c): h[k]=(h.get(k,0)+c)%P
        for (a,i),c in f.items():
            if a==0: add((0,i+1),c*inv(i+1))
            else:
                # int t^i e^{-at} = i!/a^{i+1} - e^{-at} sum_k i!/k! t^k / a^{i-k+1}
                fac=1; co=inv(a)
                for k in range(i,-1,-1):
                    add((a,k),-c*co); 
                    if k: co=co*k%P*inv(a)%P
                add((0,0),c*co)
        return h
    out=None
    subs=sorted(range(1,full+1),key=lambda s:bin(s).count('1'))
    for S in subs:
        rhs={}
        for j in range(n):
            if not S>>j&1: continue
            R=S^(1<<j)
            # exp(-x_j sum_{T} D_T) restricted to subset R
            ex={0:{(0,0):1}}
            elems=[i for i in range(n) if R>>i&1]
            def E(R):
                if R in ex: return ex[R]
                low=R&-R; rest=R^low; h={}
                T=rest
                while True:
                    A=T|low
                    for k,c in mul(D[A],E(R^A)).items(): h[k]=(h.get(k,0)-x[j+1]*c)%P
                    if T==0: break
                    T=(T-1)&rest
                ex[R]=h; return h
            for (a,i),c in E(R).items():
                k=((a+2*x[j+1])%P,i+1); rhs[k]=(rhs.get(k,0)+2*c)%P
        D1=integ(rhs); D[S]=integ(D1)
        if S==full:
            assert all(c==0 for (a,i),c in D1.items() if a==0 and i>0)
            out=D1[(0,0)]*inv(2)%P
    return out
def run(n,seed=1,part=0,parts=1):
    rnd=random.Random(seed); x=[0]+[rnd.randrange(1,P) for _ in range(n)]
    tot=sig=0; sumT=sumF=0; bad=0
    from itertools import permutations
    # labelled chords: sum over labellings = symmetrise. evaluate every labelling of the chords
    for it,t in enumerate(trees(2*n+1)):
        if it%parts!=part: continue
        nodes=flat(t); N=2*n
        par=[None]*N; leafpar=[None]*(2*n+1)
        for i,ab in enumerate(nodes):
            for r in ab:
                if r[0]=='n': par[r[1]]=i
                else: leafpar[r[1]]=i
        for ext in range(2*n+1):
            for prs in pairings([l for l in range(2*n+1) if l!=ext]):
                lm=[None]*(2*n+1); lm[ext]=[1]+[0]*n
                for j,(a,b) in enumerate(prs):
                    lm[a]=[0]*(n+1); lm[a][j+1]=1; lm[b]=[0]*(n+1); lm[b][j+1]=-1
                mom=[]; ok=True
                for i,(a,b) in enumerate(nodes):
                    ka=mom[a[1]] if a[0]=='n' else lm[a[1]]; kb=mom[b[1]] if b[0]=='n' else lm[b[1]]
                    K=[u+v for u,v in zip(ka,kb)]
                    if i<N-1 and not any(K[1:]): ok=False; break
                    mom.append(K)
                if not ok: continue
                tot+=1; hit=False
                aT=[]; aF=[]
                perms=list(permutations(range(1,n+1)))
                for pi in perms:
                    xx=[0]+[x[q] for q in pi]; sT=sF=0
                    for am in product(range(n+1),repeat=n):
                        if any(am[j]==j+1 for j in range(n)): continue
                        lv=[None]*(2*n+1); e=[Z]*(n+2); e[n+1]=(1,0,0); lv[ext]=e; w=1
                        for j,(a,b) in enumerate(prs):
                            v=[Z]*(n+2); v[am[j]]=(1,0,0); lv[a]=lv[b]=v
                            if am[j]: w=w*inv(xx[am[j]])%P
                        T=amp(nodes,mom,lm,lv,xx,n,False); 
                        F=amp(nodes,mom,lm,lv,xx,n,True) if (pi==perms[0]) else T
                        if F!=T: bad+=1
                        if T[0] or T[1] or F[0] or F[1]: bad+=1
                        if T[2]: hit=True
                        sT+=w*T[2]; sF+=w*F[2]
                    if sT%P or sF%P:
                        tf=timefac(nodes,par,mom,leafpar,prs,xx)
                        sumT=(sumT+sT*tf)%P; sumF=(sumF+sF*tf)%P
                    elif not hit: break
                sig+=hit
    norm=1
    for j in range(1,n+1): norm=norm*inv(2*x[j])%P
    sg=1 if n%2 else -1
    res=[sg*s*norm%P for s in (sumT,sumF)]
    return tot,sig,bad,res,closure(n,x)
def merged(n,parts=1,pool=None):
    a=[(n,1,q,parts) for q in range(parts)]
    R=pool.starmap(run,a) if pool else [run(*b) for b in a]
    tot,sig,bad=[sum(r[i] for r in R) for i in range(3)]
    return tot,sig,bad,sum(r[3][0] for r in R)%P==R[0][4],sum(r[3][1] for r in R)%P==R[0][4]
if __name__=='__main__':
    from multiprocessing import Pool
    q=int(sys.argv[2]); pool=Pool(q) if q>1 else None
    print('n, diagrams, significant, mismatches, sum without projectors = closure, sum with projectors = closure')
    for n in map(int,sys.argv[1].split(',')): print(n,*merged(n,1 if q==1 else 8*q,pool),flush=True)
