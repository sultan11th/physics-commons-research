"""Numerical search: is the transfer matrix of row 7 a product of Temperley-Lieb face operators 1+f_i e_i with a step of one site?
The search looks for real f_1..f_k such that the transfer matrix of the product commutes with H on a ring of 7 sites.
Operators that commute with every translation invariant, reflection symmetric test operator are dropped as trivial.
A one-parameter family shows up as many distinct invariants. Isolated operators show up as repeated invariants.
Usage: python3 -I row7_composite_search.py ROW FACES SECONDS_PER_WORD PROCESSES. ROW is 6 (control, z^2=1/phi) or 7.
This is a search with random starts, not a proof. The checker does not use it."""
import time
from concurrent.futures import ProcessPoolExecutor
import numpy as np, itertools, sys
phi=(1+5**.5)/2; ph=phi; lam=np.pi/5
def strings(n): return [s for s in itertools.product((0,1),repeat=n) if all(not(a and b) for a,b in zip(s,s[1:]))]
S5=strings(5); I5={s:i for i,s in enumerate(S5)}
def TLn(i,S,I):
    M=np.zeros((len(S),)*2); w=lambda x: ph**-.5 if x else 1.
    for s in S:
        if s[i-1]!=s[i+1]: continue
        if s[i-1]: M[I[s],I[s]]=ph
        else:
            for b in (0,1):
                r=list(s); r[i]=b; M[I[tuple(r)],I[s]]=w(b)*w(s[i])
    return M
e=[None]+[TLn(i,S5,I5) for i in (1,2,3)]
X=lambda i,u: np.sin(lam-u)*np.eye(len(S5))+np.sin(u)*e[i]
def ring(N): 
    return [s for s in strings(N) if not(s[0] and s[-1])]
def ham(N,g):
    S=ring(N); I={s:i for i,s in enumerate(S)}; H=np.zeros((len(S),)*2); G=lambda k:g.get(k,0)
    for s in S:
        n=lambda j:s[j%N]
        for j in range(N):
            H[I[s],I[s]]+=G('a')*n(j)+G('b')*n(j)*n(j+2)+2*G('c')*n(j)*n(j+3)+G('d')*n(j)*n(j+4)+G('e')*n(j)*n(j+2)*n(j+4)
            def mv(sites,vals,amp):
                r=list(s)
                for q,v in zip(sites,vals): r[q%N]=v
                r=tuple(r)
                if r in I and amp: H[I[r],I[s]]+=amp
            mv([j],[1-n(j)],G('x')+G('y')*(n(j-2)+n(j+2))+G('z')*(n(j-3)+n(j+3))+G('w')*n(j-2)*n(j+2))
            if n(j)!=n(j+1): mv([j,j+1],[n(j+1),n(j)],2*G('t')+G('u')*(n(j-2)+n(j+3)))
            p=(n(j),n(j+1),n(j+2))
            for A,B,k in (((1,0,0),(0,0,1),'r'),((0,0,0),(1,0,1),'s'),((0,1,0),(1,0,1),'v')):
                if p==A: mv([j,j+1,j+2],B,G(k))
                if p==B: mv([j,j+1,j+2],A,G(k))
    return H,S,I
def wsum(M,N):
    S=ring(N); I={s:i for i,s in enumerate(S)}; H=np.zeros((len(S),)*2,dtype=M.dtype)
    for s in S:
        for j in range(N):
            q=tuple(s[(j+k)%N] for k in range(5)); 
            for r in S5:
                v=M[I5[r],I5[q]]
                if abs(v)>1e-13:
                    t=list(s)
                    for k in range(5): t[(j+k)%N]=r[k]
                    H[I[tuple(t)],I[s]]+=v
    return H
def row7(sg):
    y=-phi; t=sg*.5*phi**-.5; return dict(v=1,y=y,t=t,x=-1-y,w=1-y,s=2*t*y,a=2*t*y+4*t,b=-2*t*y,e=-2*t*y,d=4*t*y-2*t)
from scipy.optimize import least_squares
S4=strings(4); I4={s:i for i,s in enumerate(S4)}
def tm(L,N):
    M=np.zeros((2,2,8,8),dtype=complex)
    for P in S5:
        for Q in S5: M[P[0],Q[4],I4[Q[:4]],I4[P[1:]]]=L[I5[P],I5[Q]]
    S=np.array(ring(N)); A=M[S[:,None,0],S[None,:,0]]
    for k in range(1,N): A=A@M[S[:,None,k],S[None,:,k]]
    return np.trace(A,axis1=2,axis2=3)
def window(W,f):
    A=np.eye(13)
    for i,g in zip(W,f): A=A@(np.eye(13)+g*e[i])
    return A
def row6(z):
    y=-2*z; x=4/y-y; return dict(t=1,y=y,x=x,a=-x*x/2-8*y/x,b=-2+(20*y-y**3)/(2*x),c=2*y/x)
N=7
def target(row,gauge):
    H=ham(N,row6(phi**-.5) if row==6 else row7(1))[0]; s=np.array([(-1.)**sum(q) for q in ring(N)])
    if gauge: H=s[:,None]*H*s[None]
    return H/np.linalg.norm(H)*6
Z=ham(N,dict(a=.3,b=.7,x=1,t=.2,r=.4))[0]/10
def job(a):
    row,gauge,W,tmax=a; H=target(row,gauge); rng=np.random.default_rng(1); out=[]; t0=time.time(); tr=0
    def g(x):
        T=tm(window(W,x),N); T=T/np.linalg.norm(T); return (H@T-T@H).real.ravel()
    while time.time()-t0<tmax:
        tr+=1; r=least_squares(g,rng.normal(0,1.5,len(W)),max_nfev=50)
        if r.cost<1e-20:
            T=tm(window(W,r.x),N); T/=np.linalg.norm(T); s=np.linalg.svd(T,compute_uv=False); c=np.linalg.norm(Z@T-T@Z)
            if c>1e-5: out.append((round(float(s[-1]/s[0]),4),round(float(c),4)))
    return gauge,W,tr,out
if __name__=='__main__':
    row,n,T,p=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
    Ws=[w for w in itertools.product((1,2,3),repeat=n) if all(a!=b for a,b in zip(w,w[1:])) and not any(a==3 and b==1 for a,b in zip(w,w[1:])) and set(w)=={1,2,3}]
    print('row',row,'faces',n,'words',len(Ws)); al=set()
    with ProcessPoolExecutor(p) as ex:
        for g,W,tr,o in ex.map(job,[(row,g,w,T) for w in Ws for g in (1,0)]):
            al|={(g,)+x for x in o}; print('sign gauge',g,'word',W,'starts',tr,'nontrivial solutions',len(o),'distinct',len(set(o)))
    print('distinct nontrivial operators over all words (gauge, singular value ratio, test commutator):',len(al),sorted(al)[:6])
