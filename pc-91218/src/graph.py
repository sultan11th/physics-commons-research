"""Graph version. Edge i->j = <v_i|v_j>. Amplitudes, charge vector c:
 type 1: v_k prod<i|j>          (sum c = +1)
 type 2: eps_{c mu nu} conj(v_k)^nu prod<i|j>  (sum c = -1)
F monomial: 5x5 matrix, index 0 = open; N[i][0]=1: ket v_i ... we store ket index a, bra index b (0,0 = identity) and 4x4 edges."""
import sys,os;os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np, itertools, math, time, pickle, functools
from fractions import Fraction as Fr
import multiprocessing as mp
# F-monomial key: (a,b,E) a=ket site or -1, b=bra site or -1, E tuple of 16 ints (row i -> col j), zero diagonal
def amps(typ,c,maxdeg,maxE):
    """all graphs with charge vector c, per-site degree p+q<=maxdeg, at most maxE edges"""
    out=[]
    pairs=[(i,j) for i in range(4) for j in range(4) if i!=j]
    for k in range(4):
        p0=[0]*4;q0=[0]*4
        (p0 if typ==1 else q0)[k]+=1
        def rec(t,p,q,E,left):
            if t==12:
                if all(p[i]-q[i]==c[i] for i in range(4)): out.append((k,tuple(E)))
                return
            i,j=pairs[t];m=min(left,maxdeg[i]-p[i]-q[i],maxdeg[j]-p[j]-q[j])
            for x in range(m+1):
                q[i]+=x;p[j]+=x;E[4*i+j]=x;rec(t+1,p,q,E,left-x);q[i]-=x;p[j]-=x;E[4*i+j]=0
        if p0[k]+q0[k]<=maxdeg[k]: rec(0,p0,q0,[0]*16,maxE)
    return out
TR=list(itertools.combinations(range(4),3))
# label (a,b,bras): slots of eps = [c if a==-1] + [m if b==-1] + bras ; a = ket on index c or -1, b = ket on index mu or -1
def amps3(c,maxdeg,maxE):
    out=[]
    for a in range(-1,4):
        for b in range(-1,4):
            nb=1+(a>=0)+(b>=0)
            for tr in itertools.combinations(range(4),nb):
                p=[0]*4;q=[0]*4
                if a>=0: p[a]+=1
                if b>=0: p[b]+=1
                for j in tr: q[j]+=1
                rest=[c[i]-p[i]+q[i] for i in range(4)];md=[maxdeg[i]-p[i]-q[i] for i in range(4)]
                if min(md)<0: continue
                for E in edges(tuple(rest),tuple(md),maxE-nb+1): out.append(((a,b,tr),E))
    return out
@functools.lru_cache(None)
def edges(c,maxdeg,maxE):
    pairs=[(i,j) for i in range(4) for j in range(4) if i!=j];out=[]
    def rec(t,p,q,E,left):
        if t==12:
            if all(p[i]-q[i]==c[i] for i in range(4)): out.append(tuple(E))
            return
        i,j=pairs[t];m=min(left,maxdeg[i]-p[i]-q[i],maxdeg[j]-p[j]-q[j])
        for x in range(m+1):
            q[i]+=x;p[j]+=x;E[4*i+j]=x;rec(t+1,p,q,E,left-x);q[i]-=x;p[j]-=x;E[4*i+j]=0
    rec(0,[0]*4,[0]*4,[0]*16,maxE);return out
def psgn(p):
    s=1
    for i in range(len(p)):
        for j in range(i): s*=-1 if p[j]>p[i] else 1
    return s
P3=[(p,psgn(p)) for p in itertools.permutations(range(3))]
def addE(S,i,j):
    if i!=j: S[4*i+j]+=1
def prod3(g,h):
    """A_g A_h^dag summed over mu"""
    (a,b,tr),E=g;(a2,b2,tr2),F=h;S=[E[4*i+j]+F[4*j+i] for i in range(4) for j in range(4)]
    X=(['c'] if a<0 else [])+(['m'] if b<0 else [])+list(tr);Y=(['c'] if a2<0 else [])+(['m'] if b2<0 else [])+list(tr2);d={}
    for p,sg in P3:
        T=list(S);co=sg;W=[(X[i],Y[p[i]]) for i in range(3)];K,B=a,a2;out=[]
        mx=[w for w in W if w[0]=='m'];my=[w for w in W if w[1]=='m']
        if ('m','m') in W: co*=3
        out=[w for w in W if 'm' not in w]
        if ('m','m') not in W:
            if mx and my: out.append((my[0][0],mx[0][1]))
            elif mx: out.append((b2,mx[0][1]))
            elif my: out.append((my[0][0],b))
        if b>=0 and b2>=0: addE(T,b2,b)
        for l,r in out:
            if l=='c' and r=='c': K=B=-1
            elif l=='c': K=r
            elif r=='c': B=l
            else: addE(T,l,r)
        key=(K,B,tuple(T));d[key]=d.get(key,0)+co
    return [(c,k) for k,c in d.items() if c]
def aperm3(g,s):
    """returns sign, graph"""
    (a,b,tr),E=g;F=aperm((0,E),s)[1];t=[s[j] for j in tr];return psgn(t),((s[a] if a>=0 else -1,s[b] if b>=0 else -1,tuple(sorted(t))),F)
EPS=np.zeros((3,3,3))
for _p in itertools.permutations(range(3)): EPS[_p]=psgn(_p)
def aeval3(gs,V):
    G=np.einsum('sai,saj->sij',V.conj(),V);out=[]
    dt={tr:np.linalg.det(V[:,:,list(tr)]).conj() for tr in TR}
    for k,E in gs:
        c=np.ones(len(V),complex)
        for i in range(4):
            for j in range(4):
                if E[4*i+j]: c=c*G[:,i,j]**E[4*i+j]
        a,b,tr=k;w=[V[:,:,j].conj() for j in tr]
        if a<0 and b<0: M=np.einsum('abc,sc->sab',EPS,w[0])
        elif a<0: M=np.einsum('axy,sx,sy,sb->sab',EPS,w[0],w[1],V[:,:,b])
        elif b<0: M=np.einsum('bxy,sx,sy,sa->sab',EPS,w[0],w[1],V[:,:,a])
        else: M=np.einsum('sa,sb,s->sab',V[:,:,a],V[:,:,b],dt[tr])
        out.append(M*c[:,None,None])
    X=np.array(out).reshape(len(gs),-1);return np.concatenate([X.real,X.imag],1)
def aperm(g,s): # relabel i->s[i]
    k,E=g;F=[0]*16
    for i in range(4):
        for j in range(4): F[4*s[i]+s[j]]=E[4*i+j]
    return (s[k],tuple(F))
def aeval(typ,gs,V):
    G=np.einsum('sai,saj->sij',V.conj(),V);out=[]
    eps=np.zeros((3,3,3))
    for p in itertools.permutations(range(3)): eps[p]=np.linalg.det(np.eye(3)[list(p)])
    for k,E in gs:
        c=np.ones(len(V),complex)
        for i in range(4):
            for j in range(4):
                if E[4*i+j]: c=c*G[:,i,j]**E[4*i+j]
        out.append((V[:,:,k] if typ==1 else np.einsum('abc,sc->sab',eps,V[:,:,k].conj()))*c.reshape((-1,)+(1,)*(1 if typ==1 else 2)))
    X=np.array(out).reshape(len(gs),-1);return np.concatenate([X.real,X.imag],1)
def prod(typ,g,h):
    """A_g A_h^dag as list of (coef,key)"""
    k,E=g;l,F=h;S=[E[4*i+j]+F[4*j+i] for i in range(4) for j in range(4)]
    if typ==1: return [(1,(k,l,tuple(S)))]
    # delta <k|l> - |l><k|
    S2=list(S)
    if k!=l: S2[4*k+l]+=1
    return [(1,(-1,-1,tuple(S2))),(-1,(l,k,tuple(S)))]
@functools.lru_cache(None)
def xn(n):
    t=Fr(0)
    for k in range(n):
        for p in itertools.permutations(range(n)):
            cyc=0;seen=set();ok=False
            for s in range(n):
                if s in seen: continue
                o=[s];seen.add(s);x=p[s]
                while x!=s: o.append(x);seen.add(x);x=p[x]
                if k in o: ok=0 in o
                else: cyc+=1
            if ok: t+=3**cyc
    return t/(n*math.factorial(n))
def legs(key,y):
    """in-legs (sources) and out-legs (targets) of node y; open legs coded -1. ket a: v_a ~ edge open->a?  |v_a> is a ket at a: in-leg from open; bra: out-leg to open"""
    a,b,E=key;I=[];O=[]
    for i in range(4):
        I+=[i]*E[4*i+y];O+=[i]*E[4*y+i]
    if a==y: I.append(-1)
    if b==y: O.append(-1)
    return I,O
def rebuild(key,y,rest,keep):
    """remove node y completely, add merged edges rest [(u,w)] and kept leg pair keep=(u,w) through y or None"""
    a,b,E=key;S=list(E)
    for i in range(4): S[4*i+y]=0;S[4*y+i]=0
    if a==y: a=None
    if b==y: b=None
    for u,w in rest:       # <u|v_y><v_y|w> with Q_y->1 : <u|w>
        if u==-1 and w==-1: a=b=-1
        elif u==-1: a=w      # ket: |v_y><v_y|w> -> |w>
        elif w==-1: b=u
        elif u!=w: S[4*u+w]+=1
    if keep:
        u,w=keep
        if u==-1: a=y
        else: S[4*u+y]+=1
        if w==-1: b=y
        else: S[4*y+w]+=1
    return (a,b,tuple(S))
@functools.lru_cache(None)
def adj(key,y):
    """adjoint component in Q_y as tuple of (coef,key)"""
    I,O=legs(key,y);n=len(I);assert n==len(O)
    if n==0: return ()
    d={};w=1/(xn(n)*n*math.factorial(n))
    for p in itertools.permutations(range(n)):
        for k in range(n):
            rest=[(I[a],O[p[a]]) for a in range(n) if a!=k]
            m=rebuild(key,y,rest,(I[k],O[p[k]]));d[m]=d.get(m,0)+w
            m=rebuild(key,y,rest+[(I[k],O[p[k]])],None);d[m]=d.get(m,0)-w/3
    return tuple((c,k) for k,c in d.items() if c)
def noadj(d,y):
    out=dict(d)
    for k,c in d.items():
        for c2,k2 in adj(k,y): out[k2]=out.get(k2,0)-c*c2
    return {k:c for k,c in out.items() if c}
def kperm(key,s):
    a,b,E=key;F=[0]*16
    for i in range(4):
        for j in range(4): F[4*s[i]+s[j]]=E[4*i+j]
    return (s[a] if a>=0 else -1,s[b] if b>=0 else -1,tuple(F))
def kherm(key):
    a,b,E=key;return (b,a,tuple(E[4*j+i] for i in range(4) for j in range(4)))
S4=list(itertools.permutations(range(4)));S3=[s for s in S4 if s[0]==0]
def canon(key,ps): 
    h=kherm(key);return min(min(kperm(key,s) for s in ps),min(kperm(h,s) for s in ps))
def keval(d,V,pw):
    """hermitian part of evaluation of dict"""
    S=len(V);out=np.zeros((S,3,3),complex);I=np.eye(3)
    for (a,b,E),c in d.items():
        x=np.full(S,float(c),complex)
        for i in range(4):
            for j in range(4):
                if E[4*i+j]: x=x*pw[E[4*i+j]][:,i,j]
        out+=x[:,None,None]*I if a<0 else np.einsum('s,sa,sb->sab',x,V[:,:,a],V[:,:,b].conj())
    out=(out+out.conj().transpose(0,2,1))/2;return np.concatenate([out.real.ravel(),out.imag.ravel()])
def samples(S,rng):
    V=rng.normal(size=(S,3,4))+1j*rng.normal(size=(S,3,4));return V/np.linalg.norm(V,axis=1,keepdims=True)
