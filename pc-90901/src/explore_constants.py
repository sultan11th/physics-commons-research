import numpy as np, math
from fractions import Fraction as F
from scipy.interpolate import BPoly
ln=math.log
DA=11/3*ln(2)-2*ln(3); DB=ln(2)-(ln(17)-16/17*4*ln(2)); print('Delta',DA,DB)
# density of sum via fourier
def fisher(scales):
    S=sum(scales); N=1<<16; X=S*1.0
    t=np.fft.rfftfreq(N,d=2*X/N)*2*np.pi
    ph=np.ones_like(t)
    for s in scales: ph=ph*np.sinc(t*s/2/np.pi)
    f=np.fft.irfft(ph*np.exp(-1j*t*0),N)/(2*X/N); fp=np.fft.irfft(1j*t*ph,N)/(2*X/N)
    m=f>1e-9*f.max()
    return (fp[m]**2/f[m]).sum()*(2*X/N)
I10=fisher([1]*10); print('I10',I10, 'I5',fisher([1]*5))
I=fisher([DA]*10+[DB]*10); print('I',I,'C*',.5*ln(2)**2*64**2*I,'Stam',.5*ln(2)**2*4096*I10/(DA**2+DB**2))
g=[2**(i/4) for i in range(4)]
print('hnorm',10*(40+ln(9))+10*(40+ln(17))+sum(g))
for L in(13,15,17,19):
    n=64*L*L; p=1/(1+math.e); M=L*L
    q=sum(math.comb(M,i)*p**i*(1-p)**(M-i) for i in range((M+1)//2,M+1)); print(L,q,.5/n**3,math.exp(-2*(.5-p)**2*M))
# straight-wall model: n^2 Sigma for the real parameters
def rho(e,th): return sum(np.exp(-x)*np.exp(1j*th*x) for x in e)
def run(L):
    n=64*L*L
    lp=[ln(2)]*2; A=[ln(9),ln(9/8)]; B=[ln(17),ln(17/16)]
    rng=n*0.35; N=1<<21
    h=0.02; th=2*np.pi*np.fft.fftfreq(N,d=h)
    msk=np.abs(th)<25/L; t=th[msk]
    psi=np.ones(len(t),complex)
    for e in(A,B):
        r=(rho(e,t)/rho(lp,t))**L; s=sum(r**d for d in range(0,L+1))  # crude: d = number of minus sites per row
        ds=np.arange(0,L)  # d uniform on 0..L-1
        s=sum(r**d for d in ds)/L*rho(lp,t)**(L*L)
        psi=psi*s**10
    for gi in g: psi=psi*((1+np.exp(-gi+1j*t*gi))/(1+math.exp(-gi)))**(L*L)
    full=np.zeros(N,complex); G=np.zeros(N,complex)
    # center: mean
    dt=1e-9
    return n,th,msk,t,psi,h,N
def sigma(L):
    n,th,msk,t,psi,h,N=run(L)
    i0=np.argmin(np.abs(t)); order=np.argsort(t); to=t[order]; ang=np.unwrap(np.angle(psi[order])); j=np.argmin(np.abs(to)); mean=(ang[j+1]-ang[j-1])/(to[j+1]-to[j-1])
    P=np.zeros(N,complex); P[msk]=psi*np.exp(-1j*t*mean)/(1-1j*t)
    G=np.real(np.fft.fft(P))/(N*h); G=np.fft.fftshift(G); E=(np.arange(N)-N//2)*h
    Pd=np.zeros(N,complex); Pd[msk]=psi*np.exp(-1j*t*mean); p=np.fft.fftshift(np.real(np.fft.fft(Pd)))/(N*h)
    m=G>1e-7*G.max(); lo,hi=np.where(m)[0][[0,-1]]
    E,G,p=E[lo:hi],G[lo:hi],p[lo:hi]
    lnN=np.log(G)+E   # increasing
    E2=np.interp(lnN+ln(2),lnN,E); x=E2-E-ln(2); ok=lnN+ln(2)<lnN[-1]
    return n,n*n*((p*(x+np.exp(-x)-1))[ok]).sum()*h,p.sum()*h
for L in(9,17,25): print(L,sigma(L))
