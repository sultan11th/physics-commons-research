# predicted limit + explicit finite-N family (composition of the two-port cell with an inner function of unequal weights)
import numpy as np, sys
from scipy.special import ellipk, ellipe, ellipj
from scipy.optimize import brentq
T=a=0.9; A=1.1; ks=2*T*a/(T+a*a); c1=np.sqrt(T)*(38/37-2/37**2)
q=207/2000; dk=2*T*(T-a*a)/(T+a*a)**2; pref=2/(1+ks)**2*dk*a*a/(4*q)
def ener(m): K,E=ellipk(m),ellipe(m); return 16/np.pi**2*K*(E-(1-m)*K)
def mean(m): return 2*ellipe(m)/ellipk(m)-1
mstar=brentq(lambda m:mean(m)-np.sqrt(.5)/c1,1e-9,.9)
L=pref*ener(mstar)
def phi(m,th):
    sn,cn,dn,_=ellipj(2*ellipk(m)/np.pi*th,m); return 2*np.arcsin(np.sqrt(m)*sn)
M=512; tg=2*np.pi*np.arange(M)/M
def build(N,m,slack,os=64):
    f=np.fft.rfft(phi(m,tg))/M; n=np.arange(len(f)); f[-1]=0
    ev=lambda th,g:2*np.real(np.exp(1j*np.outer(th,n[:64]))@g[:64])-g[0].real
    p=2*np.pi*np.arange(N)/N
    for _ in range(60): p=(2*np.pi*np.arange(N)+ev(p,f))/N
    h=ev(p,f*n)
    eps=a*a*h*h/(4*q)+slack; eb=eps.mean()
    aa=a+eb/N**2; k=2*T*aa/(T+aa*aa); d=k/aa-1
    w=1/(a+eps/N**2); w/=w.sum()
    # circle values; dense grid plus fine points around contacts
    def F(th):
        x=(th[:,None]-p[None])/2; s=np.sin(x); c=np.cos(x)
        return (w*c/s).sum(1), (w*0.5/s**2).sum(1)
    def lam_t(th):
        ct,dd=F(th); X=(ct**2-1)/(ct**2+1); S=2*ct/(ct**2+1)
        mu=2*dd/(1+ct**2)/N
        J=(X+d)**2+k*k*(1-X*X); lam=mu*k*(1+d*X)/J
        z=X+1j*S; R=(1-k)/(1+k)
        t=np.sqrt(T)*(1+R)*(z+d*(1+z*z)/2)/(1+(1+R)*d*z+R*z*z)
        return lam,t
    G=os*N; th=2*np.pi*(np.arange(G)+.37)/G
    lam,t=lam_t(th)
    tN=abs(np.mean(t*np.exp(-1j*N*th)))
    ww=np.linspace(-12,12,48); near=(p[:,None]+ww[None]/N**2).ravel()
    lam2,_=lam_t(near)
    r=(1-k)/(1+k)
    return dict(lmin=min(lam.min(),lam2.min()),lmax=lam.max(),tN2=tN**2,pmin=(abs(t)**2).min(),D=N*N*(1/37-r))
if __name__=="__main__":
    print("mstar",mstar,"energy",ener(mstar),"pref",pref,"LIMIT",L)
    N=int(sys.argv[1])
    # tune m so slot=1/2, slack so the lower delay bound holds
    s=0.
    for _ in range(4):
        m=brentq(lambda m:build(N,m,s)['tN2']-.5,mstar*.5,min(.9,mstar*1.6),xtol=1e-9)
        g=lambda s:N*N*(build(N,m,s)['lmin']-a)
        s=brentq(g,-1,60,xtol=1e-7)+1e-7
    o=build(N,m,s); print("N",N,"m",m,"slack",s,o,"ratio",o['D']/L)
