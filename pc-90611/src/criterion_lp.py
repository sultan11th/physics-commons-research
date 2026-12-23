# LP: is there an exploration + selector with one-step monotone weights? minimise slack C: allow g1_b >= g0_b - slack, minimise total slack
import sys, itertools, numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
def solve(n,P,B,verbose=False):
    # vertices 0..n-1, o=0, P[(i,j)] prob ; B set (0 not in B)
    nv=[0]; rowsE=[];rowsU=[];slacks=[]
    def new(k=1):
        a=nv[0]; nv[0]+=k; return a
    pr=lambda i,j: P.get((min(i,j),max(i,j)),0)
    B=frozenset(B); cnt=[0]
    def node(S,T,R,m,g):
        # m var idx, g dict b->var. T: dict v-> frozenset revealed closed
        cnt[0]+=1
        opts=[]
        # can still reach unreached B?
        # component check
        reach=set(S);ch=True
        while ch:
            ch=False
            for v in range(n):
                if v in reach: continue
                for u in reach:
                    if pr(u,v)>0 and not(u in S and u in T.get(v,())):
                        reach.add(v);ch=True;break
        for b in list(g):
            if b not in reach:
                rowsE.append(([(g[b],1)],0))
        live=[b for b in g if b in reach]
        if not live: return
        for v in range(n):
            if v in S: continue
            q=1
            for u in S:
                if u not in T.get(v,()): q*=1-pr(u,v)
            if q<1: opts.append((v,1-q))
        ms=[];parts={b:[] for b in live}
        for v,q in opts:
            me=new(); ms.append((me,1))
            g1={b:new() for b in live}; g0={b:new() for b in live}
            for b in live:
                parts[b]+= [(g1[b],q),(g0[b],1-q)]
                s=new(); slacks.append((s,1.0))
                rowsU.append(([(g0[b],1),(g1[b],-1),(s,-1)],0))
            T0=dict(T);T0[v]=frozenset(S)
            node(S,T0,R,me,g0)
            T1={w:c for w,c in T.items() if w!=v}
            if v in live:
                tot=[(g1[b],1) for b in live]+[(me,-1)]
                (rowsU if R else rowsE).append((tot,0))
                node(S|{v},T1,True,me,{b:g1[b] for b in live if b!=v})
            else: node(S|{v},T1,R,me,g1)
        rowsE.append((ms+[(m,-1)],0))
        for b in live: rowsE.append((parts[b]+[(g[b],-1)],0))
    m=new(); g={b:new() for b in B}
    rowsE.append(([(m,1)],1))
    node(frozenset([0]),{},False,m,g)
    def mat(rows):
        r=[];c=[];d=[];h=[]
        for i,(l,rhs) in enumerate(rows):
            for a,x in l: r.append(i);c.append(a);d.append(x)
            h.append(rhs)
        return coo_matrix((d,(r,c)),shape=(len(rows),nv[0])).tocsr(),h
    c=np.zeros(nv[0])
    for s,w in slacks:c[s]=w
    A,b=mat(rowsE);U,u=mat(rowsU)
    r=linprog(c,A_ub=U,b_ub=u,A_eq=A,b_eq=b,method='highs')
    return r.status,(r.fun if r.status==0 else None),nv[0],[r.x[g[b]] for b in sorted(B)] if r.status==0 else None
if __name__=="__main__":
    K4={e:.5 for e in itertools.combinations(range(4),2)}
    print('star3',solve(4,{(0,1):.5,(0,2):.5,(0,3):.5},[1,2,3]))
    print('K4',solve(4,K4,[1,2,3]))
    print('K4 .2',solve(4,{e:.2 for e in K4},[1,2,3]))
    print('K23 like: o-u,o-v ; u,v-b1..3',solve(6,{**{(0,1):.5,(0,2):.5},**{(i,j):.5 for i in(1,2) for j in(3,4,5)}},[3,4,5]))
