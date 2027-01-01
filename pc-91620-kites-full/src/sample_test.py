"""Direct test of the cone inequality at random points, without the polynomial enclosures and without the leaf test of verify.py.
The forms are rebuilt with verify.py. Orbit points come from bisection of F, R from the closed formula.
Also checks P^T Q(end) P - Q(start) > 0 for the integrated flow P on 48 short segments of the orbit. usage: python3 -I src/sample_test.py   (from the folder with verify.py)"""
import sys,json;sys.path.insert(0,'.')
import numpy as np
from scipy.integrate import solve_ivp
import verify as V
C=json.load(open('certificate.json'));rng=np.random.default_rng(11);J=np.kron(np.array([[0,-1.],[1,0]]),np.eye(2));worst=9;flow=9;cnt=0
def Lmat(r,h,R):return np.block([[-r*J,np.eye(4)],[R+(3*h*h/16-.25-.75*r*r)*np.eye(4),-r*J]])
for ri in (0,3,6):
    r=C['rings'][ri];g=V.make_ring(r);n=g.n
    for i in rng.choice(len(r['boxes']),8,replace=False):
        b=r['boxes'][i];x0,x1,t0,t1=b[:4];Q,QP,lam,_=V.buildB(g,[V.wide(b[:4])],b[4],C['pars'][b[5]]);Q,QP,lam=Q[0],QP[0],lam[0];lam=np.append(lam[:n],lam[0])
        def form(ph,xi,ta,z):
            j=min(int(np.searchsorted(g.phi,ph,'right'))-1,n-1);D=g.phi[j+1]-g.phi[j];s=(ph-g.phi[j])/D;m=np.array([1,xi,ta,xi*xi,xi*ta,ta*ta]);zz=z**np.arange(Q.shape[2]);f=lambda q:np.einsum('a,c,acij->ij',m,zz,q)
            a,b_,c,d=f(Q[j]),f(QP[j])*D,f(Q[j+1]),f(QP[j+1])*D;return a*(1-3*s*s+2*s**3)+b_*(s-2*s*s+s**3)+c*(3*s*s-2*s**3)+d*(s**3-s*s),(a*(6*s*s-6*s)+b_*(1-4*s+3*s*s)+c*(6*s-6*s*s)+d*(3*s*s-2*s))/D,lam[j]+(lam[j+1]-lam[j])*s
        for _ in range(150):
            xi,ta,z=rng.uniform(-1,1,3);ph=rng.uniform(0,2*np.pi);u=g.um+g.uw*z if not g.inner else g.ub*rng.uniform(1e-4,1);F=u**3;c,s=np.cos(ph),np.sin(ph);lo,hi=0.,3.
            for _ in range(80):
                q=(lo+hi)/2;rr,hh=.7+q*c,-q*s
                if rr>0 and 2-rr*rr-hh*hh>0 and rr*rr*(2-rr*rr-hh*hh)>F:lo=q
                else:hi=q
            rr,hh=.7+lo*c,-lo*s;R=V.Rmat((x0+x1)/2+(x1-x0)/2*xi,(t0+t1)/2+(t1-t0)/2*ta);L=Lmat(rr,hh,R);v=(-(1-rr*rr-hh*hh/2)*c-rr*hh/2*s)/lo;q,dq,l=form(ph,xi,ta,z);W=v*dq+L.T@q+q@L+2*l*q
            w=np.linalg.eigvalsh(W);worst=min(worst,w[0]/w[-1]);cnt+=1
        if ri:                                     # integrated flow for one parameter in the box, normalized frame
            xi,ta,z=rng.uniform(-1,1,3);F=(g.um+g.uw*z)**3;R=V.Rmat((x0+x1)/2+(x1-x0)/2*xi,(t0+t1)/2+(t1-t0)/2*ta);e=np.sqrt(1-F);rs=np.sqrt(1+e)
            def rhs(ph,Y):
                rr,hh=Y[0],Y[1];c,s=np.cos(ph),np.sin(ph);rho=np.hypot(rr-.7,hh);v=(-(1-rr*rr-hh*hh/2)*c-rr*hh/2*s)/rho;X=Y[2:].reshape(8,8);l=form(ph%(2*np.pi),xi,ta,z)[2];return np.concatenate([[rr*hh/2/v,(1-rr*rr-hh*hh/2)/v],((Lmat(rr,hh,R)+l*np.eye(8))@X/v).ravel()])
            y=np.array([rs,0.]);N=np.eye(8);K=48;q0=form(0.,xi,ta,z)[0]
            for k in range(K):                     # short segments, each started from the identity, so that the test is well conditioned
                p0,p1=2*np.pi*k/K,2*np.pi*(k+1)/K;Y=solve_ivp(rhs,(p0,p1),np.concatenate([y,np.eye(8).ravel()]),rtol=1e-10,atol=1e-12,max_step=(p1-p0)/8).y[:,-1]
                y,P=Y[:2],Y[2:].reshape(8,8);N=P@N;D=P.T@form(p1%(2*np.pi) if k<K-1 else 0.,xi,ta,z)[0]@P-form(p0,xi,ta,z)[0];w=np.linalg.eigvalsh(D);flow=min(flow,w[0]/w[-1])
            eN=abs(np.linalg.eigvals(N));iq=(np.linalg.eigvalsh(q0)>0).sum();assert iq==(eN>1).sum()==b[4],(iq,(eN>1).sum(),b[4])
print("points %d, smallest ratio of extreme eigenvalues of W %.2e (must be >0), smallest ratio of extreme eigenvalues of P^T Q P - Q on 48 segments %.2e (must be >0), inertia equals the number of expanding directions"%(cnt,worst,flow))
