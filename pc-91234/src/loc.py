import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from curv import *
from scipy.interpolate import CubicSpline
pi=np.pi
h2=float(os.environ.get('H2','0'));k2=float(os.environ.get('K2','0'))
c0=za[1]-2*za[0]; e0=tb[1]-2*tb[0]; taL=tb-np.array([T,2*T])
Lg=lambda t1,t2: w*np.log(abs(np.sin(t1)))+(1-w)*np.log(abs(np.sin(t2)))
h1=lambda c: hp+h2*(c-c0); k1=lambda e: kp+k2*(e-e0)
hI=lambda c: hp*(c-c0)+.5*h2*(c-c0)**2; kI=lambda e: kp*(e-e0)+.5*k2*(e-e0)**2
def S0(z1,z2,hd): return B*z1**2-w*z1-2*(1-w)*z2+2*hd*(z2**2-z1**2)
def S1(t1,t2,kd): return .5*w*np.sin(2*t1)+(1-w)*np.sin(2*t2)-B*np.cos(t1)**2+2*kd*(np.sin(t1)**2-np.sin(t2)**2)
# constants: V0(b)=0 normal.: V0=B(z1-zb1)+hI(c)+Lg-Lg(b)
Lb=Lg(*tb)
V0=lambda z1,c,hh: B*(z1-zb[0])+hh+Lg(np.arctan2(1,z1),np.arctan2(1,c+2*z1))-Lb
V1=lambda t1,e,kk: -B*(t1-tb[0])+kk
# Gamma_b: upper root of S0 at h, param c
def z1b(c):
    hd=h1(c); A=B+6*hd; b=-w-4*(1-w)+8*hd*c; C=-2*(1-w)*c+2*hd*c*c
    return (-b+np.sqrt(b*b-4*A*C))/(2*A)
C_=np.linspace(c0-3,c0+4,8001); zz=z1b(C_); t1=np.arctan2(1,zz); t2=np.arctan2(1,C_+2*zz); E_=t2-2*t1
khat=V0(zz,C_,hI(C_))+B*(t1-tb[0]); khd=-(.5*w*np.sin(2*t1)+(1-w)*np.sin(2*t2)-B*np.cos(t1)**2)/(2*(np.sin(t1)**2-np.sin(t2)**2))
o=np.argsort(E_); Eb=E_[o]; khatF=CubicSpline(Eb,khat[o]); khdF=CubicSpline(Eb,khd[o]); tbF=CubicSpline(Eb,t1[o])
# Gamma_a: root of S1 at k near taL
E2=np.linspace(e0-.6,e0+.5,8001); ra=np.full(E2.shape,taL[0])
for it in range(60):
    f=S1(ra,E2+2*ra,k1(E2)); d=1e-6; df=(S1(ra+d,E2+2*(ra+d),k1(E2))-f)/d; ra=ra-np.clip(f/df,-.02,.02)
za1=1/np.tan(ra); za2=1/np.tan(E2+2*ra); Ca=za2-2*za1
LaL=Lg(ra,E2+2*ra)
hhat=V1(ra,E2,kI(E2))-(B*(za1-zb[0])+LaL-Lb); hhd=-(B*za1**2-w*za1-2*(1-w)*za2)/(2*(za2**2-za1**2))
o=np.argsort(Ca); hhatF=CubicSpline(Ca[o],hhat[o]); hhdF=CubicSpline(Ca[o],hhd[o]); zaF=CubicSpline(Ca[o],za1[o]); raF=CubicSpline(E2,ra)
if __name__=="__main__":
    print('mono',np.all(np.diff(E_)<0),np.all(np.diff(Ca)<0),'root res',abs(S1(ra,E2+2*ra,k1(E2))).max())
    print('at centre hhat-h',hhatF(c0),'khat',khatF(e0),'loop const ->0?')
    for n in (-1,-.5,-.2,-.1,.1,.2,.5,1): print('c',n,'hhat-h',hhatF(c0+n)-hhatF(c0)-hI(c0+n),'e at a',E2[np.argmin(abs(Ca-c0-n))]-e0)
    for n in (-.05,-.03,-.01,.01,.03,.05): print('e',n,'khat-k',khatF(e0+n)-khatF(e0)-kI(e0+n))
    # S1 on on-tube for khat then k
    for n in (-.1,-.05,-.02,0,.02,.05,.1):
        e=e0+n; 
        kd=khdF(e) if Eb[0]<e<Eb[-1] else np.nan
        t=np.linspace(raF(e),float(tbF(e)) if Eb[0]<e<Eb[-1] else .2,2000)
        sk=S1(t,e+2*t,k1(e)); sh=S1(t,e+2*t,kd); 
        ok=t[sk<=1e-12]; ok2=t[sh<=1e-9]
        print('e',n,'S1^k<=0 on',ok.min()-t[0],t[-1]-ok.max(),' S1^khat<=0 from',ok2.min()-t[0],'max',t[-1]-ok2.max())
