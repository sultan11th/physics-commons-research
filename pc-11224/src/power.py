# combinatorial part of the uniform bound: every diagram, time order and size order. usage: power.py nmax parts
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from importlib import import_module
E=import_module('diagrams')
from itertools import permutations
def orders(child,N):
    def rec(S,seq):
        if len(seq)==N: yield seq; return
        for v in range(N):
            if not S>>v&1 and not child[v]&~S: yield from rec(S|1<<v,seq+[v])
    yield from rec(0,[])
def check(n,part=0,parts=1):
    cnt=viol=badblocks=0
    for it,t in enumerate(E.trees(2*n+1)):
        if it%parts!=part: continue
        nodes=E.flat(t); N=2*n; par=[None]*N; lp=[None]*(2*n+1); child=[0]*N
        for i,ab in enumerate(nodes):
            for r in ab:
                if r[0]=='n': par[r[1]]=i; child[i]|=1<<r[1]
                else: lp[r[1]]=i
        for ext in range(2*n+1):
            for prs in E.pairings([l for l in range(2*n+1) if l!=ext]):
                lm=[None]*(2*n+1); lm[ext]=[0]*n
                for j,(a,b) in enumerate(prs):
                    u=[0]*n; u[j]=1; lm[a]=u; lm[b]=[-q for q in u]
                mom=[]; ok=True
                for i,(a,b) in enumerate(nodes):
                    ka=mom[a[1]] if a[0]=='n' else lm[a[1]]; kb=mom[b[1]] if b[0]=='n' else lm[b[1]]
                    K=[u+v for u,v in zip(ka,kb)]
                    if i<N-1 and not any(K): ok=False; break
                    mom.append(K)
                if not ok: continue
                ords=list(orders(child,N))
                for pi in permutations(range(1,n+1)):      # pi[j] = size rank of chord j
                    idx=[max([pi[j] for j in range(n) if K[j]],default=0) for K in mom]
                    # lines: (a,b,index) response i->par, chords
                    lines=[(i,par[i],idx[i]) for i in range(N-1)]+[(lp[a],lp[b],pi[j]) for j,(a,b) in enumerate(prs)]
                    for seq in ords:
                        pos={v:q for q,v in enumerate(seq)}
                        cnt+=1
                        L=[(min(pos[a],pos[b]),max(pos[a],pos[b]),k) for a,b,k in lines]
                        s=[max(k for a,b,k in L if a<=j<b) for j in range(N-1)]
                        for i in range(1,n+1):
                            heavy=[l for l in L if l[2]>=i]
                            j=0
                            while j<N-1:
                                if s[j]<i: j+=1; continue
                                e=j
                                while e<N-1 and s[e]>=i: e+=1
                                verts=range(j,e+1); comp={v:v for v in verts}
                                def fd(v):
                                    while comp[v]!=v: v=comp[v]
                                    return v
                                cc={}; H=[l for l in heavy if j<=l[0] and l[1]<=e]
                                for a,b,k in H: comp[fd(a)]=fd(b)
                                touched={v for l in H for v in l[:2]}
                                roots={fd(v) for v in touched}
                                chords=sum(1 for q in range(n) if pi[q]>=i and j<=pos[lp[prs[q][0]]]<=e)
                                out=sum(1 for v in verts if idx[seq[v]]>=i)
                                inn=0
                                for v in touched:
                                    for r in nodes[seq[v]]:
                                        kk=idx[r[1]] if r[0]=='n' else max([pi[q] for q in range(n) if lm[r[1]][q]],default=0)
                                        inn+=kk<i
                                y=len(verts)-len(touched)
                                deg=out-2*(e-j)
                                if deg!=2-2*y-2*chords-inn: viol+=1
                                bad=len(roots)==1 and inn==1 and y==0
                                badblocks+=bad
                                if deg>-2*chords+(1 if bad else 0): viol+=1
                                j=e
    return cnt,badblocks,viol
if __name__=='__main__':
    from multiprocessing import Pool
    q=int(sys.argv[2])
    for n in range(1,int(sys.argv[1])+1):
        with Pool(q) as p: R=p.starmap(check,[(n,k,4*q) for k in range(4*q)])
        print('loops',n,'cases, excess blocks, violations:',*[sum(r[i] for r in R) for i in range(3)],flush=True)
