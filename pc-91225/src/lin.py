# exact linear elimination. u_k=3 a_k, |u_k|=1, u4=1. s_k=u_k+u_{8-k}, d_k=u_k-u_{8-k}
import sympy as sp
from sympy import binomial as B, sqrt, Rational as Q
t=sp.symbols('t')
def K(r,k): return sp.Poly(sp.expand((1-t)**k*(1+t)**(8-k)),t).coeff_monomial(t**r)
def c(r,k): return K(r,k)*sqrt(B(8,k))/sqrt(256*B(8,r))   # amp_r = sum c(r,k) u_k
X0,X2,X1,X3,S02,D02,S13,D13,P0,P2=v=sp.symbols('X0 X2 X1 X3 S02 D02 S13 D13 P0 P2',real=True)
# Xk=|s_k|^2, |d_k|^2=4-Xk, Sij=Re s_i s_j^*, Dij=Re d_i d_j^*, Pk=Re s_k
eqs=[]
for r in range(5):
  for y in (0,1):
    e=(-1)**y; c0,c1,c2,c3,c4=[c(r,k) for k in range(5)]
    if r%2==0:
      E=c0**2*X0+c2**2*X2+c4**2+2*e*c0*c2*S02+2*c0*c4*P0+2*e*c2*c4*P2
    else:
      E=c0**2*(4-X0)+c2**2*(4-X2)+2*e*c0*c2*D02
    useS=(r%2==0)^(y==1)
    if useS: O=c1**2*X1+c3**2*X3+2*e*c1*c3*S13
    else: O=c1**2*(4-X1)+c3**2*(4-X3)+2*e*c1*c3*D13
    eqs.append(sp.nsimplify(sp.expand(E+O-1)))
if __name__=="__main__":
  A,b=sp.linear_eq_to_matrix(eqs,v); print('rank',A.rank(),'of',A.shape, 'aug',A.row_join(b).rank())
  sol=sp.solve(eqs,[S02,D02,S13,D13,P0,P2,X3,X1,X2],dict=True)
  for s in sol:
    for k,w in s.items(): print(k,'=',sp.simplify(w), sp.N(w,6))
