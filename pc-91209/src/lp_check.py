"""Independent cross-check, floating point. Swap-even part of the physical problem: maximize the trace of Y under
(r^2 A - 2 r B_z)/3 - Y >= 0 for all r, by cutting planes, against the minimum over mu of the closed form.
Cutting planes relax the maximization over Y, so the printed physical gain is a lower estimate that converges from below.
Only the swap-even part of the gain is compared. The swap-odd part 4 b_t^2/(A_o+A_e) is not included, so the full gain is larger.
A gain approached from below means a risk approached from above.
The two printed ratios are |y(mu)| Q(mu) / (sqrt(10/3) |b_2|) - 1 at mu=0 and mu=3A_s. They have the sign of F in the proof, not its value.
Usage: python3 -I lp_check.py CASE   with CASE in 0..5"""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
def build(lam,rs,ws):
    ct,wc=leggauss(8); ph=np.arange(12)*2*np.pi/12
    A=np.zeros((16,16)); B=np.zeros((16,16))
    for ri,wi in zip(rs,ws):
        for c,wci in zip(ct,wc):
            for p in ph:
                s=np.sqrt(1-c*c); n=np.array([s*np.cos(p),s*np.sin(p),c])
                u=np.r_[np.cos(ri),np.sin(ri)*n]; q=(1-lam)*np.outer(u,u)+lam*np.eye(4)/4
                k=np.kron(q,q)*wi*wci/2/12; A+=k; B+=ri*n[2]*k
    return A,B
e=np.eye(4);kr=lambda i,j:np.kron(e[i],e[j])
a=kr(0,0);b=(kr(1,1)+kr(2,2)+kr(3,3))/3**.5;sz=(kr(0,3)+kr(3,0))/2**.5;q0=(2*kr(3,3)-kr(1,1)-kr(2,2))/6**.5
def F(lam,rs,ws):
    A,B=build(lam,rs,ws)
    Aab=np.array([[a@A@a,a@A@b],[a@A@b,b@A@b]]);As=sz@A@sz;A2=q0@A@q0
    be=np.array([a@B@sz,b@B@sz]);b2=q0@B@sz/(2/3)**.5
    f=lambda mu:np.linalg.norm(np.linalg.solve(Aab+mu*np.eye(2),be))/((10/3)**.5*abs(b2)/(5*A2+3*As-mu))-1
    return f(0),f(3*As),be,b2
def ball(R,N=30):
    x,w=leggauss(N);r=(x+1)*R/2;return r,w*R/2*3*r**2/R**3
# physical optimum of swap-even part by LP on rank-one seeds vs NH, when F(3As)>0
import numpy as np
from scipy.optimize import linprog
qx=(kr(1,3)+kr(3,1))/2**.5; sx=(kr(0,1)+kr(1,0))/2**.5
def go(lam,rs,ws,nit=60):
    A,B=build(lam,rs,ws)
    V0=np.c_[a,b,sz,q0]; V1=np.c_[sx,qx]
    # mz=1 blocks: (sx, qxz); mz=2: q only (t=0)
    A0,B0=V0.T@A@V0,V0.T@B@V0;A1,B1=V1.T@A@V1,V1.T@B@V1
    As,A2=A0[2,2],A0[3,3];be=B0[:2,2];b2=B0[3,2]/(2/3)**.5
    from scipy.optimize import minimize_scalar
    c=lambda mu:4*(be@np.linalg.solve(A0[:2,:2]+mu*np.eye(2),be)+10/3*b2**2/(5*A2+3*As-mu))
    o=minimize_scalar(c,bounds=(0,3*As),method='bounded',options=dict(xatol=1e-12));nh=min(o.fun,c(0),c(3*As))
    rows=[];rh=[]
    def add(bl,r,v):
        AA,BB=(A0,B0) if bl==0 else (A1,B1)
        rh.append(v@(r*r*AA-2*r*BB)@v/3)
        rows.append([v[0]**2,v[1]**2,2*v[0]*v[1],v[2]**2,v[3]**2] if bl==0 else [0,0,0,v[0]**2,v[1]**2])
    rng=np.random.default_rng(1)
    for v in np.vstack([np.eye(4),rng.normal(size=(300,4))]): add(0,(v@B0@v)/(v@A0@v),v); w=v[2:]; 
    for v in rng.normal(size=(200,2)): add(1,(v@B1@v)/(v@A1@v),v)
    g=np.linspace(0,np.pi,1500)
    for it in range(nit):
        L=linprog(-np.array([1,1,0,3,5.]),A_ub=rows,b_ub=rh,bounds=[(-9,9)]*5,method='highs');y=L.x
        Y0=np.diag([y[0],y[1],y[3],y[4]]);Y0[0,1]=Y0[1,0]=y[2];Y1=np.diag(y[3:]);worst=0
        for bl,AA,BB,YY in((0,A0,B0,Y0),(1,A1,B1,Y1)):
            w,U=np.linalg.eigh((g[:,None,None]**2*AA-2*g[:,None,None]*BB)/3-YY);worst=min(worst,w[:,0].min())
            m=w[:,0];ii=[i for i in range(len(g)) if m[i]<-1e-14 and m[i]<=m[max(i-1,0)] and m[i]<=m[min(i+1,len(g)-1)]]
            for i in ii:
                v=U[i,:,0];r=(v@BB@v)/(v@AA@v);add(bl,abs(r),v if r>0 or bl==1 else v)
        if worst>-1e-13: break
    print(NAME,'lam %.2f ratio-1 at the ends (%.3f,%.3f) swap-even gain: cutting planes %.10f, closed form %.10f, difference %.2e, worst constraint violation %.1e, rounds %d'%(lam,*F(lam,rs,ws)[:2],L.fun,nh,nh-L.fun,worst,it))
one=np.array([1.])
CASES=[('stated ball pi/4',.5,*ball(np.pi/4)),('ball pi/2',.1,*ball(np.pi/2)),('shell .25pi',.5,np.array([.25*np.pi]),one),
 ('shell .45pi',.2,np.array([.45*np.pi]),one),('shell .45pi',.5,np.array([.45*np.pi]),one),('ball .6pi',.2,*ball(.6*np.pi))]
NAME,lam,rs,ws=CASES[int(sys.argv[1])]; go(lam,rs,ws)
