# exact LPA: Litim regulator, any light p=1+mL, heavy P=1+mH. returns loop parts as polynomials (sympy) for x,y,s monomials
import sympy as sp
u,v,w,e,iL,iH=sp.symbols('u v w e iL iH')
q4=sp.symbols('q h c s'); q6=sp.symbols('t h1 h2 d s1 s2')
def lpa():
    F=sp.symbols('f0:8'); L=F[:4];H=F[4:]
    x=sum(a*a for a in L)/2;y=sum(a*a for a in H)/2;z=sum(a*b for a,b in zip(L,H))
    m4=[x*x,x*y,y*y,z*z]; m6=[x**3,x*x*y,x*y*y,y**3,z*z*x,z*z*y]
    bg=dict(zip(F,[u,0,0,0,v,w,0,0]))
    def hs(ms,cs):
        V=sp.expand(sum(a*b for a,b in zip(ms,cs)))
        return sp.Matrix(8,8,lambda i,j:sp.expand(sp.diff(V,F[i],F[j]).subs(bg)))
    A,B=hs(m4,q4),hs(m6,q6); G=sp.diag(*[iL]*4,*[iH]*4)
    a=(G*A).applyfunc(sp.expand); b=(G*B).applyfunc(sp.expand); S=(a*a).applyfunc(sp.expand); SG=(S*G).applyfunc(sp.expand)
    r2=sp.expand(-(a*G).trace()); r4=sp.expand(SG.trace()-(b*G).trace()); r6=sp.expand(2*sp.expand((a*b*G).trace()) if False else (a*b*G+b*a*G).trace()-(a*SG).trace())
    def proj(r,ms):
        k=sp.symbols('k0:%d'%len(ms)); P=sp.Poly(sp.expand(r-sum(i*j.subs(bg) for i,j in zip(k,ms))),u,v,w)
        s=sp.solve(P.coeffs(),k,dict=True); assert len(s)==1 and len(s[0])==len(k); return [sp.expand(s[0][i]) for i in k]
    return proj(r2,[x,y]),proj(r4,m4),proj(r6,m6)
