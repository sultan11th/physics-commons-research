import sys,random,time
sys.path.insert(0,'scripts')
from gll import *
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r
def trim(a):
    while a and a[-1]==0:a.pop()
    return a
def ratrec(xs,ys):
    # minimal total degree rational function through points via EEA; returns (n,d) monic d
    M=[1];
    f=[0]
    # Newton interpolation
    c=list(ys);n=len(xs)
    for j in range(1,n):
        for i in range(n-1,j-1,-1): c[i]=(c[i]-c[i-1])*pow(xs[i]-xs[i-j],-1,p)%p
    f=[c[-1]]
    for i in range(n-2,-1,-1):
        f=pmul(f,[-xs[i]%p,1]); f[0]=(f[0]+c[i])%p
    for x in xs: M=pmul(M,[-x%p,1])
    r0,r1=M,trim(f[:]); t0,t1=[],[1]; best=(len(r1)-1,r1,t1) if r1 else (0,[],[1])
    if not r1: return [],[1]
    while r1:
        q=[];a=r0[:];iv=pow(r1[-1],-1,p);q=[0]*(len(a)-len(r1)+1)
        for k in range(len(a)-len(r1),-1,-1):
            f=a[k+len(r1)-1]*iv%p;q[k]=f
            if f:
                for i,y in enumerate(r1): a[k+i]=(a[k+i]-f*y)%p
        a=trim(a[:len(r1)-1])
        qt=pmul(q,t1); m=max(len(qt),len(t0)); t2=trim([((t0[i] if i<len(t0) else 0)-(qt[i] if i<len(qt) else 0))%p for i in range(m)])
        r0,r1,t0,t1=r1,a,t1,t2
        if r1 and len(r1)+len(t1)-2<best[0]: best=(len(r1)+len(t1)-2,r1,t1)
    iv=pow(best[2][-1],-1,p); return [x*iv%p for x in best[1]],[x*iv%p for x in best[2]]
def comps(u,v,z,norm=None):
    su,sv=sq(D(u,z)),sq(D(v,z))
    if su is None or sv is None: return None
    V={}
    for e in (1,-1):
        for f in (1,-1):
            pv,free=solve(u,v,z,e*su,f*sv); assert free==[gi['NPNPN','NPNPN']]
            V[e,f]=[1 if k in free else -pv[k].get(free[0],0)%p for k in range(len(G))]
            if norm: V[e,f]=norm(V[e,f],u,v,z,e*su,f*sv)
    i4=pow(4,-1,p);iu,iv=pow(su,-1,p),pow(sv,-1,p)
    out=[]
    for k in range(len(V[1,1])):
        a,b,c,d=V[1,1][k],V[1,-1][k],V[-1,1][k],V[-1,-1][k]
        out.append(((a+b+c+d)*i4%p,(a+b-c-d)*i4*iu%p,(a-b+c-d)*i4*iv%p,(a-b-c+d)*i4*iu*iv%p))
    return out
def pt(b):
    c=comps(*b); return (b,c)
def rr(a): return ratrec(*a)
if __name__=='__main__':
    from multiprocessing import Pool
    P=Pool(14)
    for var in sys.argv[1]:
        N={'u':40,'v':40,'z':150}[var]; base=[random.randrange(p) for _ in range(3)]; pts=[]
        j={'u':0,'v':1,'z':2}[var]; o=1-j if j<2 else None
        while var!='z' and sq(D(base[o],base[2])) is None: base[o]=random.randrange(p)
        while len(pts)<N*5:
            b=base[:]; b[j]=random.randrange(p); pts.append(b)
        t=time.time(); good=[]
        for b,c in P.imap_unordered(pt,pts,chunksize=2):
            if c: good.append((b[j],c))
            if len(good)>=N: break
        xs=[g[0] for g in good]; ys=[g[1] for g in good]; print(var,'points',len(xs),'%.1fs'%(time.time()-t),flush=True)
        res=P.map(rr,[(xs,[y[k][m] for y in ys]) for k in range(len(G)) for m in range(4)])
        for k,g in enumerate(G): print(var,'<'.join(g),*['%d/%d'%(len(n)-1,len(d)-1) for n,d in res[4*k:4*k+4]])
