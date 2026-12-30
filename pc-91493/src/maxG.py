# lambda_max(G) over all convex Dziobek shapes, potential r^-a, s=a+2, lambda'=1.
import numpy as np, sys
from scipy.optimize import minimize
def shape(rho,u,v,s,it=90):
    rho,u,v=map(np.asarray,(rho,u,v))
    lo=np.full(rho.shape,-60.0); hi=-np.abs(rho)-1e-15   # log p
    def lens(lp):
        p=np.exp(lp); L=lambda w: np.exp(-np.log1p(w)/s)
        return [L(p*np.exp(u)),L(p*np.exp(v)),L(p*np.exp(-u)),L(p*np.exp(-v)),L(-np.minimum(p*np.exp(rho),1-1e-16)),L(-np.minimum(p*np.exp(-rho),1-1e-16))]
        # r12,r14,r34,r23,r13,r24
    def hinge(l):
        r12,r14,r34,r23,r13,r24=l
        c1=(r12**2+r13**2-r23**2)/(2*r12*r13); c2=(r14**2+r13**2-r34**2)/(2*r14*r13)
        return c1,c2
    for _ in range(it):
        m=(lo+hi)/2; l=lens(m); c1,c2=hinge(l)
        bad=(c1>=1)|(c2>=1)|(l[4]>=l[0]+l[3])|(l[4]>=l[1]+l[2])
        th=np.arccos(np.clip(c1,-1,1))+np.arccos(np.clip(c2,-1,1))
        h=np.sqrt(np.maximum(l[0]**2+l[1]**2-2*l[0]*l[1]*np.cos(th),0))
        pos=bad|(l[5]>h)|(th>=np.pi)
        hi=np.where(pos,m,hi); lo=np.where(pos,lo,m)
    l=lens((lo+hi)/2); c1,c2=hinge(l)
    a1=np.arccos(np.clip(c1,-1,1)); a2=np.arccos(np.clip(c2,-1,1))
    z=np.zeros_like(rho)
    q=np.stack([np.stack([z,z],-1),np.stack([l[0]*np.cos(a1),-l[0]*np.sin(a1)],-1),np.stack([l[4],z],-1),np.stack([l[1]*np.cos(a2),l[1]*np.sin(a2)],-1)],-2)
    return q,l
def G(q,s):
    tri=lambda i,j,k:.5*((q[...,j,0]-q[...,i,0])*(q[...,k,1]-q[...,i,1])-(q[...,j,1]-q[...,i,1])*(q[...,k,0]-q[...,i,0]))
    A=np.stack([tri(1,2,3),-tri(0,2,3),tri(0,1,3),-tri(0,1,2)],-1)
    q=q-q.mean(-2,keepdims=True)
    M2=np.einsum('...l,...li,...lj->...ij',A,q,q)
    E=[(0,1),(1,2),(2,3),(0,3),(0,2),(1,3)]; d=[];n=[]
    for i,j in E:
        r2=((q[...,i,:]-q[...,j,:])**2).sum(-1)
        d.append(np.abs(A[...,i]*A[...,j])*r2*np.abs(1-r2**(s/2))/s); n.append(q[...,i,:]+q[...,j,:])
    d=np.stack(d,-1); n=np.stack(n,-2); W=d.sum(-1)
    nb=np.einsum('...e,...ei->...i',d,n)/W[...,None]
    C=np.einsum('...e,...ei,...ej->...ij',d,n-nb[...,None,:],n-nb[...,None,:])
    Mi=np.linalg.inv(M2); g=Mi@C@Mi
    ev=np.linalg.eigvalsh((g+np.swapaxes(g,-1,-2))/2)
    return ev[...,1],ev.sum(-1),A
if __name__=="__main__":
    rng=np.random.default_rng(1)
    for a in [1e-6,.25,.5,1,1.5,2,3,5,10,16,18.8,25]:
        s=a+2; best=[]
        for sc in [.3,1,3,8,15]:
            x=rng.uniform(-sc,sc,(60000,3)); q,l=shape(x[:,0],x[:,1],x[:,2],s)
            with np.errstate(all='ignore'):
                try: m,t,A=G(q,s)
                except np.linalg.LinAlgError: continue
            ok=np.isfinite(m)&(np.abs(A).min(-1)>1e-5)&(np.sign(A)==[1,-1,1,-1]).all(-1)
            m=np.where(ok,m,-1); i=np.argmax(m); best.append((m[i],t[i],x[i],np.abs(A[i]).min(),ok.mean()))
        b=max(best,key=lambda z:z[0])
        def f(y):
            q,l=shape(y[:1],y[1:2],y[2:3],s); m,t,A=G(q,s)
            return -m[0] if np.abs(A).min()>1e-5 else 0
        r=minimize(f,b[2],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-10,maxiter=2000))
        q,l=shape(np.zeros(1),np.zeros(1),np.zeros(1),s); sq=G(q,s)
        print(f"a={a:g} max={-r.fun:.6f} at {np.round(r.x,4)} per-scale {[round(float(z[0]),4) for z in best]} ok {[round(float(z[4]),2) for z in best]} square {sq[0][0]:.5f} minA {b[3]:.2e}",flush=True)
