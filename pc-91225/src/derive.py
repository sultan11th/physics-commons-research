import sympy as sp
from sympy import sqrt, Rational as Q, binomial as B
t=sp.symbols('t')
K=lambda r,k: sp.Poly(sp.expand((1-t)**k*(1+t)**(8-k)),t).coeff_monomial(t**r)
print([[K(r,k) for k in range(5)] for r in range(5)])
c,s,z=sp.symbols('c s zeta',real=True)
r7=sqrt(7)
# unknown a1,b1,a3,b3 ; E=(e0,e2) on g0,g2 ; O=(o1,o3) on f1,f3
def row(e0,e2,o1,o3): return [e0*o1,e2*o1,e0*o3,e2*o3]
M=sp.Matrix([row(1,r7,3*s,r7*z*c),row(r7,-1,r7*s,-3*z*c),row(1,-r7,3*c,-r7*s),row(r7,1,r7*c,3*s)])
D=sp.expand(M.det()); print('det',sp.factor(D)); print(sp.factor(D.subs(z,1)),'|',sp.factor(D.subs(z,-1)))
# general a1,a3
c1,s1,c3,s3=sp.symbols('c1 s1 c3 s3')
G=sp.Matrix([row(1,r7,3*s1,r7*s3),row(r7,-1,r7*s1,-3*s3),row(1,-r7,3*c1,-r7*c3),row(r7,1,r7*c1,3*c3)])
print('general det',sp.factor(sp.expand(G.det())))
print('M M^T eigen numeric check'); 
import numpy as np
f=sp.lambdify((c,s,z),M)
for zz in (1,-1): print(zz,min(np.linalg.svd(np.array(f(np.cos(a),np.sin(a),zz),float),compute_uv=0)[-1] for a in np.linspace(0,np.pi,2001)))
# LP: sparse combos of the 10 symmetric equations giving each relation
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lin import eqs,v,X0,X1,X2,X3,S02,D02,S13,D13,P0,P2
A,b=sp.linear_eq_to_matrix(eqs,v)
An=np.array(A,float); bn=np.array(b,float).ravel()
s70=sqrt(70)
T={'X0+X2-4':X0+X2-4,'X1+X3-4':X1+X3-4,'P0':P0-s70*(2-X0)/28,'S02':S02+3*s70/35*P2,
'D02':D02-12*s70/35*P2+4*r7/7*(X1-2),'S13':S13+8*s70/35*P2-3*r7/7*(X1-2)-2*r7/7*(X0-2),'D13':D13+8*s70/35*P2-3*r7/7*(X1-2)+2*r7/7*(X0-2)}
from scipy.optimize import linprog
for n,e in T.items():
    a,bb=sp.linear_eq_to_matrix([e],v); a=np.array(a,float).ravel(); bb=float(bb[0])
    Aeq=np.vstack([An.T,bn]); r=linprog(np.ones(20),A_eq=np.hstack([Aeq,-Aeq]),b_eq=np.r_[a,bb],bounds=(0,None))
    w=r.x[:10]-r.x[10:]; lam2=np.linalg.lstsq(Aeq,np.r_[a,bb],rcond=None)
    print(n,'l1 %.4f'%r.fun,'l2 %.4f'%np.linalg.norm(lam2[0]),'resid %.1e'%np.linalg.norm(Aeq@w-np.r_[a,bb]),'combo (x0,y0,x1,y1..)',[str(sp.nsimplify(q,[r7,sqrt(10),s70],tolerance=1e-9)) for q in w])
