import numpy as np
# float / complex prototype. arrays over points. eps,b arrays (complex b allowed)
def qcoef(s0,N):
    q=np.zeros(N,dtype=complex); q[0]=1/(1-np.exp(s0))
    for n in range(N-1): q[n+1]=(np.dot(q[:n+1],q[n::-1])-q[n])/(n+1)
    return q
def conv(a,b,n): return np.einsum('ij,ij->i',a[:,:n+1],b[:,n::-1])
def wcoef(lam,b,s0,N):
    w=np.zeros((len(b),N),dtype=complex); w[:,0]=1/(1+b*np.exp(-lam*s0))
    for n in range(N-1): w[:,n+1]=lam*(w[:,n]-conv(w,w,n))/(n+1)
    return w
def step(eps,b,s0,H,rh,N=40):
    lam=1-2*eps;c=(1-eps)/(2*lam)
    w=wcoef(lam,b,s0,N);q=qcoef(s0,N)[None,:].repeat(len(b),0)
    l=np.zeros_like(w);l[:,0]=b*np.exp(2*eps*s0)
    for n in range(N-1): l[:,n+1]=l[:,n]*2*eps/(n+1)
    cw=-w.copy();cw[:,0]+=c
    t=np.stack([conv(cw,q,n) for n in range(N)],1)
    a0=lam[:,None]*np.stack([conv(t,l,n) for n in range(N)],1)
    a1=q-2*lam[:,None]*(-w);a1[:,0]-=2*lam
    z=np.zeros((len(b),N+2),dtype=complex);z[:,0]=1;z[:,1]=rh
    dz=np.zeros_like(z);dz[:,0]=rh
    for n in range(N):
        z[:,n+2]=(conv(a1,dz,n)+conv(a0,z,n))/((n+2)*(n+1)); dz[:,n+1]=(n+2)*z[:,n+2]
    pw=H**np.arange(N+2)
    return (dz[:,:N+1]@pw[:N+1])/(z@pw)
def frob(eps,b,N=70):
    lam=1-2*eps;c=(1-eps)/(2*lam)
    w=wcoef(lam,b,0.0,N)
    # 1/(1-x) = -1/s + qt(s);  qt'=? use s/(1-e^s): coefficients by division
    import math
    f=np.array([1/math.factorial(k+1) for k in range(N+1)]) # (e^s-1)/s
    r=np.zeros(N+1);r[0]=1
    for n in range(1,N+1): r[n]=-np.dot(f[1:n+1],r[n-1::-1])
    # 1/(1-x)=-r(s)/s ; p'/p=-1/(1-x)+2lam g = 1/s + at
    M=len(b)
    at=np.repeat(r[None,1:],M,0).astype(complex)-2*lam[:,None]*w; at[:,0]+=2*lam
    l=np.zeros_like(w);l[:,0]=b
    for n in range(N-1): l[:,n+1]=l[:,n]*2*eps/(n+1)
    cw=-w.copy();cw[:,0]+=c
    R=np.repeat(r[None,:N],M,0).astype(complex)
    t=np.stack([conv(cw,R,n) for n in range(N)],1)
    nu=-lam[:,None]*np.stack([conv(t,l,n) for n in range(N)],1) # s*lam*l*(c-w)/(1-x)
    G=np.zeros((M,N+1),dtype=complex);A=np.zeros_like(G);G[:,0]=1
    dG=np.zeros_like(G);dA=np.zeros_like(G) # s*Z' coefs n*g_n
    for n in range(1,N+1):
        G[:,n]=(-conv(at,dG,n-1)+conv(nu,G,n-1))/n**2; dG[:,n]=n*G[:,n]
        A[:,n]=(-conv(at,dA,n-1)+conv(nu,A,n-1)+2*n*G[:,n]+conv(at,G,n-1))/n**2; dA[:,n]=n*A[:,n]
    def ev(s):
        s=np.broadcast_to(np.asarray(s,float),(M,));pw=s[:,None]**np.arange(N+1)
        g=(G*pw).sum(1);gp=(dG*pw).sum(1)/s;a=(A*pw).sum(1);ap=(dA*pw).sum(1)/s
        L=np.log(abs(s)); return g,gp,a-g*L,ap-gp*L-g/s
    return ev
def D(eps,b,N=40,NF=70,full=False,s0=None):
    b=np.asarray(b,dtype=complex);eps=np.broadcast_to(np.asarray(eps,float),b.shape)
    lam=1-2*eps;c=(1-eps)/(2*lam)
    grid=[-1.1,-1.7,-2.6,-3.8,-5.0,-6.2,-7.4,-8.6,-9.8,-11,-12.2,-13.4,-14.6,-15.8,-17,-18.2]
    if s0: 
        while grid[-1]>s0: grid.append(grid[-1]-1.2)
    grid=grid[::-1];s=grid[0];x=np.exp(s);w=1/(1+b*np.exp(-lam*s));g=1-w
    Fl=c*w-w*w/2; r0=np.where(abs(b)<1,Fl-x*g/4,Fl); rh=r0/(w*w*(np.exp(-s)-1))
    for s,s1 in zip(grid[:-1],grid[1:]): rh=step(eps,b,s,s1-s,rh,N)
    ev=frob(eps,b,NF);g,gp,k,kp=ev(-1.1)
    tau=(kp-rh*k)/(rh*g-gp)
    X=1+1/lam;sX=np.log(X);g,gp,k,kp=ev(sX)
    LG=g-gp/(1-eps);LK=k-kp/(1-eps);LU=LK+tau*LG
    wX=1/(1+b*np.exp(-lam*sX))
    DD=(1+b)**2*wX**4*(LU**2+np.pi**2*LG**2)
    return (DD,tau,LG,LK,rh) if full else DD
def gap(d,h=0.2,sc=1.0,vmin=-14,U=30):
    eps=1/d;lam=1-2*eps
    v=np.arange(vmin,40,h);u=sc*np.log1p(np.exp(v));v=v[u<U];u=u[u<U]
    du=sc/(1+np.exp(-v))
    val=D(eps,u*u,NF=100).real
    return h*(val*du).sum(),val,u
def ratio(d,I): 
    e=1/d;return e**1.5/(np.pi*2**.5)*(1-2*e)/(1-e)**2*I
if __name__=='__main__':
    import time
    for d in (4,10,45,46,1000):
        for h in (0.4,0.2,0.1):
            t=time.time();I,val,u=gap(d,h,U=16);
            X=1+1/(1-2/d);vE=X**(1/d-1)/np.sqrt(1-2/d);DR=vE*(d-1)**1.5
            tail=17.77/2/16**2
            print(d,h,len(u),ratio(d,I)*DR,(ratio(d,I)-1)*DR,(ratio(d,I+tail)-1)*DR,'%.2fs'%(time.time()-t))
