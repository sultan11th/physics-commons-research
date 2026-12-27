from sympy import *
x=symbols('x')
for k in (1,2,3,4):
    odd=list(range(1,2*k,2)); lam=lambda u:u*(u+1)
    A={u:Rational(1)/prod([lam(u)-lam(v) for v in odd if v!=u]) for u in odd}
    F=sum(-A[u]*legendre(u,x)*log(1-x) for u in odd)
    G=F
    for _ in range(2*k): G=diff(G,x)
    # logs vanish since deg<=2k-1
    K=factor(simplify((1-x**2)**k*G.subs(log(1-x),0) if False else (1-x**2)**k*G))
    print(k,K)
