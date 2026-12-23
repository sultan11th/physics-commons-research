import sympy as sp
th,x,d=sp.symbols('theta x delta',positive=True)
R=1-sp.cos(th); S=th-sp.sin(th); q=lambda f: sp.integrate(sp.expand((th-x)*f),(x,0,th))
da=-q(x*sp.cos(x)/2)/th**2; db=-q((sp.sin(x)-x*sp.cos(x))/2)/th**2
nn=sp.Rational(1,2)-S/th+(R**2+S**2)/(2*th**2)
al=sp.Rational(1,4)*0-sp.sin(th)/(2*th)-th*da+sp.Rational(3,2)*nn-sp.Rational(1,2)*(sp.Rational(1,2)-S/th)
be=-th*db-(R**2+S**2)/(4*th**2)
def mell(f):  # finite part of int_0^inf theta^(-3+delta) f
    f=sp.expand(sp.expand_trig(sp.expand(f)).subs(sp.cos(th)**2,1-sp.sin(th)**2)); f=sp.expand(sp.simplify(f)); tot=0
    print('  ',f)
    for t in sp.Add.make_args(f):
        c,g=t.as_independent(th); 
        if g.has(sp.sin): g2=g/sp.sin(th); n=sp.degree(g2*th**9,th)-9; s=n-2+d; tot+=c*sp.gamma(s)*sp.sin(sp.pi*s/2)
        elif g.has(sp.cos): g2=g/sp.cos(th); n=sp.degree(g2*th**9,th)-9; s=n-2+d; tot+=c*sp.gamma(s)*sp.cos(sp.pi*s/2)
    return sp.simplify(sp.series(tot,d,0,1).removeO().coeff(d,0)), sp.simplify(sp.series(tot,d,0,1).removeO().coeff(d,-1))
A,a2=mell(al);B,b2=mell(be); print(A,a2,B,b2); X=sp.simplify(A/3+a2/9+B+b2); print('X',X,'T/L',-72*X-4)
