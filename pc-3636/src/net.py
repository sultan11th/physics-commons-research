# mod p prototype: ABF Lax in algebraic form on Tate curve with 10-torsion point
import random,sys,json,itertools
sys.path.insert(0,'scripts')
from gll import p,sq,D,Lc
iv=lambda a:pow(a%p,-1,p)
def bc(d):
    q=(d-(d-1)**2)%p; c=(2*d**3-3*d*d+d)*iv(q)%p; return c*d*d*iv(q)%p,c
def add(P,Q,b,c):
    if P is None: return Q
    if Q is None: return P
    a1,a2,a3=1-c,-b,-b
    x1,y1=P;x2,y2=Q
    if (x1-x2)%p==0:
        if (y1+y2+a1*x2+a3)%p==0: return None
        l=(3*x1*x1+2*a2*x1-a1*y1)*iv(2*y1+a1*x1+a3)
    else: l=(y2-y1)*iv(x2-x1)
    x=(l*l+a1*l-a2-x1-x2)%p; y=(l*(x1-x)-y1-a1*x-a3)%p; return x,y
def neg(P,b,c): return None if P is None else (P[0],(-P[1]-(1-c)*P[0]+b)%p)
def net(d,Q):
    b,c=bc(d); O=(0,0); mP=neg(O,b,c)
    m=[None]
    for i in range(12): m.append(add(m[-1],O,b,c))
    assert m[10] is None and m[5] is not None and m[2] is not None
    W={0:0,1:1,2:b}
    for j in range(2,9): W[j+1]=-W[j]**2*m[j][0]*iv(W[j-1])%p
    W[11]=None
    h={0:1,1:1}; R=add(Q,mP,b,c)
    for j in range(1,13): h[j+1]=-h[j]**2*R[0]*iv(h[j-1])%p; R=add(R,mP,b,c)
    R=Q
    for j in range(0,-13,-1): h[j-1]=-h[j]**2*R[0]*iv(h[j+1])%p; R=add(R,O,b,c)
    A=h[10]; B=h[11]*iv(h[1]*A)%p
    for k in range(-12,3): assert (h[k+10]-h[k]*A*pow(B,k,p))%p==0,k
    for k in range(1,10): assert (pow(B,k-5,p)*W[10-k]-W[k])%p==0,('W',k)
    return h,W,A,B
class G: # graded element v * b^i c^j r^l (r^2=c2 c4 in terms of net)
    ctx=None
    def __init__(s,v,i=0,j=0): 
        A,B=G.ctx
        while i>=10: i-=10; v=v*-pow(B,5,p)*iv(A)
        while i<0: i+=10; v=v*-A*iv(pow(B,5,p))
        while j>=20: j-=20; v=v*iv(B)
        while j<0: j+=20; v=v*B
        s.v=v%p;s.i=i;s.j=j
        if s.v==0: s.i=s.j=0
    def __mul__(s,o): 
        if not isinstance(o,G): o=G(o)
        return G(s.v*o.v,s.i+o.i,s.j+o.j)
    __rmul__=__mul__
    def inv(s): return G(iv(s.v),-s.i,-s.j)
    def __truediv__(s,o): return s*(o if isinstance(o,G) else G(o)).inv()
    def __add__(s,o):
        if not isinstance(o,G): o=G(o)
        if s.v==0: return o
        if o.v==0: return s
        assert (s.i,s.j)==(o.i,o.j),('grade',s.i,s.j,o.i,o.j)
        return G(s.v+o.v,s.i,s.j)
    __radd__=__add__
    def __neg__(s): return G(-s.v,s.i,s.j)
    def __sub__(s,o): return s+(-(o if isinstance(o,G) else G(o)))
    def __rsub__(s,o): return (-s)+o
    def __repr__(s): return 'G(%d,b%d,c%d)'%(s.v,s.i,s.j)
if __name__=='__main__':
    d=random.randrange(p); b,c=bc(d)
    while 1:
        X=random.randrange(p); a1,a3=1-c,-b; f=(a1*X+a3)**2+4*(X**3-b*X*X); r=sq(f%p)
        if r: break
    Q=(X,(-(a1*X+a3)+r)*iv(2)%p); h,W,A,B=net(d,Q); print('net ok; B',B, 'B/(W2W4) square?',sq(B*iv(W[2]*W[4])%p))
