"""Independent test on random type VIII seeds. Shares no code and no formula (4.6) with verify.py.
The seed is integrated in alpha_i = log a_i with the second order BKL equations. The group is explicit SL(2,R) matrices.
Spatial derivatives of omega' are finite differences along x*exp(h E_k). The slice K' is built from (4.5) directly.
For a random seed take a quiet epoch, put x on the zero surface of omega/Lambda there, and compare the exponents at x
in the middle of the epochs before and after with the seed exponents of these epochs.
Usage: python3 -I independent.py SEED_COUNT"""
import sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
e=np.array([1.,1.,-1.])
E=[np.array([[.5,0],[0,-.5]]),np.array([[0,.5],[.5,0]]),np.array([[0,-.5],[.5,0]])]
def coef(M): return np.array([2*M[0,0],M[0,1]+M[1,0],M[1,0]-M[0,1]])
for i in range(3):
    j,k=(i+1)%3,(i+2)%3
    assert np.allclose(E[i]@E[j]-E[j]@E[i],e[k]*E[k])
CAP=60.  # only rejected trial steps of the integrator reach the cap. It stops float overflow there. Accepted states are asserted to stay below it.
def rhs(t,s):
    z=e*np.exp(np.minimum(2*s[:3],CAP)); return np.r_[s[3:],[((z[(i+1)%3]-z[(i+2)%3])**2-z[i]**2)/2 for i in range(3)]]
def exps(al,B,Z,x):
    """exponents of the slice of g' at group element x"""
    a=np.exp(al); N=a.prod(); V=B-B.sum()
    f=lambda y:(lambda nu:((nu*a)@(nu*a),(e*nu*nu)@V))(coef(np.linalg.solve(y,Z@y)))
    lam,om=f(x); nu=coef(np.linalg.solve(x,Z@x)); n=nu*a/np.sqrt(lam)
    op=lambda y:(lambda l,o:-o/(l*l+o*o))(*f(y)); h=1e-5
    # derivative of omega' along the orthonormal frame E_k/a_k
    d=np.array([(op(x@expm(h*E[k]))-op(x@expm(-h*E[k])))/(2*h)/a[k] for k in range(3)])
    lp=lam/(lam*lam+om*om)
    # d/dtau of log lambda' and of log(lambda^2+omega^2), omega_tau by differencing the seed
    dt=1e-5/abs(B.sum()); vals=[]
    for sg in(1,-1):
        s=solve_ivp(rhs,(0,sg*dt),np.r_[al,B],rtol=1e-12,atol=1e-14).y[:,-1]; aa=np.exp(s[:3]); VV=s[3:]-s[3:].sum()
        vals.append(((nu*aa)@(nu*aa),(e*nu*nu)@VV))
    R2=[l*l+o*o for l,o in vals]; dl=(np.log(vals[0][0]/R2[0])-np.log(vals[1][0]/R2[1]))/(4*dt); dR=(np.log(R2[0]/R2[1]))/(4*dt)
    u=np.linalg.svd(n[None])[2][1:]; u=np.array([u[0],np.cross(n,u[0])])
    K=np.zeros((3,3)); K[0,0]=dl
    K[1:,1:]=u@np.diag(B)@u.T+dR*np.eye(2)
    m=N/(2*lp)*np.array([d@u[1],-(d@u[0])]); K[0,1:]=m; K[1:,0]=m
    return np.sort(np.linalg.eigvalsh(K)/np.trace(K))
def run(rng):
    # start in a random quiet Kasner state, heights 10^-3 to 10^-6
    w=np.sort(rng.uniform(.3,1,2)); w=np.array([w[0],w[1],w.sum()]); V=rng.permutation(w*w); V=2*V/V.sum()
    al=.5*np.log(10**rng.uniform(-6,-3,3)); z=e*np.exp(2*al)
    F=(z@z)-2*(z[0]*z[1]+z[1]*z[2]+z[2]*z[0]); m=V.argmax(); a_,b_=[i for i in range(3) if i!=m]
    V[m]=V[a_]+V[b_]+np.sqrt(4*V[a_]*V[b_]-F); B=(V-(V.sum()-V))/2
    s=solve_ivp(rhs,(0,3000),np.r_[al,B],rtol=1e-11,atol=1e-13,dense_output=True,method='DOP853'); t=np.unique(np.concatenate([np.linspace(p,q,8) for p,q in zip(s.t,s.t[1:])]))
    assert s.status==0 and 2*s.y[:3].max()<5
    Y=s.sol(t); hh=np.exp(2*Y[:3]).max(0)/-Y[3:].sum(0)
    # epochs: local minima of the largest height
    mn=[i for i in range(1,len(t)-1) if hh[i]<hh[i-1] and hh[i]<=hh[i+1] and hh[i]<3e-3]
    out=[]
    for c in range(1,min(len(mn)-1,4)):
        i0,i1,i2=mn[c-1:c+2]; V1=Y[3:,i1]-Y[3:,i1].sum()
        # nu on the zero surface of the form of the middle epoch (Kasner values of V)
        q=rng.uniform(.4,1.6,2); nu=np.sqrt(np.array([q[0],q[1],(q[0]*V1[0]+q[1]*V1[1])/V1[2]]))
        x=expm(sum(rng.normal()*.5*X for X in E)); Z=x@sum(nu[i]*E[i] for i in range(3))@np.linalg.inv(x)
        # neighbour: move off the surface along the group
        xn=x@expm(.3*E[0])@expm(.2*E[2])
        p=lambda i:np.sort(Y[3:,i]/Y[3:,i].sum())
        g=lambda i,y:exps(Y[:3,i],Y[3:,i],Z,y)
        # just after the bounce into the epoch and just before the bounce out of it
        ia=i0+hh[i0:i1].argmax(); ib=i1+hh[i1:i2].argmax()
        out.append((hh[i1],abs(g(ia,x)-p(i0)).max(),abs(g(ib,x)-p(i2)).max(),abs(g(i1,xn)-p(i1)).max(),abs(p(i0)-p(i1)).max(),abs(p(i2)-p(i1)).max()))
    return out
if __name__=="__main__":
    print("height mid | centre at bounce in - p(n-1) | centre at bounce out - p(n+1) | neighbour mid - p(n) | p(n-1)-p(n) | p(n+1)-p(n)")
    rows=[]
    for sd in range(int(sys.argv[1])):
        rows+=run(np.random.default_rng(sd))
    rows=np.array(rows)
    for r in rows[:12]: print(" ".join("%.1e"%v for v in r))
    print("rows",len(rows)," medians"," ".join("%.1e"%v for v in np.median(rows,0))," max"," ".join("%.1e"%v for v in rows.max(0)))
