# independent: tangency of x*h = n(1-p)P(Bin(n,p)>=r-xh), tail by Lugannani-Rice in plain mp floats
from mpmath import *
mp.dps=80
def tl(n,p,k):                      # P(Bin>=k), saddle point with continuity correction via Bahadur-Rao form
    q=k/n; I=n*(q*log(q/p)+(1-q)*log((1-q)/(1-p))); w=sqrt(2*I)
    return erfc(w/sqrt(2))/2
def theta(n,r):
    v=r*(1-r/n); L=log(n*n/r)
    def gap(th):
        lam=sqrt(v)*(sqrt(L)+th/sqrt(L)); p=(r-lam)/n; s=sqrt(n*p*(1-p)); h=s*s/lam
        f=lambda x: log(x*h)-log(n*(1-p)*tl(n,p,r-x*h))
        a,b=mpf('.5'),mpf(2)
        for _ in range(90):
            c,d=a+(b-a)/3,b-(b-a)/3
            if f(c)<f(d): a=c
            else: b=d
        return f(a)
    a,b=mpf(-1),mpf(1)
    for _ in range(40):
        c=(a+b)/2
        if gap(c)>0: b=c      # fixed point exists: no percolation: p too small: theta too large
        else: a=c
    return a
import sys
for nm,n,r in [('sqrt_1e30',mpf(10)**60,mpf(10)**30),('sqrt_1e40',mpf(10)**80,mpf(10)**40),('fifth_1e60',5*mpf(10)**60,mpf(10)**60),('half_1e60',2*mpf(10)**60,mpf(10)**60)]:
    if nm==sys.argv[1]:
        if n>1e70: mp.dps=110
        print(nm,nstr(theta(n,r),6))
