# End-to-end test of section 6: the functional F_p of Lemma 1 is evaluated directly (Legendre sums, quadrature in x and mu)
# for the trial h~=r*-q0 e(tau) and p=delta_t0+tau*delta_s/(1-s), and compared with the leading terms of (6.2).
# It also evaluates the gain -<A_s e,R e>/tau directly. Usage: python3 -I test_section6.py ../verify.py TAU N, where N must be large against 1/(0.15 sqrt(TAU))
import importlib.util,sys
import numpy as np
from numpy.polynomial.legendre import leggauss
sp=importlib.util.spec_from_file_location('V',sys.argv[1]); V=importlib.util.module_from_spec(sp); sp.loader.exec_module(V)
tau=float(sys.argv[2]); N=int(sys.argv[3]) if len(sys.argv)>3 else 2400; a,b,c,a2,b2,c2,d2=.15,.24,1.3,.77,.65,-.2,1.2
def k(v): z=np.clip((v-4)/36,0,1); return 1-3*z*z+2*z**3
M,cf,ex,e0,q,const,_=V.solve(N); ch=V.quint(N); L=np.arange(N+2); lam=L*(L+1.)
y=np.arange(-26,np.log(70/ex.min()),.1); x=np.exp(y); wx=x*.1                     # H norms: trapezoid in log x
r=(ch[:,None]*cf)@np.exp(-np.outer(ex,x)); rx=-((ch[:,None]*cf)*ex)@np.exp(-np.outer(ex,x))
R=np.sqrt(tau); g,w=leggauss(24); ed=np.r_[0,np.geomspace(R*1e-3,.03,40),np.linspace(.03,1,160)[1:]]; ed[-1]=1; ed=np.arcsin(np.minimum(ed,1)); ed=np.unique(np.r_[ed[ed<.03],np.linspace(.03,np.pi/2,max(200,N//12))]); al=np.concatenate([(p+s)/2+(s-p)/2*g for p,s in zip(ed[:-1],ed[1:])]); mu=np.sin(al); wm=np.cos(al)*np.concatenate([(s-p)/2*w for p,s in zip(ed[:-1],ed[1:])])
v=mu/R; X=x/R; m=v+(np.sqrt(v*v+a*a)-v)*k(v); ep=np.exp(-X/m[:,None]); en=((1+(v/b)**2)**-c*k(v))[:,None]*np.exp(-X/a)
epx=-ep/(m*R)[:,None]; enx=-en/(a*R); P=V.leg(N+1,mu)*np.sqrt(2*L+1)[:,None]*wm/2; sg=(-1.)**L
el=P@ep+sg[:,None]*(P@en); elx=P@epx+sg[:,None]*(P@enx)
n2=lambda f:np.sum(f*f*wx,-1)
u=np.where(L%2==0,1,0)[:,None]*(r-q*el); h=r-q*el
ux=np.where(L%2==0,1,0)[:,None]*(rx-q*elx); G=np.r_[0,V.gam(np.arange(1,N+3.))]; Mu=np.zeros_like(ux); Mu[:-1]+=G[1:N+2,None]*ux[1:]; Mu[1:]+=G[1:N+2,None]*ux[:-1]
b0=(ch[:,None]*cf).sum(1); b0[0]+=const; gx,gw=leggauss(N+4); gx=(gx+1)/2; gw=gw/2; ev=L%2==0
u0=((b0*ev*np.sqrt(2*L+1))@V.leg(N+1,gx))-q*.5*(1+(1+(gx/R/b)**2)**-c*k(gx/R)); 
S=gw@(gx*(gx-u0)**2); A0=1-M['Pl']; J=.01525806162; nu,nM,ne=n2(u),n2(Mu),n2(el); od=(L%2==1)&(L>1); print('S %.8f, row 1 of M u'': %.1e'%(S,nM[1]))
bt=ch**2*n2(cf@np.exp(-np.outer(ex,x)))-2*q*ch*np.sum((cf@np.exp(-np.outer(ex,x)))*(e0@np.exp(-np.outer(ex,x)))*wx,1); bad=0
for ys in (1e-6,1e-5,3e-5,1e-4,3e-4,9e-4):
    Rl=(1-V.leg(N+1,1-ys)[:,0])/ys; gain=-np.sum(sg*Rl*ne); W=np.sum((sg*Rl*bt)[1:]); A=A0+tau*Rl; F=S+np.sum((A*nu)[ev])+np.sum(nM[od]/A[od]); lead=W+q*q*(.00917)
    ok=(F-J)/tau<0 and gain>.0400*(1-20*R*R); bad+=not ok
    print('%s 1-s=%.0e  gain = %.5f (certified >= .0400)  W=%.5f  direct (F-J*)/tau = %.5f  leading bound = %.5f'%('ok ' if ok else 'BAD',ys,gain,W,(F-J)/tau,lead),flush=True)
sys.exit(bad>0)
