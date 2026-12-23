# count zero-excess generic crossing types and compare with trace-monoid gf
import sys, itertools
from collections import defaultdict
def closes(S,sites,box):
    # rectangles process: grow from rectangle list
    rects=[S]+[(x,y,x,y) for x,y in sites]
    ch=True
    while ch:
        ch=False
        for i in range(len(rects)):
            for j in range(i):
                a,b=rects[i],rects[j]
                dx=max(a[0]-b[2],b[0]-a[2],0); dy=max(a[1]-b[3],b[1]-a[3],0)
                if dx*dx+dy*dy<=2 :
                    r=(min(a[0],b[0]),min(a[1],b[1]),max(a[2],b[2]),max(a[3],b[3]))
                    rects=[rects[t] for t in range(len(rects)) if t!=i and t!=j]+[r]; ch=True;break
            if ch:break
    return rects==[box]
def types(kl,kr,ld,lu):
    # columns left kl,right kr; rows down ld, up lu
    k=kl+kr;l=ld+lu;L=8*(k+l+2)
    cols=[-1-i for i in range(kl)]+[L+i for i in range(kr)]
    rows=[-1-i for i in range(ld)]+[L+i for i in range(lu)]
    S=(0,0,L-1,L-1); box=(-kl,-ld,L-1+kr,L-1+lu); cnt=defaultdict(int)
    for m in range(min(k,l)+1):
        for cs in itertools.combinations(range(k),m):
            for rs in itertools.permutations(range(l),m):
                s=[(cols[c],rows[r]) for c,r in zip(cs,rs)]
                fr=[r for r in range(l) if r not in rs]; fc=[c for c in range(k) if c not in cs]
                # generic strip positions: spacing 6
                s+=[(6*(i+1),rows[r]) for i,r in enumerate(fr)]+[(cols[c],6*(i+1)) for i,c in enumerate(fc)]
                if closes(S,s,box): cnt[(len(fr),len(fc))]+=1
    return cnt
def gf(K,Lm,cser):
    # coefficients of 1/(m^2-4cm+2c^2) in a^k b^l x^i y^j ; dict (k,l,i,j). m=(1-x b)(1-y a)
    def mul(p,q):
        r=defaultdict(int)
        for a,u in p.items():
            for b,v in q.items():
                t=tuple(i+j for i,j in zip(a,b))
                if t[0]<=K and t[1]<=Lm: r[t]+=u*v
        return r
    m=mul({(0,0,0,0):1,(0,1,1,0):-1},{(0,0,0,0):1,(1,0,0,1):-1})
    c={(n,n,0,0):cser[n] for n in range(1,min(K,Lm)+1)}
    den=defaultdict(int)
    for t,v in mul(m,m).items(): den[t]+=v
    for t,v in mul(c,m).items(): den[t]-=4*v
    for t,v in mul(c,c).items(): den[t]+=2*v
    assert den[(0,0,0,0)]==1
    neg={t:-v for t,v in den.items() if t!=(0,0,0,0) and v}
    tot=defaultdict(int); cur={(0,0,0,0):1}
    while cur:
        for t,v in cur.items(): tot[t]+=v
        cur={t:v for t,v in mul(cur,neg).items() if v}
    return tot
def cser(n):
    # sigma=t(1+sigma)/(1-sigma) -> large Schroeder; I=sigma/(1+sigma)
    s=[0,1]
    S=[1,2]  # large Schroeder
    for k in range(2,n+1): S.append(((6*k-3)*S[k-1]-(k-2)*S[k-2])//(k+1))
    sig=[0]+[S[k-1] for k in range(1,n+1)]
    I=[0]*(n+1)
    for k in range(1,n+1): I[k]=sig[k]-sum(I[j]*sig[k-j] for j in range(1,k))
    return sig,I
if __name__=="__main__":
    sig,I=cser(8); print("sep",sig,"indec",I)
    T=int(sys.argv[1]); K=T
    g=gf(4,4,I); gl=gf(4,4,[0,1,0,0,0,0])
    for k in range(0,5):
        for l in range(0,k+1):
            if k+l>T or k+l==0: continue
            tot=defaultdict(int)
            for kl in range(k+1):
                for ld in range(l+1):
                    for t,v in types(kl,k-kl,ld,l-ld).items(): tot[t]+=v
            want={(i,j):g[(k,l,i,j)] for i in range(l+1) for j in range(k+1) if g.get((k,l,i,j))}
            loc={(i,j):gl[(k,l,i,j)] for i in range(l+1) for j in range(k+1) if gl.get((k,l,i,j))}
            print(k,l,dict(tot)==want,"local gf equal:",dict(tot)==loc, sorted(want.items())[:5],flush=True)
