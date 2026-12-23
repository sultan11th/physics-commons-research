import numpy as np,sys
a=np.pi/2; N=1000; dt=1/N
P=lambda x:(lambda x:(1-np.cos(a*x)+np.sin(a*x))/a-x)(np.clip(x,0,1))
r=lambda t:np.where((t>=0)&(t<=1),1-np.sin(a*t),0.)
tm=(np.arange(N)+.5)*dt; hf=tm<.5; h=np.sin(a*tm)+np.cos(a*tm)-1
def V(w,t): return P(t+w)-P(w)-P(t-w)
nw=200; ws=(np.arange(nw)+.5)/nw
Vw=np.array([V(w,np.minimum(tm,.5)) for w in ws])
Y=np.concatenate([np.zeros((1,N)),np.cumsum(Vw,0)])/nw       # Y[c]=int_0^c
Z=Y[-1]-Y                                                     # Z[e]=int_e^1
lev=int(sys.argv[1])
for _ in range(lev-1):
    mid=lambda A:(A[1:]+A[:-1])/2
    Y=np.concatenate([np.zeros((1,N)),np.cumsum(mid(Y),0)])/nw
    z=np.concatenate([np.zeros((1,N)),np.cumsum(mid(Z),0)])/nw; Z=z[-1]-z
def kern(s):
    ker=np.where(hf,2*a*(1-s)*(np.cos(a*tm)+np.sin(a*tm))-2*h,0)-4*np.where(tm>s,r(tm),0)
    n=int(round(s*N)); u=tm[:n]; c=np.maximum(r(u)+r(s-u)-1,0)*2
    np.add.at(ker,np.maximum(np.arange(n),n-1-np.arange(n)),-c); return ker*dt
def scan(fun,amp):  # fun linear on Y,Z
    y,z=fun(Y),fun(Z); ay,az=amp(Y),amp(Z); best=(9,)
    for i in range(1,nw+1):
        j0=max(i,nw-i); j=np.arange(j0,nw+1); d=ay[i]-az[j]; ok=d>1e-9
        if ok.any():
            q=(y[i]-z[j])[ok]/d[ok]; k=q.argmin()
            if q[k]<best[0]: best=(q[k],i/nw,j[ok][k]/nw)
    return best
amp=lambda A:A[:,N//2]
for s in list(np.arange(0,.8,.05))+[.8,.82,.83,.84,.85,.86]:
    k=kern(s); print("s=%.2f off ratio %.4f (c,e)=(%.3f,%.3f)"%((s,)+scan(lambda A:A@k,amp)))
q=tm<.3; b=300
for bb in (300,350,400):
    q=tm<bb*dt
    R=lambda A:2*a*(np.sin(a*bb*dt)*A[:,bb]-a*(A[:,q]@np.cos(a*tm[q]))*dt)
    print("on ratio upto",bb,scan(R,amp))
