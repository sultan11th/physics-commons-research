"""independent check of the reflection lemma and the afternoon lemma on 40 random (e,b). usage: python3 -I src/test_lemmas.py"""
import numpy as np
rng=np.random.default_rng(5); N=7200; x=np.arange(N)*2*np.pi/N; h=x[1]; K=np.maximum(np.cos(x),0); s=np.sin((np.arange(24)+.5)/24*np.pi/2)
i=lambda d:int(round(d*N/360)); w=[1e9]*4
for tr in range(40):
    e=10**rng.uniform(-1.5,2.2); T=np.full((24,N+1),0.); y=(2*s/(2*np.pi))**.25
    for per in range(400):
        y0=y.copy()
        for j in range(N):
            T[:,j]=y; a=y+h/e*s*K[j]/2; a=a/(1+3*h/e*a**3)**(1/3); y=a+h/e*s*K[(j+1)%N]/2
        d=y-y0; 
        if abs(d).max()<1e-9: break
        m=4*(T[:,:N]**3).sum(1)*h/e; y=y+d*np.exp(-m)/(1-np.exp(-m))
    T=T[:,:N]; k=np.arange(1,N//2)
    w[0]=min(w[0],(T[:,k]-T[:,-k]).min()); u=np.arange(1,i(90)+1); w[1]=min(w[1],(T[:,i(90)-u]-T[:,i(90)+u]).min())
    b=rng.choice([0,.3,1,3,10,30]); B=T if b==0 else b/np.expm1(b/T); I=(s[:,None]**2*B).sum(0); v=np.arange(-i(90),i(90)+1); I=I/I.max()
    c=np.cos(v*h); J=np.concatenate([I,I,I]); f=np.array([(J[N+a-i(90):N+a+i(90)+1]*c).sum() for a in range(N)])*h
    A=np.arange(i(1),i(179)); w[2]=min(w[2],((f[A]-f[-A])/f[A]).min()); A=np.arange(i(90),i(180)); w[3]=min(w[3],((f[A]-f[A+1])/h/f[A]).min())
print('min margins refl T, afternoon T, refl F, afternoon -F\'',w)
