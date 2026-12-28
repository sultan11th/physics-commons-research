# Independent test of the reduction: solve the periodic Smoluchowski equation (Legendre modes, implicit in phase) at finite A,
# lambda tuned so that t_A=t, compare 2 lambda^2 (1-J) with pi^2/12+V(t).
import numpy as np,sys
from scipy.special import ive
from scipy.optimize import brentq
from scipy.linalg import solve_banded
A=float(sys.argv[1]);t=float(sys.argv[2]);N=int(sys.argv[3]);nt=int(sys.argv[4])
lam=brentq(lambda l:np.log(np.pi*l/(2*A)*ive(0,2*l))+2*l-np.log(t),.05,40);om=A/lam
# p=sum a_n (2n+1)/2 P_n, a_n=<P_n>. omega a_n' = -n(n+1)a_n + A sin(th) n(n+1)/(2n+1) (a_{n-1}-a_{n+1})
n=np.arange(N+1.);D=n*(n+1);C=n*(n+1)/(2*n+1)
def J(nt):
    # TR-BDF2 L-stable, half period map with parity: a_n(th+pi)=(-1)^n a_n(th)
    h=np.pi/nt;g=2-2**.5
    def L(th,a):
        s=A*np.sin(th);r=-D*a;r[1:]+=s*C[1:]*a[:-1];r[:-1]-=s*C[:-1]*a[1:];return r/om
    def S(th,c,rhs):
        s=A*np.sin(th);ab=np.zeros((3,N+1));ab[1]=1+c*D/om;ab[2,:-1]=-c*s*C[1:]/om;ab[0,1:]=c*s*C[:-1]/om
        return solve_banded((1,1),ab,rhs)
    a=np.zeros(N+1);a[0]=1
    for per in range(14):
        old=a.copy();I=0
        th0=-np.pi/2
        for i in range(nt):
            th=th0+i*h
            u=S(th+g*h,g*h/2,a+g*h/2*L(th,a))
            b=S(th+h,(1-g)/(2-g)*h,(u/(g*(2-g))-a*(1-g)**2/(g*(2-g))))
            I+=h/2*(a[1]*np.cos(th)+b[1]*np.cos(th+h));a=b
        a=a*(-1.)**n
        if abs(a-old).max()<1e-10:break
    global last; last=a
    return -2*I/4,per
j1,_=J(nt);j2,p=J(2*nt);j=(4*j2-j1)/3
from numpy.polynomial import legendre as L
gx,gw=L.leggauss(6000)
a=last*(-1.)**n   # density at theta=-pi/2 (even in u -> same second moment)
p_=L.legval(gx,a*(2*n+1)/2)
print("A",A,"t",t,"lam",round(lam,4),"E artanh^2 u at reversal",(gw*p_*np.arctanh(gx)**2).sum(),"mass",(gw*p_).sum(),"min p",p_.min(),"2lam^2(1-J)",2*lam**2*(1-j))
