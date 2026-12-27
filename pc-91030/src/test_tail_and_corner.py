# floating point tests of Lemmas 7, 9 and 11. Run from out: python3 -I src/test_tail_and_corner.py src
import sys;sys.path.insert(0,sys.argv[1]);import numpy as np
exec(open(sys.argv[1]+'/../verify.py').read().split("if __name__=='__main__'")[0])
import float_solver as fl
from scipy.integrate import solve_ivp
wmin=9;w2=9
for d in (4,5,10,46):
  for b in (256.,2000.,1e4):
    e=1/d;lam=1-2*e;mu=2*e/lam;n0=(1-e)/2;S=lambda s:np.sqrt(n0*b*np.exp(-lam*s)/np.expm1(-s))
    f=lambda s,R:-R*R-lam*R-2*mu*np.exp(s)/(np.exp(s)+mu)**2+S(s)**2
    s1=-9/(n0*b);r=solve_ivp(f,(-25,s1),[S(-25.)],method='LSODA',rtol=1e-9,atol=1e-11,dense_output=True)
    s=-np.exp(np.linspace(np.log(20),np.log(-s1),4000));R=r.sol(s)[0];m=lam/4+1/(4*(-np.expm1(s)))+.05
    wmin=min(wmin,(S(s)-R).min());w2=min(w2,(R-(S(s)-m)).min())
print('bracket margins S-R %.4f, R-(S-m) %.4f (both must be >0)'%(wmin,w2))
rng=np.random.default_rng(5);bad=0;mr=9;mW=99
for k in range(12):
    dd=np.exp(rng.uniform(np.log(4),np.log(5000),40)) if k%2 else np.exp(rng.uniform(np.log(401),np.log(1e5),40));mu=2/dd/(1-2/dd);b=np.exp(rng.uniform(np.log(1e-6),0,40))
    D=fl.D(1/dd,b+0j,NF=80,s0=-26).real;s=ball(mu)+ball(b);r=Dlow_scaled(s,ball(mu)/s);v=np.all([q.lo()>0 for q in r[2:]],0);low=r[0].c/s.c**2;app=r[1].c/s.c**2
    bad+=(D[v]<low[v]*(1-1e-9)).sum();mr=min(mr,(D[v]/low[v]).min());big=dd>=401;mW=min([mW]+list((D-app)[big]))
print('D>=D_low violations',bad,'min ratio %.6f'%mr,'min D-D_app for d>=401, b<=1: %.2f (bound -17)'%mW)
