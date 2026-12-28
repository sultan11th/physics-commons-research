# glued quasimode test
import mpmath as mp, numpy as np, sys
mp.mp.dps=20
n=int(float(sys.argv[1])); E0=float(sys.argv[2])
X=n**-0.4
def h(E): return E*mp.log(4*n)+2*mp.im(mp.loggamma(mp.mpc(.5,-E/2)))
al=n*(2-mp.pi)
k=mp.nint((h(E0)+al)/(2*mp.pi)); E=mp.findroot(lambda e:h(e)+al-2*mp.pi*k,E0)
a=E/2; I=mp.mpc(0,1)
gam=mp.exp(-mp.pi*E/4)*mp.sqrt(2*mp.pi)*mp.exp(I*n*(1-mp.pi/2))*mp.mpf(4*n)**(I*a)/mp.gamma(.5+I*a)
print('E',mp.nstr(E,10),'gamma',mp.nstr(gam,8), 'mod^2',mp.nstr(abs(gam)**2-1-mp.exp(-mp.pi*E),3))
pi=mp.pi
C=mp.exp(-I*pi/8+pi*a/4)*I*mp.exp(-pi*a/2)/mp.sqrt(2)*mp.exp(I*n*(.5-pi/4)-I*pi/4)*mp.mpf(n)**(.25+I*a/2)*mp.mpf(2)**(I*a)
def F(T,der=0):
    # returns F,F',F'' 
    p=(-1+I*E)/2;q=(-1-I*E)/2
    c=(1-I)**p*(1+I)**q
    A=(1+T)**p; 
    B=(1-T)**q if T<1 else (T-1)**q*mp.exp(-I*pi*q)
    G=c*A*B; l1=p/(1+T)-q/(1-T); l2=-p/(1+T)**2-q/(1-T)**2
    G1=G*l1; G2=G*(l2+l1*l1)
    return (1-I*T)*G,(1-I*T)*G1-I*G,(1-I*T)*G2-2*I*G1
def fs(T):
    th=2*mp.atan(T); e=mp.exp(I*n*(T-th)/2); F0,F1,F2=F(T); k=(T*T-1)/(T*T+1)
    return e*F0,e*(F1+I*n*k/2*F0),e*F2
def mid(T):
    zz=mp.sqrt(n)*(T-1)*mp.exp(-I*pi/4); U=mp.pcfu(I*a,zz); U1=-zz/2*U-(I*a+.5)*mp.pcfu(I*a+1,zz)
    kap=(T*T-1)/(T*T+1); x=T-1
    dQ=n*n*(kap**2-x*x)/4+n*(1-T*T)/(1+T*T)**2-n*E*(1/(1+T*T)-.5)
    return C*U, C*U1*mp.sqrt(n)*mp.exp(-I*pi/4), C*U*dQ
def st(s): # 0->1 smooth
    return (s**3*(10-15*s+6*s*s),30*s*s*(1-s)**2,60*s*(1-s)*(1-2*s)) if 0<s<1 else ((1,0,0) if s>=1 else (0,0,0))
def g(T):
    x=T-1; s=(abs(x)-X)/X
    if s<=0: G=mid(T); return G[0],G[2]
    o=fs(T)
    if x<0: o=tuple(o[i]+gam*mp.conj(o[i]) for i in range(3))
    if s>=1: return o[0],o[2]
    m_=mid(T); c0,c1,c2=st(s); c1*=mp.sign(x)/X; c2/=X*X
    d=[o[i]-m_[i] for i in range(2)]
    return m_[0]+c0*d[0], m_[2]+c0*(o[2]-m_[2])+c2*d[0]+2*c1*d[1]
# quadrature: Gauss-Legendre pieces
xs,ws=np.polynomial.legendre.leggauss(24)
def quad(lst):
    N=R=0; 
    for lo,hi in zip(lst[:-1],lst[1:]):
        for x,w in zip(xs,ws):
            T=mp.mpf((lo+hi)/2+(hi-lo)/2*x); gg,r=g(T); W=w*(hi-lo)/2
            N+=W*abs(gg)**2/(1+T*T); R+=W*abs(r)**2*(1+T*T)
    return N,R
geo=[2*X*(1/(2*X))**(i/12) for i in range(13)]
left=[1-x for x in geo[::-1]]; left[0]=0.0
# oscillation of |g|^2 on the left: resolved only for moderate n, use many panels
osc=[]
for lo,hi in zip(left[:-1],left[1:]):
    kk=max(1,int(n*(hi-lo)*(1-lo)/12)); osc+=list(np.linspace(lo,hi,kk+1)[:-1])
osc.append(1-2*X)
w=[1+X*t for t in np.linspace(-2,2,41)]
right=[1+x for x in geo]+[2*2**(i/2) for i in range(1,30)]
tot=[quad(osc),quad(w),quad(right)]
N=sum(t[0] for t in tot);R=sum(t[1] for t in tot)
hp=mp.diff(h,E); pred=mp.cosh(pi*E/2)*hp/pi
print('n',n,'residual/norm',mp.nstr(mp.sqrt(2*R/pi)/n/mp.sqrt(pred),5),'*n^.2',mp.nstr(mp.sqrt(2*R/pi)/n/mp.sqrt(pred)*n**.2,5),'norm ratio-1',mp.nstr(2*N/pi/pred-1,5))
