# exact values y* of the 20 basis invariants at Psi_-, over Q(sqrt42); plus float evaluation at order-2 states
import sys; sys.path.insert(0,sys.argv[1])
import pickle,numpy as np
from math import comb
from fractions import Fraction as Fr
from scipy.optimize import least_squares
class Q:
    __slots__='a','b'
    def __init__(s,a,b=0): s.a=Fr(a);s.b=Fr(b)
    def __add__(s,o): o=o if isinstance(o,Q) else Q(o); return Q(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return Q(-s.a,-s.b)
    def __sub__(s,o): return s+(-o if isinstance(o,Q) else Q(-o))
    def __mul__(s,o):
        if not isinstance(o,Q): return Q(s.a*o,s.b*o)
        return Q(s.a*o.a+42*s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def inv(s): d=s.a**2-42*s.b**2; return Q(s.a/d,-s.b/d)
    def __bool__(s): return bool(s.a or s.b)
    def __float__(s): return float(s.a)+float(s.b)*42**.5
    def __repr__(s): return f'({s.a}+{s.b}r)'
def tv(F,G,r):
    m,k=len(F)-1,len(G)-1; M=m-r;K=k-r; out=[0*F[0]]*(M+K+1)
    for s in range(r+1):
        c=(-1)**s*comb(r,s)
        for i in range(M+1):
            if F[i+s]==0: continue
            ai=F[i+s]*(c*comb(M,i))
            for q in range(K+1): out[i+q]=out[i+q]+ai*G[q+r-s]*comb(K,q)
    return [v*(Fr(1,comb(M+K,i)) if isinstance(v,Q) else 1/comb(M+K,i)) for i,v in enumerate(out)]
QO={0:18,2:14,4:10,6:6,8:2}
def basisvals(f,g,D):
    N=tv(f,g,9)[0]; T3=tv(f,g,6); N2=N*N; v=[N2*N2,-tv(T3,T3,6)[0]*N2]; qf={a:tv(f,f,a) for a in QO}; qg={a:tv(g,g,a) for a in QO}; ca={}
    for (k,q) in D['basis'][2:]:
        J,s=k; L=D['B22'][k]; pr=[(i,j) for i in range(len(L)) for j in range(i,len(L))][q]
        def H(i):
            if (k,i) not in ca:
                a,b=L[i]; r=(QO[a]+QO[b]-J)//2; x=tv(qf[a],qg[b],r); y=tv(qf[b],qg[a],r); sg=(-1)**r*(1 if s=='S' else -1); ca[k,i]=[u+v*sg for u,v in zip(x,y)]
            return ca[k,i]
        v.append(tv(H(pr[0]),H(pr[1]),J)[0]*(1 if s=='S' else -1))
    return v
def star(f,cj=lambda z:z): return [cj(f[9-k])*(-1)**k for k in range(10)]
if __name__=='__main__':
    D=pickle.load(open(sys.argv[1]+'/quot.pkl','rb'))
    f=[Q(0)]*10; f[0]=f[9]=Q(1); f[3]=f[6]=Q(0,Fr(-1,42)); g=star(f)
    T=[tv(f,g,9-L) for L in (1,2,3)]; print('T1,T2 zero',not any(x for t in T[:2] for x in t),'T3',T[2],'N',tv(f,g,9))
    ys=basisvals(f,g,D); n4=ys[0].inv(); ys=[y*n4 for y in ys]; print('y*',ys[:6],[float(y) for y in ys[:4]])
    rng=np.random.default_rng(3); Y=[]
    w=np.sqrt([comb(9,k) for k in range(10)])
    def F(x):
        p=(x[:10]+1j*x[10:]); f=list(p/w); g=star(f,np.conj); v=np.array(tv(f,g,8)+tv(f,g,7)); return np.concatenate([v.real,v.imag,[np.linalg.norm(p)-1]])
    for _ in range(40):
        q=least_squares(F,rng.normal(size=20),xtol=1e-15,ftol=1e-15,gtol=1e-15); 
        if q.cost<1e-24:
            f=list((q.x[:10]+1j*q.x[10:])/w); y=np.array(basisvals(f,star(f,np.conj),D)); Y.append((y/y[0]).real)
    print('order-2 samples',len(Y),'T3 min',min(y[1] for y in Y))
    pickle.dump(([(y.a,y.b) for y in ys],np.array(Y)),open(sys.argv[1]+'/star.pkl','wb'))
