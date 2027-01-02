import numpy as np
from scipy.special import gamma
C2=2*np.pi/(3*gamma(1.25)**2)*(3**.5/2)**2.5
def bg(y,h,A=1.,B=1.):
    D=y*(h+A*y+B*y*y); r=D**(-1/3.); Kr=h+2*A*y+3*B*y*y
    return r,Kr,(h*h+h*A*y+(A*A-3*B*h)*y*y)/Kr,(h*h+2*h*A*y+(3*A*A-6*B*h)*y*y+6*A*B*y**3+9*B*B*y**4)/Kr, Kr*y/(3*D)
def cheb(n):
    x=np.cos(np.pi*np.arange(n+1)/n); c=np.r_[2,np.ones(n-1),2]*(-1)**np.arange(n+1); X=np.tile(x,(n+1,1)).T
    D=np.outer(c,1/c)/(X-X.T+np.eye(n+1)); return D-np.diag(D.sum(1)),x
DM,XX=cheb(20)
def T(w,h,l=2,A=1.,B=1.,wR=3e3,dpan=.5,ymax=1e6,robin=None,yend=None):
    """phi=e^{i w theta}u, (P u')'+iw(2 Z^2 u'+(Z^2)'u)-L K_O u=0, integrated inward by Chebyshev panels in ln y.
    robin=R: start at radius R with the condition phi'=(iw-1/R)phi (simulation boundary) instead of outgoing."""
    L=l*(l+1); R=robin or max(wR/w,300*(A/h**2)**(1/3.) if A>0 else 300/h**.5)
    y=min(1/(h*R**3),(A*R**3)**-.5 if A>0 else 1e99)
    for _ in range(80): y-=(h*y+A*y*y+B*y**3-R**-3.)/(h+2*A*y+3*B*y*y)
    s0=np.log(y); s1=np.log(ymax*max(1.,w)); n=int(np.ceil((s1-s0)/dpan)); H=(s1-s0)/n
    def Z2f(y): r,Kr,Ko,Kt,g=bg(y,h,A,B); return r*r*np.sqrt(Kr*Kt)
    r,Kr,Ko,Kt,g=bg(y,h,A,B); Z2=Z2f(y); e=1e-5; dZ=(Z2f(y*(1+e))-Z2f(y*(1-e)))/(2*e)/(-g*r)
    u=1/np.sqrt(Z2)+0j
    if robin: u=1.+0j; v=r*r*Kr*(1j*w-1/r)*u-1j*w*Z2*u
    else: v=-.5*r*r*Kr*dZ/Z2*u
    F0=(u.conjugate()*(v+1j*w*Z2*u)).imag
    m=len(XX); I=np.eye(m)
    for k in range(n):
        s=s0+H*(k+.5*(1-XX)); yy=np.exp(s); r,Kr,Ko,Kt,g=bg(yy,h,A,B); rs=-g*r; P=r*r*Kr; Z2=r*r*np.sqrt(Kr*Kt)
        D=-DM*2/H; dZ=D@Z2   # d/ds
        M=np.block([[D,-np.diag(rs/P)],[np.diag(1j*w*dZ-L*Ko*rs),D+np.diag(2j*w*Z2*rs/P)]]).astype(complex)
        b=np.zeros(2*m,complex); M[0]=0; M[0,0]=1; b[0]=u; M[m]=0; M[m,m]=1; b[m]=v
        x=np.linalg.solve(M,b); u=x[m-1]; v=x[-1]
        
    return F0/(3*B*w*abs(u)**2)
