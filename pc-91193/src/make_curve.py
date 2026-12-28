"""Derive the explicit curve and write its certificate (curve.json). Not needed by verify.py, which only checks the file.
Usage: python3 -I make_curve.py OUTFILE     (sympy)"""
import sys, json, sympy as sp
A,y,p,t,e=sp.symbols('A y p t e')
nu=sp.symbols('nu0:4')
N=sum(nu[k]*p**k for k in range(4)); D=(p**2+A*p+1)*(p-1/y)**2
# x(q)=q nu(q^2)/(b D(q^2)), b^2=y.  Contact x=1+O((q-b)^3): nu(p)/D(p)=sqrt(y/p) to second order at p=y
E=sp.expand((N-D*(1-e/(2*y)+sp.Rational(3,8)*e**2/y**2)).subs(p,y+e))
eqs=[sp.together(E.coeff(e,k)) for k in range(3)]
# equal residues of x(q) and x(1/q) at q^2=t, t=-a^2, A=-(t+1/t)
num=sp.numer(sp.together(sp.expand(N.subs(p,t)*(1/t-1/y)**2-t*N.subs(p,1/t)*(t-1/y)**2)))
Q=sp.quo(sp.Poly(sp.expand(num),t),sp.Poly(t-1,t)); co=Q.all_coeffs()[::-1]; m=Q.degree()//2
s=[sp.Integer(2),-A]
while len(s)<=m: s.append(sp.expand(-A*s[-1]-s[-2]))
eqs.append(sp.expand(co[m]+sum(co[m+i]*s[i] for i in range(1,m+1))))
sol=sp.solve(eqs,nu,dict=True)[0]
Den=8*y**4*(y+1)*(A**2*y**4-A**2*y**3+A**2*y**2-A**2*y+A**2-A*y**4+6*A*y**3-6*A*y**2+6*A*y-A-y**4-4*y**3+14*y**2-4*y-1)
n=[sp.expand(sp.cancel(sol[v]*Den)) for v in nu]
# primitive of x(1/q) dx in p=q^2:  [U/((p^2+Ap+1)^2 (p-1/y)^3)]' + k/(p^2+Ap+1), all over Den^2
P2=p**2+A*p+1; nn=sum(n[k]*p**k for k in range(4)); ns=sum(n[k]*p**(3-k) for k in range(4))
f=lambda: None
fd=sp.expand(P2*(y*p-1)**2)
top=sp.expand(ns*(nn*fd+2*p*(sp.diff(nn,p)*fd-nn*sp.diff(fd,p))))
q1,r1=sp.div(sp.Poly(top,p),sp.Poly((p-y)**2,p)); assert r1.is_zero
u=sp.symbols('u0:7'); kk=sp.symbols('kk'); U=sum(u[i]*p**i for i in range(7)); L=p-1/y
lhs=sp.diff(U,p)*P2*L-U*(2*sp.diff(P2,p)*L+3*P2)+kk*P2**2*L**4
eq=sp.Poly(sp.expand((lhs-q1.as_expr()*y**3/2/y**4)*y**4),p).all_coeffs()
S=list(sp.linsolve(eq,list(u)+[kk]))[0]
out={'n':[str(v) for v in n],'Den':str(sp.expand(Den)),'U':[str(sp.factor(v)) for v in S[:7]],'k':str(sp.factor(S[7]))}
json.dump(out,open(sys.argv[1],'w'),indent=0)
print('written',{k:len(str(v)) for k,v in out.items()})
