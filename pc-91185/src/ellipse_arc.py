"""Floating point test (not part of the proof) of the arc step on a true ellipse.
An arc w = w0 + (phi)/P over one phase circle is sent through one full revolution, apoapsis to apoapsis.
Reported: largest gain, the image length in circles of the rising piece, and P * slope of the image on that piece."""
import sys, math, numpy as np
from scipy.integrate import solve_ivp
def run(e,w0,n=48,g=0.3):
    P=2*math.pi*(1-e)**-1.5; ra=(1+e)/(1-e)
    A=1.7 # 2 phi + A runs through the rising part of the kick near the maximum
    phi=np.linspace(-math.pi/2,math.pi/2,n); w=w0+phi/P
    th=phi-w*P/2
    for _ in range(5): th=phi-w*P/2+g/(4*w*w)*ra**-3*np.sin(2*th)
    p=w+g/(2*w)*ra**-3*np.cos(2*th)
    s=(1-e)**-1.5; c=math.sqrt((1+e)/(1-e))
    def rhs(E,z):   # x = theta - w t keeps the unknowns bounded
        x=z[:n];p=z[n:]; q=1-e*math.cos(E); r=q/(1-e); t=s*(E-e*math.sin(E)); f=2*math.atan2(c*math.sin(E/2),math.cos(E/2))
        return np.concatenate([s*q*(p-w),s*q*g*r**-3*np.sin(2*f-2*(x+w*t))])
    z=solve_ivp(rhs,(-math.pi,math.pi),np.concatenate([th+w*P/2,p]),method='DOP853',rtol=1e-10,atol=1e-13).y[:,-1]
    th=z[:n]+w*P/2;p=z[n:]; w1=p.copy()
    for _ in range(5): w1=p-g/(2*w1)*ra**-3*np.cos(2*th)
    ph=th-g/(4*w1*w1)*ra**-3*np.sin(2*th)+w1*P/2
    k=w1-w; sine=2*np.mean(k[:-1]*np.sin(2*phi[:-1])); dk=np.diff(k); up=(dk>0.35*dk.max())&(k[1:]>0.2*k.max())&(k[:-1]>0.2*k.max())
    sl=np.diff(w1)/np.diff(ph)*P
    EE=np.linspace(-math.pi,math.pi,2000001);rr=(1-e*np.cos(EE))/(1-e);tt=s*(EE-e*np.sin(EE));ff=2*np.arctan2(c*np.sin(EE/2),np.cos(EE/2))
    y=rr**-2*np.cos(2*ff-2*w0*tt)*(1-e)**-0.5; I=float(((y[1:]+y[:-1])/2*np.diff(EE)).sum())   # first-order integral on the ellipse
    print('e=%g P=%.1f w0=%.2f max gain %.5e, sine coefficient of the gain %.5e, first-order value %.5e, circles on rising piece %.2f P*slope in [%.3f,%.3f]'%(e,P,w0,k.max(),sine,-g*I,np.diff(ph)[up].sum()/math.pi,sl[up].min(),sl[up].max()),flush=True)
run(float(sys.argv[1]),float(sys.argv[2]))
