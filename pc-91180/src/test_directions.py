# The bounds of sections 3, 4 and 6 as coded, against direct evaluation at random parameters. A bound in the wrong direction shows up here.
# Usage: python3 -I test_directions.py ../verify.py N   (N=3100 is enough, the inequalities are the same for every N)
import importlib.util,sys,numpy as np
sp=importlib.util.spec_from_file_location('V',sys.argv[1]); V=importlib.util.module_from_spec(sp); sp.loader.exec_module(V)
rng=np.random.default_rng(3); bad=0; N=int(sys.argv[2]); TC=V.TC
def rpt(n,ok,x=''):
    global bad; bad+=not ok; print(('ok   ' if ok else 'BAD  ')+n,x,flush=True)
V.local(); o=V.raw(N); e3=o['h0q'][:1401]**2; e3[1::2]=0; r=V.LL(o,V.XT); q=o['q']; L=np.arange(N+2.); lam=L*(L+1); ev=(L%2==0)&(L>1); od=(L%2==1)&(L>1)
def R(s): return np.r_[(1-V.legl(N+1,s)[:,0])/(1-s)]
rl=lambda t:1-V.legl(N+1,t)[:,0]
om=lambda t:np.maximum(e3@rl(t)[:1401],.05*om0 if t<-.5 else 0)
om0=e3@rl(TC)[:1401]
# (a) section 3: F of the trial at random (t,s) against the maximum over cells
for K,tau,c in ((800,.3,5.),(800,3.,3.6),(1200,1e-3,5.),(1200,1e-4,5.),(N-10,1e-5,5.)):
    T=V.III(o,e3,V.J0,K,V.S1,nc=201); th=.05*min(1,tau); S,e,d,tl=T.trial(th); b=T.check(tau,c,(S,e,d,tl))[0]; w=-9.; n=K+2; lb=1/(1+c*tau)
    for i in range(400):
        t=TC+rng.uniform(-.06,.06) if i%2 else rng.uniform(-1,V.S1); s=1-10.**rng.uniform(-9,-3); a=(om0/om(t)*rl(t)+tau*R(s))[:n]; w=max(w,S+lb*(e@a[T.le])+np.sum(d/a[T.lo])/lb-V.J0)
    rpt('section 3, K=%d tau=%.0e'%(K,tau),w<=b,'largest direct value %.4e, bound %.4e'%(w,b))
# (b) section 6: Psi'', r_l and the slopes on |t-tc|<=.03, with x_l=h0q_l
s=V.IV(o,dict(r,d=0.),e3,V.XT); s.near(); x2=s.hh**2; r0=rl(TC); w1=w2=w3=-9.; ex=[]
for i in range(300):
    t=TC+rng.uniform(-.0299,.0299); P=1-rl(t); D=np.r_[0,L[1:]*(P[:-1]-t*P[1:])/(1-t*t)]; D2=(2*t*D-lam*P)/(1-t*t); a=1-P
    W,W1,W2=e3@a[:1401],-e3@D[:1401],-e3@D2[:1401]; f=om0/W; f1=-om0*W1/W**2; f2=2*om0*W1**2/W**3-om0*W2/W**2; g,g1,g2=W/om0,W1/om0,W2/om0
    E,E1,E2=[(z*x2)[ev].sum() for z in(a,-D,-D2)]; y=(x2*r0**2)[od]; ao,Do,D2o=a[od],D[od],D2[od]; F,F1,F2=(y/ao).sum(),(y*Do/ao**2).sum(),(y*(D2o/ao**2+2*Do**2/ao**3)).sum()
    p=f2*E+2*f1*E1+f*E2+g2*F+2*g1*F1+g*F2; j=np.flatnonzero((s.ed[:-1]<=t)&(s.ed[1:]>=t)); w1=max(w1,p-s.Ps[j].min()); w2=max(w2,np.max((s.kH-a)[2:])); h=abs(t-TC); H=[l for l in s.lev if h<=l[0]-s.x][0] if h<=s.lev[-1][0]-s.x else s.lev[-1]
    w3=max(w3,np.max(abs(f*a-r0)-(h+1e-12)*H[1]*(1+1e-9)-1e-13),np.max((H[2]-a)[2:]))
rpt("section 6, Psi'' on cells",w1<=0,'largest excess %.2e'%w1); rpt('section 6, lower bound of r_l on |t-tc|<=.03',w2<=1e-13,'largest excess %.2e'%w2); rpt('section 6, slopes of w r_l and r_l',w3<=0,'largest excess %.2e'%w3)
# (c) Psi away from tc
ta,te=V.tcells(TC,.0295,V.S1); s.base(1.001*V.TAU1,-.01); Fm=s.farmax(1.001*V.TAU1,ta,te); w=-9.
for i in range(600):
    t=rng.uniform(-1,V.S1); 
    if i%3==0: t=-1+10.**rng.uniform(-9,-1)
    if abs(t-TC)<.0296: continue
    a=rl(t); f=om0/om(t); p=f*(a*x2)[ev].sum()+(x2*r0**2/np.where(od,a,1))[od].sum()/f-(r0*x2)[ev].sum()-(r0*x2)[od].sum(); j=np.flatnonzero((ta<=t)&(te>=t)); w=max(w,p-Fm[j,0].max())
rpt('section 6, Psi on the other cells',w<=0,'largest excess %.2e'%w)
# (d) W
s1=s.W(1-V.S1).max(); cq=V.quint(N); bt=cq**2*o['rr']-2*q*cq*o['re']; bt[0]=0; w=max(((-1.)**L*bt)@R(1-10.**rng.uniform(-9,-3)) for i in range(200)); rpt('section 6, W',w<=s1,'largest direct value %.6f, bound %.6f'%(w,s1))
# (e) the sum over the bracket of (6.2): the coded base against the terms with every q0 in [q-d,q+d]
s=V.IV(o,r,e3,V.XT); C=V.CL; w=-9.
for tb in (7e-7,1e-8,1e-10):
    B=s.base(tb,-.01)
    for q0 in np.linspace(q-r['d'],q+r['d'],21):
        dl=min(1.1284*C['L1d']*tb**.75,np.sqrt(C['d2']*tb)); low=-.01+.5*r['G2']**2+s.LapR*(r['Z']+q0*np.sqrt(C['d2']*tb))+q0*q0*(C['g']-C['gmin']+C['q2'])
        w=max(w,low-B)
rpt('section 6, bracket of (6.2) for all q0 in the enclosure',w<=0,'largest excess %.2e'%w)
# (f) inflow defect: |g(nu)|<=sw nu^(-1/2)(1-nu)^(-1/4)
c3=V.heat(N); sq=np.sqrt(2*L+1); J=V.inflow(o['b0'],c3,q,N,L,sq,0.,0.); nu=np.r_[rng.uniform(0,1,3000),1-10.**rng.uniform(-9,-1,2000),10.**rng.uniform(-9,-1,2000)]; g=nu+q-(c3*o['b0']*sq)@V.leg(N+1,nu); w=np.max(abs(g)*np.sqrt(nu)*(1-nu)**.25)/J['sw']; rpt('section 4.4 (d), weighted supremum of g',w<=1,'direct/bound %.4f'%w)
print('failures',bad); sys.exit(bad>0)
