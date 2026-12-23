# true off slack (K-alpha s-D(s))/V(1/2) at each lambda,T
import numpy as np
a=np.pi/2; N=400; dt=1/N; tm=(np.arange(N)+.5)*dt; h=np.sin(a*tm)+np.cos(a*tm)-1
r=lambda t:np.where((t>=0)&(t<=1),1-np.sin(a*t),0.)
def prof(l,T):
    g=lambda x:(np.exp(-l*x)+np.exp(-l*(T-x)))/(2*l*(1-np.exp(-l*T)))
    c=(h*g(tm)).sum()*dt; D=abs(tm[:,None]-tm[None]); G=g(D)
    u=(G*h).sum(1)*dt-c; return c*l*l,u
S=np.arange(0,.86,.02)
def slack(l,T):
    C,u=prof(l,T); B=T-1; be=(C/l*np.tanh(l*B/2))**2
    W=np.where(tm<.5,u,u[N//2]); M=u[N//2]
    ga=2*a*(np.cos(a*tm)*u).sum()*dt; J=((h-C)*u).sum()*dt; K=be+ga-J; al=be+ga; out=[]
    for s in S:
        n=int(round(s*N)); x=tm[:n]; d=4*(r(tm[n:])*W[n:]).sum()*dt+2*(np.maximum(r(x)+r(s-x)-1,0)*W[np.maximum(np.arange(n),n-1-np.arange(n))]).sum()*dt
        out.append((K-al*s-d)/M)
    return np.array(out)
for T in (1.00001,1.02,1.05,1.1,1.2,1.5,2,4,20):
    R=np.array([slack(l,T) for l in np.exp(np.linspace(-4,4,17))]); m=R.min(0)
    k=R[:,:35].argmin()//35; q=R[:,:35].min(0).argmin()
    print("T=%.2f min over s<=.68: %.4f at s=%.2f loglam=%.1f | s=.8: %.4f .84: %.4f"%(T,R[:,:35].min(),S[q],-4+.5*k,m[40],m[42]), "lam->0 s=.4: %.4f"%R[0,20])
