"""exact quotient space: canonical reduced monomials, relations, check dims"""
import sys;sys.path.insert(0,sys.argv[1]);from graph import *
MD=3
def contr1(key,y):
    I,O=legs(key,y);return rebuild(key,y,[(I[0],O[0])],None)
@functools.lru_cache(None)
def red(key,lo):
    """normal form modulo H: sites y>=lo with degree one are contracted, factor 1/3 each. returns (power of 3, key)"""
    p=0;ch=True
    while ch:
        ch=False
        for y in range(lo,4):
            if len(legs(key,y)[0])==1: key=contr1(key,y);p+=1;ch=True
    return p,key
def canonred(key,lo):
    p,k=red(key,lo);return p,canon(k,S3 if lo==1 else S4)
def deg(key): return tuple(len(legs(key,y)[0]) for y in range(4))
def allmon(md):
    """all F monomials with degree<=md per site"""
    out=[];pairs=[(i,j) for i in range(4) for j in range(4) if i!=j]
    for a in range(-1,4):
        for b in range(-1,4):
            if (a<0)!=(b<0): continue
            c=[0]*4
            if a>=0: c[a]-=1;c[b]+=1     # edges must supply: in+[a] = out+[b]
            mdx=[2*md-(a==i)-(b==i) for i in range(4)]
            for E in edges(tuple(c),tuple(mdx),99): 
                k=(a,b,E)
                if max(deg(k))<=md: out.append(k)
    return out
def rel(bras,kets,rest):
    """antisymmetriser: nodes -1=open. rest=(a,b,E) with a/b None if open already used"""
    a,b,E=rest;d={}
    for p in itertools.permutations(range(4)):
        T=list(E);A,B=a,b
        for i in range(4):
            u,w=bras[i],kets[p[i]]
            if u==-1 and w==-1: A=B=-1
            elif u==-1: A=w
            elif w==-1: B=u
            elif u!=w: T[4*u+w]+=1
        k=(A,B,tuple(T));d[k]=d.get(k,0)+psgn(p)
    return {k:c for k,c in d.items() if c}
def relations(md):
    N5=[-1,0,1,2,3];out=[]
    for br in itertools.combinations(N5,4):
        for kt in itertools.combinations(N5,4):
            # degrees used: bra at i (out-leg), ket at i (in-leg)
            q=[int(i in br) for i in range(4)];p=[int(i in kt) for i in range(4)]
            As=[None] if -1 in br else [0,1,2,3,-1];Bs=[None] if -1 in kt else [0,1,2,3,-1]
            for a in As:
                for b in Bs:
                    if (a==-1)!=(b==-1) and not (a is None or b is None): continue
                    if a==-1 and b is None or b==-1 and a is None: continue
                    pp=list(p);qq=list(q)
                    if a is not None and a>=0: pp[a]+=1
                    if b is not None and b>=0: qq[b]+=1
                    c=tuple(qq[i]-pp[i] for i in range(4))   # edges need in-out = c
                    mdx=[2*md-pp[i]-qq[i] for i in range(4)]
                    if min(mdx)<0: continue
                    for E in edges(c,tuple(mdx),99): out.append((br,kt,(a,b,E)))
    return out
def rankp(M,p=2147483629):
    """rank of int matrix mod p, returns rank, pivot columns"""
    M=np.array(M,dtype=np.int64)%p;r=0;piv=[]
    for c in range(M.shape[1]):
        nz=np.flatnonzero(M[r:,c])
        if len(nz)==0: continue
        k=r+nz[0]
        if k!=r: M[[r,k]]=M[[k,r]]
        M[r]=M[r]*pow(int(M[r,c]),-1,p)%p
        nz=np.flatnonzero(M[:,c]);nz=nz[nz!=r]
        if len(nz): 
            f=M[nz,c][:,None];R=M[r][None]
            hi=f>>16;lo=f&65535;M[nz]=(M[nz]-((hi*R%p)*65536+lo*R)%p)%p
        piv.append(c);r+=1
        if r==len(M): break
    return r,piv,M[:r]
if __name__=='__main__':
    t=time.time();mons=allmon(MD);print('all monomials',len(mons),'%.1fs'%(time.time()-t))
    rl=relations(MD);print('relations',len(rl),'%.1fs'%(time.time()-t))
    for lo in (1,0):
        cm=sorted({canonred(k,lo)[1] for k in mons});ix={k:i for i,k in enumerate(cm)};print('lo',lo,'canonical reduced monomials',len(cm),'%.1fs'%(time.time()-t),flush=True)
        rows=set()
        for br,kt,re in rl:
            v={}
            ok=True
            for k,c in rel(br,kt,re).items():
                p,q=canonred(k,lo);v[ix[q]]=v.get(ix[q],0)+Fr(c,3**p)
            v={i:c for i,c in v.items() if c}
            if v:
                m=1
                for c in v.values(): m=max(m,c.denominator)
                r=tuple(sorted((i,int(c*m)) for i,c in v.items()));s=1 if r[0][1]>0 else -1;g=0
                for _,c in r: g=math.gcd(g,c)
                rows.add(tuple((i,s*c//g) for i,c in r))
        rows=sorted(rows,key=lambda r:(len(r),r));print('distinct reduced relations',len(rows),'%.1fs'%(time.time()-t),flush=True)
        # incremental rank with random compression in batches
        n=len(cm);p=2147483629;B=np.zeros((0,n),np.int64);r=0
        for s in range(0,len(rows),1500):
            M=np.zeros((min(1500,len(rows)-s),n),np.int64)
            for i,rw in enumerate(rows[s:s+1500]):
                for j,c in rw: M[i,j]=c
            r,piv,B=rankp(np.vstack([B,M]))
        print('rank',r,'quotient dim',n-r,'%.1fs'%(time.time()-t),flush=True)
        pickle.dump(dict(cm=cm,rows=rows,rank=r,piv=piv),open('q%d.pkl'%lo,'wb'))
