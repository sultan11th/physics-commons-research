# independent random test of Lemma 2(b), q=1: smallest K/A for which S+K avoids (-inf,0] on the slit disc. Also Lemma 4 chart on random points
import numpy as np
rng=np.random.default_rng(5)
w=[]
for rad in np.geomspace(1e-7,1/32,40):
    for ph in np.concatenate([np.geomspace(1e-6,.5,12),np.linspace(.6,np.pi-1e-3,14)]): w.append(1+rad*np.exp(1j*ph))
w=np.array(w); cu=w; need=0
for trial in range(4000):
    n=rng.integers(1,6)
    lam=np.where(rng.random(n)<.7,1-10**rng.uniform(-7,-.3,n),rng.uniform(-1,1,n)*.999); lam=np.clip(lam,-.9999999,.9999999)
    wt=10**rng.uniform(-1,1,n)*np.where(lam>0,1/(1-lam)**rng.uniform(0,1),1)
    H=lambda k:(wt*lam**(k-2)).sum()
    H2,H3=H(2),H(3); sc=abs(H2-H3)
    H1=H2+rng.uniform(-1,1)*max(sc,1e-3)*rng.choice([.1,1,5]); H0=H1+rng.uniform(-1,1)*max(sc,1e-3)*rng.choice([.1,1,5])
    A=max(abs(H0-H1),abs(H1-H2),sc)
    S=H0+2*H1*cu
    for l,b in zip(lam,wt): S=S+2*b*((2*cu**2-1)-l*cu)/(1-2*l*cu+l*l)
    # K needed: at points where Im S <= 0 (for Im w>0) we need Re S + K > 0
    bad=S.imag<=0
    if bad.any(): need=max(need,(-S.real[bad]).max()/A)
print('largest K/A needed',need)
# chart: |arg tan(k1/2)|+|arg tan(k2/2)|<pi/2 for rho<=1/2 up to e^{4y}=42/rho^2 at random points, computed directly with complex tan
rho=.5*rng.random(400000)**2+1e-6; y=rng.random(400000)*.25*np.log(42/rho**2); t=np.pi/2*rng.random(400000)
z=t+1j*y; a=lambda u:abs(np.angle(np.tan(u/2)))
m=np.pi/2-a(rho*np.cos(z))-a(rho*np.sin(z)); print('min margin * e^{2y}/sin2t',(m*np.exp(2*y)/np.sin(2*t)).min(),'max Re',(rho*np.cosh(y)).max())
