# compare series (Abel summed) with closed form: K_k = sum (2L+1) P_L^{(2k)} (1-x^2)^k / prod_odd(lam_L-lam_u)
import mpmath as mp
mp.mp.dps=30
def series(k,x,r):
    # generating with Abel factor r^L
    s=mp.mpf(0); Lmax=int(60/-mp.log(r))
    m=2*k
    # recurrence for D^m P_L: (L-m+1) P_{L+1}^m = (2L+1)x P_L^m - (L+m) P_{L-1}^m  (with (1-x^2)^{k}, no sign)
    pm=mp.fac2(2*m-1)*(1-x*x)**k; p0=mp.mpf(0)
    for L in range(m,Lmax):
        d=mp.mpf(1)
        for u in range(1,2*k,2): d*=(L*(L+1)-u*(u+1))
        s+=(2*L+1)*pm/d*r**L
        p0,pm=pm,((2*L+1)*x*pm-(L+m)*p0)/(L-m+1)
    return s
import sys
for k in (1,2,4):
    for x in (mp.mpf('0.3'),mp.mpf('-0.6'),mp.mpf('0.9')):
        a=[series(k,x,1-mp.mpf(1)/n) for n in (200,400,800)]
        b=[2*a[1]-a[0],2*a[2]-a[1]]; print(k,x,mp.nstr((4*b[1]-b[0])/3,12))
