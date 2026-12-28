"""Numerical attack on the lemmas of proof.md (own code, floating point and exact rationals). Not part of the proof.
Usage: python3 -I attack.py"""
import numpy as np, sympy as sp
from fractions import Fraction as F
from math import comb
rng=np.random.default_rng(5)
P=np.polynomial.polynomial
def curve(B):
    r=np.roots([B**3+6*B,-3*B**4-2*B**3+14*B**2-32*B+32,6*B**4-30*B**3-80*B**2+80*B-96,-6*B**4+16*B**3-16*B**2-224*B])
    A=max(z.real for z in r if abs(z.imag)<1e-7*abs(z)); s=lambda X:np.sqrt((X-np.sqrt(X*X-4))/2); a,b=s(A),s(B)
    d=P.polymul(P.polymul([a*a,0,1],[1/a**2,0,1]),P.polymul([-1/b**2,0,1],[-1/b**2,0,1]))
    M=np.zeros((4,4),complex); q0=1j*a; p=1/q0
    D1=2*q0*(q0**2+1/a**2)*(q0**2-1/b**2)**2; D2=2*p*(p**2+a*a)*(p**2-1/b**2)**2
    for k in range(4):
        m=2*k+1; M[0,k]=b**m; M[1,k]=m*b**(m-1); M[2,k]=m*(m-1)*b**(m-2); M[3,k]=q0**m/D1+q0**2*p**m/D2
    M[3]/=abs(M[3]).max(); n=np.linalg.solve(M,np.array([P.polyval(b,d),P.polyval(b,P.polyder(d)),P.polyval(b,P.polyder(d,2)),0],complex)).real
    N=np.zeros(8); N[1::2]=n; dN=P.polyder(N); dd=P.polyder(d)
    x=lambda q:P.polyval(q,N)/P.polyval(q,d)
    xp=lambda q:(P.polyval(q,dN)*P.polyval(q,d)-P.polyval(q,N)*P.polyval(q,dd))/P.polyval(q,d)**2
    h=1e-5*a; w=lambda q:x(1/q)-x(q); dval=-(w(q0+h)*x(q0+h)).real
    return A,a,b,x,xp,dval
bad=0
def chk(nm,c):
    global bad
    if not c: bad+=1; print('BAD',nm)
for B in [2.15,2.3,2.6,3.5,6.0,15.0,80.0,900.0]:
    A,a,b,x,xp,d=curve(B); w=lambda q:x(1/q)-x(q); wp=lambda q:-xp(1/q)/q**2-xp(q)
    # half annulus b<|q|<1: Im x(1/q)<0 everywhere, Im x changes sign exactly once on each ray
    rad=b**(1-(np.arange(1,401)/400)); ph=np.linspace(0.02,np.pi-0.02,300); q=rad[:,None]*np.exp(1j*ph[None,:])     # last circle is |q|=1
    v=x(q).imag; vh=x(1/q).imag; chk(f'vhat<0 B={B}',(vh<0).all())
    chk(f'one sign change per ray B={B}',(np.abs(np.diff(np.sign(v),axis=0)).sum(0)==2).all())
    # one critical point of x_theta on (b,1/b), concave free boundary >=1
    g=np.exp(np.linspace(np.log(b),-np.log(b),20001)[1:-1]); Th=-xp(g)/wp(g); chk(f'Theta monotone B={B}',(np.diff(Th)>=-1e-13).all() and Th[5000]<Th[10000]<Th[15000] and Th[0]<1e-3 and Th[-1]>1-1e-3)
    XX=x(g)+Th*w(g); slope=w(g); chk(f'edge >=1 B={B}',(XX>=1-1e-6).all()); chk(f'edge speed decreasing B={B}',(np.diff(slope)<0).all())
    # estimates at the limb: vartheta=O(s^5), |x_vartheta-1|=O(s^3), |w|=O(s^-2) with s=|q-b|/b
    for s in (0.03,0.01):
        t=np.linspace(0.02,np.pi/3-0.02,40); qq=b*(1+s*np.exp(1j*t)); vv=x(qq).imag; vv2=x(1/qq).imag; ok=(vv>0); th=vv/(vv-vv2); xt=(x(qq)+th*w(qq)).real
        if s==0.03: c0=[(th/s**5).max(),(abs(xt-1)/s**3).max(),(abs(w(qq))*s*s).max()]
        else: chk(f'limb scaling B={B}',all(u<=1.5*v0 for u,v0 in zip([(th/s**5).max(),(abs(xt-1)/s**3).max(),(abs(w(qq))*s*s).max()],c0)))
    # random interior points: x_theta level map is injective: Newton from random q, inverse agrees; density identity: mass 1
    k=6000; tt=(np.arange(k)+.5)/k; psi=2e-3+(np.pi/2-2e-3)*tt**1.5; lo=np.full(k,b)*(1+0.05*np.minimum(psi,1)*(1-b)); hi=np.ones(k)
    for _ in range(60):
        m=(lo+hi)/2; f=x(m*np.exp(1j*psi)).imag; lo=np.where(f<0,m,lo); hi=np.where(f<0,hi,m)
    G=lo*np.exp(1j*psi); X=x(G).real; rho=-w(G).imag/(np.pi*d); mass=(np.diff(X)*-(rho[1:]+rho[:-1])/2).sum()+3*rho[0]*(1-X[0])   # limb tail, density ~ (1-x)^(-2/3)
    chk(f'x monotone on Gamma B={B}',(np.diff(X)<0).all()); chk(f'mass B={B} {mass:.4f}',0.99<mass<1.01 or B<2.5); print('B',B,'d',round(d,6),'min density',round(rho.min(),4),'mass seen',round(mass,5))     # B<2.5: see the 110-digit test below
# reduction lemmas, exact rationals: columns of the lowering map, multiplier inequality, recurrence
N=16; C=[[F(1)],[F(0),F(3)]]
for j in range(1,N+1):
    nx=[F(0)]*(j+2)
    for i,v in enumerate(C[j]): nx[i+1]+=F(2*j+3,j+1)*v
    for i,v in enumerate(C[j-1]): nx[i]-=F(j+2,j+1)*v
    C.append(nx)
for m in range(N+1):
    rem=[F(0)]*m+[F(1)]; out=[F(0)]*(m+1); 
    for j in range(m,-1,-1):
        c=rem[j]/C[j][j]; chk('expansion nonnegative',c>=0)
        for i,v in enumerate(C[j]): rem[i]-=c*v
        if j>0:
            for i,v in enumerate(C[j-1]): out[i]+=c*v
    chk(f'column {m}',all(v>=0 for v in out) and sum(out)<=1)
for inc in (0.2,1.0471975512,1.4):
    th=(np.arange(20000)+.5)/20000*np.pi-np.pi/2; dt=np.pi/20000; ww=np.cos(th-inc)
    for j in range(0,60): 
        U=(np.cos(th)**2*ww**j).sum()*dt; V=np.cos(inc)*(np.cos(th)*ww**(j+1)).sum()*dt; chk('U>=V>=0',U-V>-1e-12 and V>0)
# strip formula against direct quadrature of B_z
inc=np.pi/3; c,s=np.cos(inc),np.sin(inc)
for _ in range(5):
    L=4; al=rng.normal(size=L); xx=rng.uniform(-.95,.95); r=np.sqrt(1-xx*xx); gx,gw=np.polynomial.legendre.leggauss(80); y=r*np.sin(gx*np.pi/2); jac=r*np.cos(gx*np.pi/2)*np.pi/2
    z=np.sqrt(r*r-y*y); h=1e-5
    def Phi(X,Y,Z):
        R=np.sqrt(X*X+Y*Y+Z*Z); t=(s*Y+c*Z)/R; return sum(al[l-1]*R**(-l-1)*np.polynomial.legendre.legval(t,[0]*l+[1]) for l in range(1,L+1))
    direct=(gw*jac*-(Phi(xx,y,z+h)-Phi(xx,y,z-h))/(2*h)).sum()
    Cp=lambda j,t:np.polynomial.legendre.legval(t,np.polynomial.legendre.legder([0]*(j+1)+[1]))
    th=gx*np.pi/2; t=r*np.cos(th-inc); AA=sum(al[l-1]*Cp(l,t) for l in range(1,L+1)); DD=sum(al[l-1]*Cp(l-1,t) for l in range(1,L+1))
    form=r*(gw*np.pi/2*np.cos(th)*(r*np.cos(th)*AA-c*DD)).sum(); chk('strip formula',abs(direct-form)<1e-6*max(1,abs(form)))
# near B=2 double precision is not enough: same sign tests with 110 digits
import mpmath as mp
mp.mp.dps=110
for B in (mp.mpf('2.15'),mp.mpf('2.0005')):
    A=max(mp.re(z) for z in mp.polyroots([B**3+6*B,-3*B**4-2*B**3+14*B**2-32*B+32,6*B**4-30*B**3-80*B**2+80*B-96,-6*B**4+16*B**3-16*B**2-224*B],maxsteps=300,extraprec=300) if abs(mp.im(z))<mp.mpf(10)**-30)
    f=lambda X:mp.sqrt((X-mp.sqrt(X*X-4))/2); a,b=f(A),f(B); den=lambda q:(q*q+a*a)*(q*q+1/a**2)*(q*q-1/b**2)**2; bas=lambda k:(lambda q:q**(2*k+1)/den(q))
    M=mp.matrix(4,4); q0=mp.mpc(0,a); p=1/q0; D1=2*q0*(q0**2+1/a**2)*(q0**2-1/b**2)**2; D2=2*p*(p**2+a*a)*(p**2-1/b**2)**2
    for k in range(4):
        for i,c in enumerate(mp.taylor(bas(k),b,2)): M[i,k]=c
        c=q0**(2*k+1)/D1+q0**2*p**(2*k+1)/D2; M[3,k]=mp.re(c)+mp.im(c)
    n=mp.lu_solve(M,mp.matrix([1,0,0,0])); x=lambda q:q*(n[0]+q*q*(n[1]+q*q*(n[2]+q*q*n[3])))/den(q)
    for j in range(1,40):
        z=mp.expj(mp.pi*j/80); ray=[mp.im(x(z*b**(1-mp.mpf(i)/40))) for i in range(41)]; hat=[mp.im(x(1/(z*b**(1-mp.mpf(i)/40)))) for i in range(41)]
        chk(f'ray signs B={B}',ray[0]<0 and ray[-1]>0 and sum(1 for u,v in zip(ray,ray[1:]) if u*v<0)==1 and all(h<0 for h in hat))
    # mass of the density on Gamma, 110 digits: substitution psi=(pi/2)t^3, bisection on each ray, trapezoid in x, limb tail
    w=lambda q:x(1/q)-x(q); h=mp.mpf(10)**-20; d=-mp.re(w(q0+h)*x(q0+h)); X=[];R=[]
    for j in range(1,401):
        z=mp.expj(mp.pi/2*(mp.mpf(j)/400)**3); lo,hi=b,mp.mpf(1)
        for _ in range(120):
            m=(lo+hi)/2
            if mp.im(x(m*z))<0: lo=m
            else: hi=m
        X.append(mp.re(x(lo*z))); R.append(-mp.im(w(lo*z))/(mp.pi*d))
    mass=sum((X[i]-X[i+1])*(R[i]+R[i+1])/2 for i in range(399))+3*R[0]*(1-X[0])
    chk(f'mass B={B}',abs(mass-1)<0.01); chk('density positive',min(R)>0)
    print('B',mp.nstr(B,6),'110-digit ray test done, mass',mp.nstr(mass,6),'min density',mp.nstr(min(R),5))
print('failures:',bad)
