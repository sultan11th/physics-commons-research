# Floating point tests that share no code with verify.py.
# (A) J(p) from a discrete ordinates eigenvalue solver, random laws compared with the best point mass.
# (B) the constants of the local forward layer from grids in (xi,v).
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
TC=-0.3823895894
def legendre(n,x):
    x=np.asarray(x,float); P=np.empty((n+1,)+x.shape); P[0]=1; P[1]=x
    for l in range(1,n): P[l+1]=((2*l+1)*x*P[l]-l*P[l-1])/(l+1)
    return P
class DO:
    def __init__(s,n):                    # n positive ordinates, 2n in total, moments up to 2n-1 (even and odd part of the half range rule)
        x,w=leggauss(n); s.n=n; s.m=(x+1)/2; s.w=w/2; s.L=n-1; s.P=legendre(s.L,s.m); s.l=np.arange(s.L+1)
    def J(s,al):                          # al[l]=int (1-P_l) dp , l=0..L. The law acts as identity on the moments above L
        P,w,m,l=s.P,s.w,s.m,s.l; n=s.n; ev,od=l%2==0,l%2==1
        # collision operator A = 1 - K, K = sum (2l+1)(1-al) P_l P_l w (even part and odd part, half range weights)
        big=al[-10:].mean(); k=lambda sel: np.eye(n)*big+(P[sel].T*((2*l+1)*(al-big))[sel])@(P[sel]*w)
        Ae,Ao=k(ev),k(od)                 # mu b' = -Ae a , mu a' = -Ao b
        M=(Ae/m[:,None])@(Ao/m[:,None]); lam,V=np.linalg.eig(M); i=np.argsort(lam.real); lam,V=lam.real[i],V.real[:,i]
        V=V[:,1:]; kap=np.sqrt(lam[1:])   # b=sum c V e^{-kap x}, a = a_inf + sum c Y e^{-kap x} with mu(-kap)Y=-Ao V
        Y=(Ao@V)/m[:,None]/kap; S=np.c_[np.ones(n),Y+V]; c=np.linalg.solve(S,m); return float(np.sum(w*m*m*(V@c[1:])))
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1); n=int(sys.argv[2]) if len(sys.argv)>2 else 200; D=DO(n); al=lambda t:1-legendre(D.L,np.float64(t))
    Js=D.J(al(TC)); print('n=%d  Z(best point mass) = %.7f'%(n,.75-3*Js)); worst=-1; cnt=0
    for k in range(400):
        q=k%4; m=rng.integers(1,6)
        if q==0: t=rng.uniform(-1,1,m)
        elif q==1: t=TC+rng.normal(0,.15,m).clip(-.6,1.2)
        elif q==2: t=np.r_[TC+rng.normal(0,.02),1-10**rng.uniform(-4,-1,m)]
        else: t=np.r_[TC,rng.uniform(-1,1,m)]
        g=rng.dirichlet(np.ones(len(t))*.7); 
        if q==3: g=.05*g; g[0]+=.95
        J=D.J(sum(a*al(z) for a,z in zip(g,t))); worst=max(worst,J-Js) if np.isfinite(J) else worst; cnt+=1
    print('(A) %d random laws, largest J(p)-J(best point mass) = %.3e (must be <= 0 up to 1e-9)'%(cnt,worst))
    a0=al(TC)
    for y in (.05,.01,.003):
        for tau in (1e-1,1e-2,1e-3): print('    forward atom at 1-s=%g, tau=%g : (J-J*)/tau = %.5f'%(y,tau,(D.J(a0+tau*al(1-y)/y)-Js)/tau))
    # (B)
    a,b,c,a2,b2,c2,d=.15,.24,1.3,.77,.65,-.2,1.2; ct=lambda v:(lambda s:1-3*s*s+2*s**3)(np.clip((v-4)/36,0,1))
    def e(v,x):
        u=np.abs(v); mm=u+(np.sqrt(u*u+a*a)-u)*ct(u); return np.where(v>0,np.exp(-x/mm),(1+(u/b)**2)**-c*ct(u)*np.exp(-x/a))
    def ph(v,x):
        u=np.abs(v); n_=u+(np.sqrt(u*u+a2*a2)-u)*ct(u); B=u/np.sqrt(u*u+b2*b2)*(1+c2/(1+(u/d)**2)); return np.sign(v)*.5*(1-(1-B)*ct(u))*np.exp(-x/n_)
    g1,w1=leggauss(12); ed=np.r_[0,np.geomspace(1e-3,41,220)]; v=np.concatenate([(p+q)/2+(q-p)/2*g1 for p,q in zip(ed[:-1],ed[1:])]); wv=np.concatenate([(q-p)/2*w1 for p,q in zip(ed[:-1],ed[1:])])
    ex=np.r_[0,np.geomspace(1e-4,600,160)]; x=np.concatenate([(p+q)/2+(q-p)/2*g1 for p,q in zip(ex[:-1],ex[1:])]); wx=np.concatenate([(q-p)/2*w1 for p,q in zip(ex[:-1],ex[1:])])
    X=x[None,:]; Vp=v[:,None]; h=1e-4
    f=lambda F,s:F(s*Vp,X); dx=lambda F,s:(F(s*Vp,X+h*X)-F(s*Vp,X-h*X))/(2*h*X); hv=h*Vp; d1=lambda F,s:(F(s*Vp+hv,X)-F(s*Vp-hv,X))/(2*hv); d2=lambda F,s:(F(s*Vp+hv,X)-2*F(s*Vp,X)+F(s*Vp-hv,X))/hv**2
    I2=lambda A:float(wv@(A@wx)); eps=np.exp(-X/Vp); wp=Vp*dx(e,1)+f(e,1); wn=-Vp*dx(e,-1)+f(e,-1); dp,dm=f(e,1)-eps,f(e,-1); wo=.5*(wp-wn)
    print('(B) q2 %.5f  w2 %.5f  t %.5f  g %.5f  |delta|^2/tau %.5f'%(.5*I2(wp*dm+wn*dp),I2(wo**2),I2((wo-.5*d2(ph,1))**2),.5*I2((.5*(d1(e,1)+d1(e,-1))-d1(ph,1))**2),.5*I2(dp**2+dm**2)))
