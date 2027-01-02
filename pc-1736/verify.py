"""Checks for "Dual-rail cluster gates under amplitude damping". Run: python3 -I verify.py   (numpy only, about 1 minute, one core)
Prints one line per claim. Exit code 0 only if all claims pass. What rests on the written proof is said on the claim line."""
import sys, itertools, random, time
from fractions import Fraction as F
from math import comb
import numpy as np
T00=time.time()
RES={}
def note(*a): print('   ',*a,flush=True)
def claim(n,ok,txt):
    RES[n]=bool(ok); print('CLAIM %d: %s  %s'%(n,'PASS' if ok else 'FAIL',txt),flush=True); print('%.0f s'%(time.time()-T00),file=sys.stderr,flush=True)
# ---------------------------------------------------------------- lattice generator, bit sets are Python integers
NB=((1,0),(-1,0),(0,1),(0,-1))
def bits(S):
    while S:
        l=S&-S; yield l.bit_length()-1; S^=l
class Circ:
    """blocks: name -> dict(tau,t1,t0,d) or dict(tau,t1,grow=[(t0,1),(t1,d1),...]). cnots: list (t,A,B), A type C at layer t."""
    def __init__(s,blocks,cnots):
        s.b=blocks; s.cn=cnots
        for b in blocks.values():
            if 'grow' not in b: b['grow']=[(b['t0'],b['d'])]
        s.nodes={}; s.adj=[]; s.names=[]
        s.build()
    def typ(s,A,t): return (t+s.b[A]['tau'])%2      # 0 = C, 1 = C^H
    def size(s,A,t):
        D=0
        for (ts,ds) in s.b[A]['grow']:
            if t>=ts: D=ds
        return D
    def start(s,A,x,y):
        prev=None
        if s.typ(A,s.b[A]['grow'][0][0])==1: x,y=y,x      # a block born at a type C^H layer has the mirrored geometry
        for (ts,ds) in s.b[A]['grow']:
            if x<=2*ds-2 and y<=2*ds-2:
                return ts if prev is None or y>2*prev-2 else ts+1
            prev=ds
        return 10**9
    def has(s,A,x,y,t): return x>=0 and y>=0 and s.start(A,x,y)<=t<=s.b[A]['t1']
    def checks_at(s,A,t,kind):
        m=2*s.size(A,t)-2
        return [(x,y) for x in range(m+1) for y in range(m+1) if (x%2,y%2)==((1,0) if kind=='P' else (0,1))]
    def nbr(s,A,f,t): return [(f[0]+a,f[1]+b) for a,b in NB if s.has(A,f[0]+a,f[1]+b,t)]
    def add(s,n): s.nodes[n]=len(s.names); s.names.append(n); s.adj.append(0)
    def edge(s,a,b):
        i,j=s.nodes[a],s.nodes[b]; s.adj[i]^=1<<j; s.adj[j]^=1<<i
    def build(s):
        for A,b in s.b.items():
            for t in range(b['grow'][0][0],b['t1']+1):
                m=2*s.size(A,t)-2
                for x in range(m+1):
                    for y in range(m+1):
                        if (x+y)%2==0 and s.has(A,x,y,t): s.add(('d',A,x,y,t))
                for f in s.checks_at(A,t,'V' if s.typ(A,t)==0 else 'P'):
                    if s.nbr(A,f,t): s.add(('a',A,f[0],f[1],t))
        for n in list(s.names):
            k,A,x,y,t=n
            if k=='d' and ('d',A,x,y,t+1) in s.nodes: s.edge(n,('d',A,x,y,t+1))
            if k=='a':
                for q in s.nbr(A,(x,y),t): s.edge(n,('d',A,q[0],q[1],t))
        s.cross={}
        for (t,A,B) in s.cn:
            assert s.typ(A,t)==0 and s.typ(B,t)==1 and s.size(A,t)==s.size(B,t)
            assert (A,t) not in s.cross and (B,t) not in s.cross
            s.cross[A,t]=B; s.cross[B,t]=A
            for n in list(s.names):
                if n[0]=='d' and n[1]==A and n[4]==t: s.edge(n,('d',B,n[2],n[3],t))
        s.checks=[]; s.cinfo=[]
        for A,b in s.b.items():
            for t in range(b['grow'][0][0],b['t1']+1):
                xk='P' if s.typ(A,t)==0 else 'V'
                for f in s.checks_at(A,t,xk):
                    now=s.nbr(A,f,t); nxt=s.nbr(A,f,t+1)
                    if not now or any(q not in now for q in nxt): continue
                    S=0
                    for q in now: S^=1<<s.nodes[('d',A,q[0],q[1],t)]
                    for u in (t-1,t+1):
                        n=('a',A,f[0],f[1],u)
                        if n in s.nodes: S^=1<<s.nodes[n]
                    if (A,t) in s.cross: S^=1<<s.nodes[('a',s.cross[A,t],f[0],f[1],t)]
                    s.checks.append(S); s.cinfo.append((xk,A,f,t))
    def boundary(s,S):
        r=0
        for k in bits(S): r^=s.adj[k]
        return r
    def line(s,A,t,i,j):
        S=0
        for y in range(0,2*s.size(A,t)-1,2):
            n=('d',A,2*i,y,t) if s.typ(A,t)==0 else ('d',A,y,2*j,t)
            if n in s.nodes: S^=1<<s.nodes[n]
        return S
    def switch(s,A,t,sel):
        """ancillas at layer t that move the Z-type line from the one used at layer t-1 to the one used at layer t+1"""
        k=1-s.typ(A,t)                                    # type C: rows (k=1), type C^H: columns (k=0)
        new=sel(A,t+1)[k]; old=sel(A,t-1)[k] if t>s.b[A]['grow'][0][0] else 0
        S=0; m=2*s.size(A,t)-2
        for u in range(2*min(old,new)+1,2*max(old,new),2):
            for w in range(0,m+1,2):
                f=(w,u) if k==1 else (u,w)
                if ('a',A,f[0],f[1],t) in s.nodes: S^=1<<s.nodes[('a',A,f[0],f[1],t)]
        return S
    def logicals(s,sel):
        """sel(A,t)->(i,j). Returns {A: support of the frame-corrected logical X-type outcome at the last layer of A}"""
        sX={};sZ={};out={}
        for t in range(min(b['grow'][0][0] for b in s.b.values()),max(b['t1'] for b in s.b.values())+1):
            for A,b in s.b.items():
                if b['grow'][0][0]==t: sX[A]=0; sZ[A]=0
            for (u,A,B) in s.cn:
                if u==t: sX[A]^=sZ[B]; sX[B]^=sZ[A]
            for A,b in s.b.items():
                if b['grow'][0][0]<=t<=b['t1']:
                    if t<b['t1']: sZ[A]^=s.switch(A,t,sel)
                    L=s.line(A,t,*sel(A,t))
                    if t==b['t1']: out[A]=sX[A]^L
                    else: sX[A],sZ[A]=sZ[A],sX[A]^L
        return out
def basis(vs):
    B={}
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in B: v^=B[h]
            else: B[h]=v; break
    return B
def inspan(B,v):
    while v:
        h=v.bit_length()-1
        if h not in B: return False
        v^=B[h]
    return True
def erased(c,lost):
    E=0
    for v in lost: E|=c.adj[v]|(1<<v)
    return E
def decodable(S,E,checks): return inspan(basis([k&E for k in checks if k&E]),S&E)
def layer(c,S): return max(c.names[k][4] for k in bits(S))
# ================================================================ CLAIM 1: exact law off the discarded set
# Exact integers. Pair levels: 0=|10>, 1=|01>, 2=|00>. For a fixed loss record every pair is live or lost, so common factors can be dropped.
def run_pairs(n,edges,phase,losses,partial=True):
    """losses: {v:(step,rail)}. steps: 0 prepare, 1 exchange, 2.. one CZ per step in the order of edges, then exchange, read.
    Returns integer array of squared amplitudes of the record (X outcome 0/1, 2 = lost)."""
    re=np.zeros((3,)*n,dtype=object); im=re.copy(); re[(0,)*n]=1; lost=set()
    def one(v,M):
        nonlocal re,im
        re=np.moveaxis(np.tensordot(M,np.moveaxis(re,v,0),axes=(1,0)),0,v); im=np.moveaxis(np.tensordot(M,np.moveaxis(im,v,0),axes=(1,0)),0,v)
    had=np.array([[1,1,0],[1,-1,0],[0,0,1]],dtype=object)
    def jump(s):
        for v,(t,r) in losses.items():
            if t==s and v not in lost:
                M=np.zeros((3,3),dtype=object); M[2,r]=1; one(v,M); lost.add(v)
    def diag(vs,pr,pi,scale):       # multiplies the component with all vs in level 1 by (pr+i pi)/scale
        nonlocal re,im
        idx=[slice(None)]*n
        for v in vs: idx[v]=1
        idx=tuple(idx); a,b=re*scale,im*scale
        a[idx],b[idx]=re[idx]*pr-im[idx]*pi,re[idx]*pi+im[idx]*pr
        re,im=a,b
    jump(0)
    for v in range(n): one(v,had)
    jump(1)
    for v in phase: diag([v],3,4,5)
    for k,e in enumerate(edges):
        s=2+k
        hit=[v for v in e if v in losses and losses[v][0]==s and v not in lost]
        if hit and partial: diag(e,3,4,5); jump(s); 
        else: diag(e,-1,0,1); jump(s)
        # if the pair is lost in the middle of the CZ, the rest of the CZ acts trivially because the component with level 1 is empty
    for v in range(n): one(v,had)
    jump(2+len(edges)); return re*re+im*im
def law(P,keep):
    ax=tuple(k for k in range(P.ndim) if k not in keep); Q=P.sum(axis=ax); return Q,sum(Q.ravel())
def same(Pa,Pb,keep):
    A,a=law(Pa,keep); B,b=law(Pb,keep); return a>0 and b>0 and all(x*b==y*a for x,y in zip(A.ravel(),B.ravel()))
def check1():
    edges=[(0,1),(1,2),(5,2),(1,3),(4,2),(4,3),(5,3)]; n=6; nb={v:{a+b-v for a,b in edges if v in (a,b)} for v in range(n)}
    ideal=run_pairs(n,edges,[4],{}); ok=True; cnt=0; ctrl=False
    last=2+len(edges)
    for v in range(n):
        keep=[u for u in range(n) if u!=v and u not in nb[v]]
        for s in range(last+1):
            P=run_pairs(n,edges,[4],{v:(s,0)})+run_pairs(n,edges,[4],{v:(s,1)}); cnt+=1
            ok&=same(P,ideal,keep)
            if v==0: ctrl|=not same(P,ideal,[u for u in range(n) if u!=v])      # partners kept: the law must change for some s
    rng=random.Random(1)
    for _ in range(25):
        v,w=rng.sample(range(n),2); s,t=rng.randrange(last+1),rng.randrange(last+1)
        keep=[u for u in range(n) if u not in (v,w) and u not in nb[v] and u not in nb[w]]
        if not keep: continue
        P=sum(run_pairs(n,edges,[4],{v:(s,a),w:(t,b)}) for a in (0,1) for b in (0,1)); cnt+=1; ok&=same(P,ideal,keep)
    Q,tot=law(ideal,[2,3,4,5]); vals={F(int(x),int(tot)) for x in Q.ravel()}
    note('exact conditional laws compared:',cnt,' all equal to the ideal law:',ok,' ideal law has',len(vals),'different probabilities')
    note('negative control, records of the partners of a lost pair kept: law changes:',ctrl)
    return ok and ctrl and len(vals)>1
def lindblad():
    """continuous damping during every gate, 4 pairs, star v-w, w-u1, w-u2 (3 levels per pair). Returns loss prob. error, parity error on u1,u2 after loss of v or w"""
    n=4; g=0.07; dim=3**n; I=np.eye(3)
    def op(M,v): return __import__('functools').reduce(np.kron,[M if k==v else I for k in range(n)])
    s=[op(np.outer([0,0,1],[1,0,0]),v) for v in range(n)]+[op(np.outer([0,0,1],[0,1,0]),v) for v in range(n)]
    num=[op(np.diag([1,1,0]),v) for v in range(n)]; b=[op(np.diag([0,1,0]),v) for v in range(n)]
    Y=[op(np.array([[0,-1j,0],[1j,0,0],[0,0,0]]),v) for v in range(n)]
    steps=[sum(Y)*(np.pi/4)]+[np.pi*b[x]@b[y] for x,y in ((0,1),(1,2),(1,3))]+[sum(-y for y in Y)*(np.pi/4)]
    r=np.zeros((dim,dim),complex); r[0,0]=1; G=sum(num)*g/2; K=150
    def f(H,r):
        A=-1j*H-G; X=A@r; X=X+X.conj().T
        for q in s: X=X+g*(q@r@q.T)
        return X
    for H in steps:
        h=1/K
        for _ in range(K):
            a=f(H,r); c=f(H,r+h/2*a); d=f(H,r+h/2*c); e=f(H,r+h*d); r=r+h/6*(a+2*c+2*d+e)
    P=np.real(np.diag(r)).reshape((3,)*n); q=1-np.exp(-g*len(steps))
    e1=max(abs(P.take(2,axis=v).sum()-q) for v in range(n)); L=P[2,:2,:2,:2].sum(axis=0); e2=L[0,1]+L[1,0]; e3=abs(L.sum()-q*(1-q)**3)
    M=P[0:2,2,:2,:2].sum(axis=0); e4=M[0,1]+M[1,0]                    # w itself lost: u1,u2 are partners, parity is damaged (control)
    return e1,e2,e3,e4
def prep_loss(g,om,K=4000):
    """rail driven from |0> to |1> by a resonant pulse of area pi with damping during the pulse: probability that the pair is lost after it"""
    h=1/K; r=np.array([1.,0.,0.])
    def f(s,r): w=om(s); return np.array([-w*r[2]+g*r[1],w*r[2]-g*r[1],w/2*(r[0]-r[1])-g/2*r[2]])
    for i in range(K):
        s=i*h; a=f(s,r); b=f(s+h/2,r+h/2*a); c=f(s+h/2,r+h/2*b); d=f(s+h,r+h*c); r=r+h/6*(a+2*b+2*c+d)
    return 1-r[1]
# ================================================================ class structure, paths, clusters
class Cls:
    """primal class 'P' or dual class 'V' of a circuit"""
    def __init__(s,c,k):
        s.c=c; s.k=k; s.ch=[S for S,i in zip(c.checks,c.cinfo) if i[0]==k]; s.info=[i for i in c.cinfo if i[0]==k]; s.ax=0 if k=='P' else 1
        s.own=0
        for v,(ty,A,x,y,t) in enumerate(c.names):
            dat=ty=='d' and c.typ(A,t)==(0 if k=='P' else 1); anc=ty=='a' and (x%2==1)==(k=='P')
            if dat or anc: s.own|=1<<v
        s.n2c={}
        for j,S in enumerate(s.ch):
            for v in bits(S): s.n2c.setdefault(v,set()).add(j)
        s.E=[erased(c,[v])&s.own for v in range(len(c.names))]
        s.T=[set().union(*[s.n2c.get(w,set()) for w in bits(e)]) for e in s.E]; s.by={}
        for v,t in enumerate(s.T):
            for j in t: s.by.setdefault(j,[]).append(v)
    def blocked(s,v):
        """columns (class P) or rows (class V) whose line data are erased by the loss of v"""
        return {s.c.names[w][2+s.ax]//2 for w in bits(s.E[v]) if s.c.names[w][0]=='d' and s.c.names[w][2]%2==0}
    def reach(s,start,lost):
        """largest number of losses on a shortest path that starts in `start` (losses are joined if a check meets both erased sets)"""
        seen=set(start); cur=list(seen); k=0
        while cur:
            k+=1; cur=[w for w in lost if w not in seen and any(s.T[w]&s.T[v] for v in cur)]; seen|=set(cur)
        return k
def windows(c,A):
    g=c.b[A]['grow']; return [(ts,g[s+1][0]+1,ds) for s,(ts,ds) in enumerate(g[:-1])]
def cluster(C,x,lost):
    """connected component of the loss x among the losses"""
    K={x}; cur=[x]
    while cur: cur=[w for w in lost if w not in K and any(C.T[w]&C.T[v] for v in cur)]; K|=set(cur)
    return K
def birth_rule(c,cl,lost,rule='G2'):
    """Rule (G2): for every loss x that touches a window W_s no loss of its cluster is more than 2(h-2) in the column coordinate
    or 4(h-2) layers away from x, and for h=1 no loss touches W_s. Clusters only grow, so this rule is monotone.
    Two wrong rules are kept as negative controls: 'path' (shortest path distance >= h, not monotone), 'set' (distance from the set of touching losses)."""
    for C in cl:
        for A in c.b:
            for a,b,ds in windows(c,A):
                st=[v for v in lost if any(c.names[w][1]==A and a<=c.names[w][4]<=b for w in bits(C.E[v]))]
                h=max(1,(ds+1)//2)
                if not st: continue
                if h==1: return False
                if rule=='set':
                    if C.reach(st,lost)>=h: return False
                elif rule=='path':
                    if any(C.reach([x],lost)>=h for x in st): return False
                else:
                    for x in st:
                        X=c.names[x]
                        for w in cluster(C,x,lost):
                            W=c.names[w]
                            if abs(W[2+C.ax]-X[2+C.ax])>2*(h-2) or abs(W[4]-X[4])>4*(h-2): return False
    return True
def accept(c,cl,lost,d,rule='G2'):
    """Rules (G1) and (G2)"""
    if len(lost)>=d and any(C.reach([v],lost)>=d for C in cl for v in lost): return False
    return birth_rule(c,cl,lost,rule)
def born(tau,t0,dl,t1): return dict(tau=tau,t1=t1,grow=[(t0+2*s,D) for s,D in enumerate(dl)])
def born_circuit(dl):
    T=2*(len(dl)-1)+2
    return Circ({'A':born(0,0,dl,T+4),'B':born(1,0,dl,T+5),'D':born(1,1,dl,T+6)},[(T,'A','B'),(T+1,'B','A'),(T+2,'A','D'),(T+3,'D','A')])
def late_circuit(dl,three):
    """births in two or three blocks, logical CNOTs only from layer t_S+2d+4 on, as condition (G3) of the proof asks"""
    T=2*(len(dl)-1)+2*dl[-1]+4; b={'A':born(0,0,dl,T+2),'B':born(1,0,dl,T+3)}; cn=[(T,'A','B'),(T+1,'B','A')]
    if three: b={'A':born(0,0,dl,T+4),'B':born(1,0,dl,T+5),'D':born(1,1,dl,T+6)}; cn+=[(T+2,'A','D'),(T+3,'D','A')]
    return Circ(b,cn)
def stage_sel(c,i,j,st):
    def f(A,t):
        b=c.b[A]; ts=b['grow'][st][0]; first=c.typ(A,b['grow'][0][0])
        return (i if t>=ts+(2 if first==0 else 1) else 0, j if t>=ts+(1 if first==0 else 2) else 0)
    return f
def one_block(dl,tau,extra): return Circ({'A':born(tau,0,dl,2*(len(dl)-1)+extra)},[])
def deep(c,cl,lost):
    """0: no loss touches a window with h_s >= 2, 1: some loss does, 2: such a loss is joined to another loss"""
    m=0
    for C in cl:
        for A in c.b:
            for a,b,ds in windows(c,A):
                if ds<3: continue
                for v in lost:
                    if any(c.names[w][1]==A and a<=c.names[w][4]<=b for w in bits(C.E[v])): m=max(m,1,min(2,C.reach([v],lost)))
    return m
def check2(c,dl,seed,nrand,pairs=None,low=(0,0),lines=None):
    """pairs: None = all pairs of joined losses, otherwise the number of sampled pairs. nrand: number of random loss sets, fixed, lines: if given, only these columns and rows are tested as representatives"""
    d=dl[-1]; n=len(c.names); ref=c.logicals(lambda A,t:(0,0)); cl=[Cls(c,k) for k in 'PV']; ok=True
    born_nodes={c.nodes[('d',A,0,0,b['grow'][0][0])] for A,b in c.b.items()}; bm=sum(1<<v for v in born_nodes)
    a=all(c.boundary(S)==0 and S&bm==0 and all(c.adj[v]&S==0 for v in bits(S)) for S in c.checks)
    a&=all(S&~C.own==0 for C in cl for S in C.ch)&(cl[0].own^cl[1].own==(1<<n)-1)&all(c.boundary(S)&~bm==0 for S in ref.values())
    avail={A:[k for k in c.checks if layer(c,k)<=c.b[A]['t1']] for A in ref}; B={A:basis(avail[A]) for A in ref}; r=True; nr=0
    for st in range(len(dl)):
        for i in (range(dl[st]) if lines is None else [z for z in lines if z<dl[st]]):
            for j in (range(dl[st]) if lines is None else [z for z in lines if z<dl[st]]):
                o=c.logicals(stage_sel(c,i,j,st)); nr+=1
                r&=all(inspan(B[A],o[A]^ref[A]) for A in ref)
    b1=all(len(C.blocked(v))<=1 for C in cl for v in range(n))
    b2=all(all(abs(C.info[j][2][C.ax]-c.names[v][2+C.ax])<=(1 if c.names[v][2+C.ax]%2==0 else 0) for j in C.T[v]) for C in cl for v in range(n))
    dec=lambda lost:all(decodable(S,erased(c,lost),avail[A]) for A,S in ref.items())
    s1=[accept(c,cl,[v],d) for v in range(n)]; x=all(dec([v]) for v in range(n) if s1[v]); npair=0; acc=bad=rejbad=0
    rng=random.Random(seed); hard=[0,0,0]; line={}
    for v,X in enumerate(c.names):
        for k in (0,1): line.setdefault((X[1],X[4],k,X[2+k]),[]).append(v)
    near=[(v,w) for v in range(n) if s1[v] for w in range(v+1,n) if s1[w] and any(C.T[v]&C.T[w] for C in cl)]
    rng.shuffle(near); full=pairs is None or pairs>=len(near)
    for v,w in near[:pairs]:
        npair+=1
        if accept(c,cl,[v,w],d): x&=dec([v,w])
    for _trial in range(nrand):
        lost=[rng.randrange(n)]; C=rng.choice(cl)
        for _ in range(rng.choice([1,2,3,5])):
            if rng.random()<.7 and C.T[lost[-1]]: lost.append(rng.choice(C.by[rng.choice(sorted(C.T[lost[-1]]))]))
            else: lost.append(rng.randrange(n))
        if rng.random()<.25:       # losses on one line of one layer, such clusters are long but not wide
            X=c.names[lost[0]]; lost+=[v for v in line[(X[1],X[4],C.ax,X[2+C.ax])] if rng.random()<.6]
        lost=sorted(set(lost)); g=accept(c,cl,lost,d); u=dec(lost)
        if g: acc+=1; bad+=not u; hard[deep(c,cl,lost)]+=1
        else: rejbad+=not u
    note('growth',dl,': nodes',n,'checks',len(c.checks),'structure',a,'| representatives',nr,'differ by checks',r,'| one column/row per loss',b1,b2)
    note('   single losses',sum(s1),'accepted, all decodable | adjacent pairs tested',npair,'(all)' if full else '(sample)','ok',x,'| random sets',nrand,'accepted',acc,'undecodable',bad,'(with a loss at a window with h >= 2:',hard[1]+hard[2],', joined to another loss:',hard[2],')','| rejected and undecodable (control)',rejbad)
    return a and r and b1 and b2 and x and bad==0 and acc>100 and rejbad>0 and hard[1]+hard[2]>=low[0] and hard[2]>=low[1]
def set_rule_control():
    """Four losses at distance 5 that the weaker rule accepts although the outcome cannot be decoded. Rule (G2) rejects them."""
    c=one_block([1,2,4,5],0,4); cl=[Cls(c,k) for k in 'PV']; ref=c.logicals(lambda A,t:(0,0))['A']
    lost=sorted(c.nodes[k] for k in (('d','A',0,8,6),('d','A',2,8,6),('a','A',4,7,6),('a','A',6,7,6)))
    return accept(c,cl,lost,5,'set') and not decodable(ref,erased(c,lost),c.checks) and not accept(c,cl,lost,5)
def monotone(seed,ntry):
    """Distance 9, window with h = 4. Returns: the shortest path rule rejects four losses and accepts them with a fifth one (so it is not monotone),
    the rule (G2) accepts both sets (they are not wide) and both are decodable, and in random nested pairs of loss sets (G2) never accepts the larger set and rejects the smaller one. Number of pairs with a change of the decision."""
    c=one_block([1,2,4,8,9],0,4); cl=[Cls(c,k) for k in 'PV']; n=len(c.names)
    L=sorted(c.nodes[('d','A',x,y,9)] for x,y in ((1,1),(2,2),(3,1),(4,0))); M=sorted(L+[c.nodes[('d','A',2,0,9)]])
    a=not birth_rule(c,cl,L,'path') and birth_rule(c,cl,M,'path'); ref=c.logicals(lambda A,t:(0,0))['A']
    b=birth_rule(c,cl,L) and birth_rule(c,cl,M) and all(decodable(ref,erased(c,Q),c.checks) for Q in (L,M))
    rng=random.Random(seed); bad=badp=chg=0; late=[v for v in range(n) if c.names[v][4]>=7]
    for _ in range(ntry):
        C=rng.choice(cl); big=[rng.choice(late)]
        for _k in range(rng.choice([2,3,4,5,6])): big.append(rng.choice(C.by[rng.choice(sorted(C.T[rng.choice([v for v in big if C.T[v]])]))]) if any(C.T[v] for v in big) else rng.choice(late))
        big=sorted(set(big)); drop=rng.choice(big); small=[v for v in big if v!=drop]
        g,f=birth_rule(c,cl,big),birth_rule(c,cl,small); bad+=g and not f; chg+=f and not g
        badp+=birth_rule(c,cl,big,'path') and not birth_rule(c,cl,small,'path')
    return a,b,bad,chg,badp
def semantics(dl,phis):
    """All correlators of the decoded outcomes of the physical graph circuit (from stabilizers, with signs) against a direct run of the logical circuit:
    birth in diag(1,e^{i phi})|+>, H between layers, CZ for a transversal CZ, X readout."""
    c=born_circuit(dl); ref=c.logicals(lambda A,t:(0,0)); names=sorted(ref); born_at={A:c.b[A]['grow'][0][0] for A in names}; end={A:c.b[A]['t1'] for A in names}
    cn={A:c.nodes[('d',A,0,0,born_at[A])] for A in names}; err=0; nz=0
    H=np.array([[1,1],[1,-1]])/2**.5; psi=np.zeros((1,),complex); psi[0]=1; live=[]; k=len(names); full={}
    psi=np.ones(1,complex); order=[]
    for A in names: psi=np.kron(psi,np.array([1,np.exp(1j*phis[A])])/2**.5)      # a block not yet born or already ended is idle
    psi=psi.reshape((2,)*k); ax={A:i for i,A in enumerate(names)}
    for t in range(0,max(end.values())+1):
        for u,A,B in c.cn:
            if u==t:
                i=[slice(None)]*k; i[ax[A]]=1; i[ax[B]]=1; psi=psi.copy(); psi[tuple(i)]*=-1
        for A in names:
            if born_at[A]<=t<end[A]: psi=np.moveaxis(np.tensordot(H,np.moveaxis(psi,ax[A],0),axes=(1,0)),0,ax[A])
    for A in names: psi=np.moveaxis(np.tensordot(H,np.moveaxis(psi,ax[A],0),axes=(1,0)),0,ax[A])
    P=abs(psi)**2
    for e in itertools.product((0,1),repeat=k):
        if not any(e): continue
        S=0
        for A,b in zip(names,e):
            if b: S^=ref[A]
        logic=sum(P[i]*(-1)**sum(x*y for x,y in zip(i,e)) for i in itertools.product((0,1),repeat=k))
        ph=1; X=Z=0                                  # running product ph * X^X Z^Z of K_v = X_v Z_{N(v)}
        for v in bits(S):
            if Z>>v&1: ph=-ph
            X^=1<<v; Z^=c.adj[v]
        val=complex(ph)                              # prod K = ph X_S Z_dS has expectation 1, so <X_S Z_dS> = ph
        for A in names:
            v=cn[A]; inS=S>>v&1; inZ=Z>>v&1; f=phis[A]
            if inS and inZ: val*=-1j*np.sin(f)        # diag(1,e^{if})^+ X diag(1,e^{if}) = cos f X - i sin f X Z
            elif inS: val*=np.cos(f)
            elif inZ: val=0
        err=max(err,abs(val-logic)); nz+=abs(logic)>1e-9
    return err,nz
def line_kills(d):
    """negative control: d losses on one line destroy the memory, any d-1 of them do not"""
    c=Circ({'A':dict(tau=0,t0=0,t1=4,d=d)},[]); S=c.logicals(lambda A,t:(0,0))['A']
    L=[c.nodes[('d','A',2*i,0,2)] for i in range(d)]
    return not decodable(S,erased(c,L),c.checks) and all(decodable(S,erased(c,L[:k]+L[k+1:]),c.checks) for k in range(d))
# ================================================================ CLAIM 3: counting constants
def counts(c):
    """for each class the maximum over checks of the exit count, split by kind of the lost pair (data, ancilla), and related maxima"""
    out=[]
    for k in 'PV':
        C=Cls(c,k); best={}
        X=lambda j:C.info[j][2][C.ax]
        for j,vs in C.by.items():
            r=dict(all=0,d=0,a=0,up=0,upw=0,dn=0,num=len(vs),nd=0)
            for v in vs:
                e=len(C.T[v])-1; z=c.names[v][0]; r['all']+=e; r[z]+=e; u=sum(X(l)>X(j) for l in C.T[v]); r['up']+=u
                r['upw']+=u*(10 if z=='d' else 8); r['dn']+=sum(X(l)<X(j) for l in C.T[v]); r['nd']+=z=='d'
            for q in r: best[q]=max(best.get(q,0),r[q])
            best['w10']=max(best.get('w10',0),10*r['d']+8*r['a']); best['w11']=max(best.get('w11',0),11*r['d']+8*r['a'])
            best['k10']=max(best.get('k10',0),10*r['nd']+8*(r['num']-r['nd'])); best['k11']=max(best.get('k11',0),11*r['nd']+8*(r['num']-r['nd']))
            f=lambda s:sum((10 if c.names[v][0]=='d' else 8)*sum(s(X(l)-X(j)) for l in C.T[v] if l!=j) for v in vs)
            best['mid']=max(best.get('mid',0),f(lambda z:z==0))
        best['J']=max(map(len,C.T)); out.append(best)
    return out
# ================================================================ CLAIM 5, 6: bare qubits
def B_low(d,eta):
    """1/2 sum_k C(d,k) min(eta^k (1-eta)^(d-k), eta^(d-k) (1-eta)^k), exact"""
    return F(1,2)*sum(comb(d,k)*min(eta**k*(1-eta)**(d-k),eta**(d-k)*(1-eta)**k) for k in range(d+1))
def bare_bayes(n,edges,L,p,rng):
    """exact density matrix run of a bare graph circuit with damping after every step, returns the Bayes error of Z_L present or absent"""
    N=2**n; bit=[(np.arange(N)>>v)&1 for v in range(n)]
    def damp(r,v):
        m=1<<v; z=bit[v]; f=np.where(z==1,np.sqrt(1-p),1.0); out=(f[:,None]*r)*f[None,:]; i=np.where(z==0)[0]; out[np.ix_(i,i)]+=p*r[np.ix_(i|m,i|m)]; return out
    def had(r,v):
        m=1<<v; i=np.where(bit[v]==0)[0]; a=r[i]+r[i|m]; b=r[i]-r[i|m]; q=np.empty_like(r); q[i]=a; q[i|m]=b
        a=q[:,i]+q[:,i|m]; b=q[:,i]-q[:,i|m]; w=np.empty_like(r); w[:,i]=a; w[:,i|m]=b; return w/2
    P=[]
    for h in (0,1):
        r=np.zeros((N,N)); r[0,0]=1
        for v in range(n): r=damp(r,v)
        for v in range(n): r=damp(had(r,v),v)
        if h:
            s=np.prod([1-2*bit[v] for v in L],axis=0); r=s[:,None]*r*s[None,:]
        for a,b in edges:
            s=1-2*(bit[a]&bit[b]); r=s[:,None]*r*s[None,:]
            for v in range(n): r=damp(r,v)
        for v in range(n): r=damp(had(r,v),v)
        P.append(np.diag(r).copy())
    return 0.5*np.minimum(P[0],P[1]).sum()
def cont_readout(g,pulse):
    """continuous damping (rate g) during a readout rotation about Y with angle profile pulse(s), s = remaining time in [0,1].
    Returns worst |det E - integral formula| and the smallest eigenvalue of both effects"""
    Y=np.array([[0,-1j],[1j,0]]); sm=np.array([[0,1],[0,0]],complex); n=np.diag([0,1]).astype(complex); K=2000; h=1/K; worst=0; lam=1
    for m in (0,1):
        M=np.zeros((2,2),complex); M[m,m]=1; J=0.0
        def f(s,M):
            H=pulse(s)*Y/2; return 1j*(H@M-M@H)+g*(sm.conj().T@M@sm-(n@M+M@n)/2)
        for k in range(K):
            s=k*h; a=f(s,M); b=f(s+h/2,M+h/2*a); mid=M+h/2*b; c=f(s+h/2,mid); d=f(s+h,M+h*c); N=M+h/6*(a+2*b+2*c+d)
            w=lambda X,s:np.exp(-g*(1-s))*X[0,0].real**2; J+=g*h/6*(w(M,s)+4*w(M+h/2*a,s+h/2)+w(N,s+h)); M=N
        worst=max(worst,abs(np.linalg.det(M).real-J)); lam=min(lam,np.linalg.eigvalsh(M)[0])
        if lam<0: worst=1
    return worst,lam
def main():
    # ---- 1
    ok=check1(); e=lindblad()
    note('master equation, 4 pairs, damping during every gate: loss probability error %.1e, P(v lost, u1 xor u2 wrong) %.1e, P(v lost only) error %.1e, control (partners kept) %.3f'%e)
    pr=[(g,prep_loss(g,om)) for g in (.001,.1,1.,5.) for om in (lambda s:np.pi,lambda s:np.pi**2/2*np.sin(np.pi*s),lambda s:2*np.pi*s)]; okp=all(0<l<1-np.exp(-g) for g,l in pr)
    note('preparation pulse of one step with damping, 3 shapes, 4 rates: loss probability below p in all cases:',okp,'| constant pulse, rate 0.001: loss / rate = %.4f'%(pr[0][1]/.001)); ok&=okp
    claim(1,ok and e[0]<1e-8 and e[1]<1e-12 and e[2]<1e-8 and e[3]>1e-3,'exact law of the kept records on small graphs (integers) and master-equation tests of gates and of the preparation pulse. General statement: written proof (Lemmas 0, 1, 2).')
    # ---- 2
    ok=all([check2(born_circuit(dl),dl,sd,nr) for dl,sd,nr in (([1,2,3],1,60000),([1,3],2,50000),([1,2],3,30000))])
    ok&=check2(one_block([1,2,4,5],0,4),[1,2,4,5],4,150000,None,(1000,0))&check2(one_block([1,2,4,5],1,5),[1,2,4,5],5,150000,None,(1000,0))
    ok&=check2(one_block([1,2,4,8,9],0,4),[1,2,4,8,9],6,20000,None,(1000,1000))
    ok&=check2(late_circuit([1,2,4],True),[1,2,4],7,30000,3000)&check2(late_circuit([1,2,4,5],False),[1,2,4,5],8,30000,3000,(1000,0))
    ok&=check2(one_block([1,2,4,8,9],1,5),[1,2,4,8,9],9,20000,2000,(1000,1000))
    mo=monotone(10,20000); ok&=mo[0] and mo[1] and mo[2]==0 and mo[3]>0 and mo[4]>0
    note('rule (G2) is monotone: 20000 random nested pairs of loss sets at distance 9, larger set accepted and smaller set rejected:',mo[2],'| smaller accepted, larger rejected:',mo[3],'| same decision (accepted, decodable) on the four and the five losses of the control:',mo[1])
    note('negative control, rule with the shortest path distance: rejects four losses, accepts them with a fifth one:',mo[0],'| violations in the same random pairs:',mo[4])
    ok&=check2(one_block([1,2,4,8,16,17],0,4),[1,2,4,8,16,17],11,1500,500,(500,500),(0,1,8,15,16))
    sr=set_rule_control(); ok&=sr; note('negative control, distance measured from the set of touching losses instead of each loss: accepts an undecodable pattern that rule (G2) rejects:',sr)
    k=all(line_kills(d) for d in (2,3,4,5)); note('negative control, d losses on a line destroy the memory and any d-1 of them do not:',k)
    pi=np.pi; sem=True
    for dl in ([1,2,3],[1,3],[1,2,4]):
        for ph in ((pi/4,0,pi/2),(0,pi/4,pi/4),(.3,1.1,2.),(pi/2,pi/4,0)):
            er,nz=semantics(dl,dict(zip('ABD',ph))); sem&=er<1e-9
    bad=semantics([1,2,3],dict(zip('ABD',(.3,1.1,2.))))[1]
    note('all 7 correlators of the decoded outcomes equal those of the logical circuit (12 circuits with phases):',sem,' nonzero correlators in the generic case:',bad); ok&=sem and bad>0
    claim(2,ok and k,'checks, representatives and decodability after rules (G1), (G2), monotonicity of (G2), on explicit growth circuits: three blocks with 4 logical CNOTs to distance 4, two blocks with 2 logical CNOTs at distance 5, one block at distances 5, 9 and 17, logical meaning to distance 4 (exact F2 algebra). All distances: written proof (Lemmas 3 to 7).')
    # ---- 3
    ok=True
    for d in (4,5):
        m=counts(Circ({'A':dict(tau=0,t0=0,t1=8,d=d)},[])); g=counts(Circ({'A':dict(tau=0,t0=0,t1=8,d=d),'B':dict(tau=1,t0=0,t1=8,d=d)},[(t,'A','B') if t%2==0 else (t,'B','A') for t in range(1,8)]))
        for x in m: ok&=(x['all'],x['d'],x['a'],x['up'],x['dn'],x['J'],x['num'],x['w10'],x['w11'],x['k10'],x['k11'],x['upw'],x['mid'])==(42,28,14,9,9,4,18,392,420,168,180,82,228)
        for x in g: ok&=(x['all'],x['d'],x['a'],x['J'],x['num'],x['w11'],x['k11'])==(82,64,18,6,23,848,232)
        note('d =',d,'memory',m[0],'| CNOT on every layer',{q:g[0][q] for q in ('all','d','a','J','num','w11','k11')})
    pu,pm=F(1,848),F(1,392); ok&=pu>F(1179,10**6) and pm>F(2551,10**6) and F(1,82)>F(1219,10**5) and F(1,42)>F(238,10**4)
    note('p* (universal) >= 1/848 > 0.1179 percent per step, p* (memory) >= 1/392 > 0.2551 percent per step, q* >= 1/82 > 1.219 percent, 1/42 > 2.38 percent')
    bad=counts(Circ({'A':dict(tau=0,t0=0,t1=8,d=4)},[]))[0]['all']<=41; ok&=not bad
    claim(3,ok,'exit counts 42 and 82 and the threshold values. That the counts bound every distance and that mu < 1 suffices: written proof (Lemma 8, Theorem A).')
    # ---- 4
    def acc_bound(p):      # 1 - sum of the union bounds over all stages. Stage s>=4 is bounded by a geometric series
        N=lambda s:792*4**s*p; mu=420*p; ka=180*p; r=N(0)+N(1)
        for s in range(2,12): r+=2*N(s)*4*ka*mu**(2**(s-1)-2)
        return 1-r-2*N(12)*4*ka*mu**(2**11-2)*2
    worst=0
    for dl in ([1,2,4],[1,2,4,8]):
        c=Circ({'A':born(0,0,dl,2*len(dl)+4)},[]); cl=[Cls(c,k) for k in 'PV']
        for s,(a,b,ds) in enumerate(windows(c,'A')):
            n=sum(1 for v in range(len(c.names)) if any(a<=c.names[w][4]<=b for C in cl for w in bits(C.E[v]))); note('growth',dl,'stage',s,'losses that touch the window:',n,'<=',72*4**s); ok4=n<=72*4**s; worst|=not ok4
    a5,a4=acc_bound(F(1,10**5)),acc_bound(F(1,10**4)); note('acceptance probability of a birth: p=1e-5: >= 0.958 (value %.5f), p=1e-4: >= 0.420 (value %.5f), for every distance'%(float(a5),float(a4)))
    U=lambda p,d:2*11*p*6*232*p*(848*p)**(d-2)      # failure bound of Theorem B per pair used
    for p,d,w in ((F(1,10**4),15,F(1,10**16)),(F(1,10**5),9,F(1,10**19))):
        oku=U(p,d)<=w; worst|=not oku; note('universal circuit, p = %g, d = %d: failure bound per pair used <= %g (value %.3e), bare birth floor p/4 = %g'%(float(p),d,float(w),float(U(p,d)),float(p/4)))
    S=np.diag([1,1j]); H=np.array([[1,1],[1,-1]])/2**.5; T=np.diag([1,np.exp(1j*np.pi/4)]); par=lambda U,V:abs(abs(np.trace(U.conj().T@V))-2)<1e-12
    ga=par(H,S@(H@S@H)@S)
    for U in (S,T):
        k0=np.diag([1/2**.5,U[1,1]/2**.5]); k1=np.diag([U[1,1]/2**.5,1/2**.5]); ga&=par(k0*2**.5,U) and par(k1*2**.5,U.conj().T)
    ga&=par(S.conj().T,np.diag([1,-1])@S) and par(T.conj().T@S,T); note('gadget identities H ~ S.sqrtX.S, S+ ~ Z.S, T ~ S.T+ :',ga)
    claim(4,ga and not worst and a5>=F(958,1000) and a4>=F(420,1000) and acc_bound(F(1,1000))<0,'birth acceptance bounds (rational), window counts, gadget identities. Exactness after acceptance: written proof (Lemma 7, Theorem B).')
    # ---- 5
    ok=True
    for r in (F(4,5),F(3,5),F(12,13),F(99,101)):      # r = sqrt(1-p) rational
        p=1-r*r; eta=(1-r)/2; A=lambda M:[[M[0][0],r*M[0][1]],[r*M[1][0],(1-p)*M[1][1]+p*M[0][0]]]; Hd=lambda M:[[(M[0][0]+M[0][1]+M[1][0]+M[1][1])/2,(M[0][0]-M[0][1]+M[1][0]-M[1][1])/2],[(M[0][0]+M[0][1]-M[1][0]-M[1][1])/2,(M[0][0]-M[0][1]-M[1][0]+M[1][1])/2]]
        for o in (0,1):
            R=[[F(1-o),F(0)],[F(0),F(o)]]; F0=R
            for after in range(1,4):       # number of damping steps after the Hadamard gate. The schedule has 2: after the gate and in the measurement step
                F0=A(F0); Ep=Hd(F0); E=A(Ep); W=[[Ep[0][0],(1-2*eta)*Ep[0][1]],[(1-2*eta)*Ep[1][0],Ep[1][1]]]; ok&=E==W
                q=(1-p)**after/2; ok&=Ep==([[q,-q],[-q,q]] if o==1 else [[1-q,q],[q,1-q]])
        ok&=4*eta*(1-eta)==p and eta>p/4
    note('readout after the last CZ = Z flip with probability eta, then a readout without this flip, for 1, 2 and 3 damping steps after the Hadamard gate (exact):',ok)
    rng=random.Random(5); mn=9
    for _ in range(14):
        n=5; ed=[e for e in itertools.combinations(range(n),2) if rng.random()<.45]; w=rng.choice([1,2,3,4]); L=rng.sample(range(n),w); p=rng.choice([.02,.1,.3]); b=bare_bayes(n,ed,L,p,rng); lo=float(B_low(w,F((1-(1-p)**.5)/2))); mn=min(mn,b/lo); ok&=b>=lo*(1-1e-9)
    note('random bare graph circuits, exact Bayes error / lower bound, smallest ratio %.3f'%mn)
    for g in (0.3,0.01):
        for nm,pu in (('constant',lambda s:np.pi/2),('sine',lambda s:np.pi**2/4*np.sin(np.pi*s))):
            w,l=cont_readout(g,pu); ok&=w<1e-5*max(g,.1) and l>0; note('continuous readout, rate',g,nm,'pulse: determinant formula error %.1e, smallest eigenvalue of an effect %.5f'%(w,l))
    ctrl=float(B_low(3,F(1,10)))>B_low(5,F(1,10)); ok&=ctrl
    claim(5,ok,'discrete model: bare-qubit readout identity (exact) and lower bound tested on random circuits. Continuous model: determinant formula tested for two pulses. General statement: written proof (Theorem C).')
    # ---- 6
    def dr(p,d,TL): # upper bound for the dual-rail memory with TL layers
        lam=1/(164*p); mu=82*p*lam+228*p+82*p/lam; assert mu<1
        return 18*d*TL*p*4*168*p*(mu/lam)**(d-2)/(1-mu)
    ok=True; TL=1001
    rows=[]
    for k in (6,8,10,12,16):
        for le in (15,30,60):
            p=F(1,10**k); eps=F(1,10**le); d=2
            while dr(p,d,TL)>eps: d+=1
            b=1
            while B_low(b,p/4)>eps: b+=1
            pairs=lambda d:d*d+(d-1)**2+d*(d-1); ratio=F(pairs(b),2*pairs(d)); rows.append((k,le,d,b,ratio)); ok&=dr(p,d,TL)<=eps<B_low(b-1,p/4)
    for r in rows: note('p=1e-%d target 1e-%d: dual rail distance %d suffices, bare distance %d is necessary, qubits bare/dual >= %.2f'%(r[0],r[1],r[2],r[3],int(r[4]*100)/100))
    # slope of the distance in log(1/eps) at fixed p: ratio bare/dual of qubits tends to at least R(p) = 2 (ln(1/b)/ln(1/p))^2, b = 82p(1+456p+26896p^2)
    import math
    R=lambda p:2*(math.log(1/(82*p*(1+456*p+26896*p*p)))/math.log(1/p))**2
    for p,w in ((1e-6,0.927),(2e-7,1.02),(1e-8,1.157),(1e-10,1.307),(1e-15,1.522),(1e-30,1.752)):
        ok&=R(p)>w; note('limit of the qubit ratio for target -> 0 at p = %g: >= %.3f'%(p,w))
    claim(6,ok and max(r[4] for r in rows)>1,'discrete model: certified distances for a memory of 1001 layers (rational arithmetic) and values of R(p). Limit 2 of the qubit ratio: written proof (Theorem D).')
    good=all(RES[k] for k in range(1,7)); print('ALL CLAIMS PASS' if good else 'SOME CLAIM FAILED'); return 0 if good else 1
if __name__=='__main__': sys.exit(main())
