import sympy as sp
p,q,k,K,e=sp.symbols('p q k kappa e',positive=True)
# G(p)=1/(2 pi p) int_0^k q ln[((p+q)^2+K^2)/((p-q)^2+K^2)] dq  (Yukawa potential of a filled Fermi ball)
F=lambda y: sp.Rational(1,2)*((y*y+K*K)*sp.log(y*y+K*K)-y*y)          # int y ln(y^2+K^2) dy
H=lambda y: y*sp.log(y*y+K*K)-2*y+2*K*sp.atan(y/K)                     # int ln(y^2+K^2) dy
I1=(F(p+k)-F(p))-p*(H(p+k)-H(p))          # q=y-p
I2=(F(k-p)-F(-p))+p*(H(k-p)-H(-p))        # q=y+p
G=(I1-I2)/(2*sp.pi*p)
J0=(p/(2*sp.pi**2))*G; J2=J0*p**2
D=lambda f: sp.diff(f,p)/p                # d/de with e=p^2/2
at=lambda f: f.subs(p,k)
lim=lambda f: sp.simplify(sp.series(sp.expand_log(sp.simplify(f.rewrite(sp.log) if 0 else f)),K,0,1).removeO())
j0p=at(D(J0)); j0pp=at(D(D(J0))); j2pp=at(D(D(J2)))
import mpmath as mp
mp.mp.dps=40
def num(f,kk,KK): return mp.mpf(sp.N(f.subs({k:kk,K:KK}),40))
F0=lambda kk,KK: -num(j0pp,kk,KK)/24
F1=lambda kk,KK: num(j0p,kk,KK)/8-num(j2pp,kk,KK)/72
for KK in ('1e-4','1e-6','1e-8'):
    KK=sp.Rational(KK); d=sp.Rational(1,10**6)
    f1p=(F1(1+d,KK)-F1(1-d,KK))/(2*mp.mpf(10)**-6)
    print('kappa',KK,'units: g^2/k^2 coefficient',mp.nstr(144*mp.pi**3*F0(1,KK),12),' from Lap v',mp.nstr(144*mp.pi**3*f1p,12),' sum',mp.nstr(144*mp.pi**3*(F0(1,KK)+f1p),12))
