"""Builds the finite-N certificates (integer coefficients of Q and a rational abar).
usage: python3 -I build_certificates.py OUT.json N1 N2 ...
Nodes p_j=(2 pi j+phi(p_j))/N, phi one pendulum period, weights proportional to 1/(a+eps_j/N^2).
C=(F-1)/(F+1)=z Qrev(z)/Q(z). Floating point search. The checker verify.py does not trust anything here."""
import sys, json, numpy as np
from fractions import Fraction as Fr
from scipy.special import ellipk, ellipe, ellipj
from scipy.optimize import brentq
T=a=.9; BITS=44
def phi(m,th):
    sn,_,_,_=ellipj(2*ellipk(m)/np.pi*th,m); return 2*np.arcsin(np.sqrt(m)*sn)
M=512; tg=2*np.pi*np.arange(M)/M
def make(N,m,slack):
    f=np.fft.rfft(phi(m,tg))/M; n=np.arange(64); f=f[:64]
    ev=lambda th,g:2*np.real(np.exp(1j*np.outer(th,n))@g)-g[0].real
    j=(np.arange(N)+N//2)%N-N//2
    p=2*np.pi*j/N
    for _ in range(80): p=(2*np.pi*j+ev(p,f))/N
    h=ev(p,f*n); eps=45/23*h*h+slack
    w=1/(a+eps/N**2); ab=N/w.sum(); w=w/w.sum()
    make.wstar=-h*a/(2*.1035)
    return p,w,ab
def lam(th,p,w,ab,N):
    x=(th[:,None]-p[None])/2; s=np.sin(x); X=(w*np.cos(x)/s).sum(1); D=(w*.5/s**2).sum(1)
    return D/(2*N)*(X*X/ab+ab/T)/(X*X+.25*(X*X/ab-ab/T)**2)
def slot(p,w,ab,N):
    G=64*N; th=2*np.pi*(np.arange(G)+.37)/G; x=(th[:,None]-p[None])/2
    X=(w/np.tan(x)).sum(1); C=(1j*X-1)/(1j*X+1)
    d=(T-ab**2)/(T+ab**2); k=2*T*ab/(T+ab**2); R=(1-k)/(1+k)
    t=np.sqrt(T)*(1+R)*(C+d*(1+C*C)/2)/(1+(1+R)*d*C+R*C*C)
    return abs(np.mean(t*np.exp(-1j*N*th)))**2
def lmin(p,w,ab,N):
    # sample around the predicted minimum w*=-a h/(2*0.1035) of each contact, step 0.02 in units of 1/N^2
    ww=np.arange(-40,41)*.02+.0037; th=(p[:,None]+(make.wstar[:,None]+ww[None])/N**2).ravel()
    return N*N*(np.min(lam(th,p,w,ab,N))-a)
out=[]
for N in map(int,sys.argv[2:]):
    s=0.
    for _ in range(5):
        m=brentq(lambda m:slot(*make(N,m,s),N)-.5+1e-7,.15,.5,xtol=1e-11)
        s=brentq(lambda s:lmin(*make(N,m,s),N)-1e-3,-1,20,xtol=1e-7)
    p,w,ab=make(N,m,s)
    G=4*N; rho=np.exp(-1/N); z=rho*np.exp(2j*np.pi*np.arange(G)/G); xi=np.exp(1j*p)
    F=((xi[None]+z[:,None])/(xi[None]-z[:,None])*w).sum(1)
    q=np.fft.fft((F+1)/2*np.prod(1-z[:,None]/xi[None],axis=1))/G/rho**np.arange(G)
    print("N",N,"m",m,"slack",s,"slot",slot(p,w,ab,N),"imag",abs(q.imag).max(),"tail",abs(q[N:]).max(),"sum|q|",abs(q[1:N]).sum(),flush=True)
    Q=[int(round(v*2**BITS)) for v in q.real[:N]]
    den=10**12; num=int(np.ceil(ab*den))+1
    k=2*T*ab/(T+ab*ab); print("  N^2(1/37-r)=",N*N*(1/37-(1-k)/(1+k)))
    out.append(dict(N=N,Q=Q,abar=[num,den]))
json.dump(out,open(sys.argv[1],"w"))
