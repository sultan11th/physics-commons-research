# Direct minimisation of a thick inextensible rod near the teardrop-heart (floating point, independent of the proof).
# unknowns: in-plane angle a_i and elevation p_i of the unit tangent on each cell. SQP with contact constraints dist >= 2 rho.
# usage: python3 -I rod.py RHO HFINE SEED [HMAX]   (cell length near P0, random seed, largest cell length, default 0.06)
import numpy as np, sys, time
from scipy.optimize import nnls
m,h=0.73118302574104118682,0.84362725024964366639
PROX=0.3;SIG=40.;rho,h1,seed=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3])
hmax=float(sys.argv[4]) if len(sys.argv)>4 else .06
b=np.pi-np.arcsin(1/np.sqrt(2*m));C=np.sqrt((2-h)/(2*m-1));k=np.sqrt(2*(2*m-1));eps=np.sqrt(rho)
def table(A):
    u=np.linspace(-b,b,200001) if A==0 else np.linspace(-np.pi/4,5*np.pi/4,200001)
    sp=1/np.sqrt(1-m*np.sin(u)**2) if A==0 else C/np.sqrt(1-h*np.sin(u)**2)
    s=np.r_[0,np.cumsum((sp[1:]+sp[:-1])/2*np.diff(u))]
    th=np.unwrap(np.arctan2(2*np.sqrt(m)*np.sin(u)*np.sqrt(1-m*np.sin(u)**2),1-2*m*np.sin(u)**2)) if A==0 else -2*u
    return s,th
sT,thT=table(0);sH,thH=table(1);LT,LH=sT[-1],sH[-1];thT=thT-thT[-1]+np.pi/2;L=LT+LH
def theta(s): return np.where(s<LT,np.interp(s,sT,thT),np.interp(s-LT,sH,thH))
def graded(l):   # cells symmetric on [0,l], fine near both ends
    x=[0.];
    while x[-1]<l/2: x.append(x[-1]+min(hmax,h1+.06*max(0,x[-1]-5*eps)))
    x=np.array(x)*(l/2)/x[-1]; return np.r_[x,l-x[-2::-1]]
g=np.r_[graded(LT),LT+graded(LH)[1:]];ds=np.diff(g);mid=(g[1:]+g[:-1])/2;N=len(ds);nT=int(np.argmin(abs(g-LT)))
a0=theta(mid);dl=(ds+np.roll(ds,-1))/2
def tan(a,p): return np.c_[np.cos(p)*np.cos(a),np.cos(p)*np.sin(a),np.sin(p)]
def geom(a,p):
    t=tan(a,p);ta=np.c_[-np.cos(p)*np.sin(a),np.cos(p)*np.cos(a),0*a];tp=np.c_[-np.sin(p)*np.cos(a),-np.sin(p)*np.sin(a),np.cos(p)]
    return t,ta,tp
def energy(a,p):
    t=tan(a,p);return ((np.roll(t,-1,0)-t)**2).sum(1)@(1/dl)
E0=energy(a0,0*a0)
def grad_hess(a,p,lam):
    # Lagrangian E - lam . sum(ds t) ; exact Hessian
    t,ta,tp=geom(a,p);i=np.arange(N);j=(i+1)%N;w=2/dl
    v=-(w[:,None]*t[j]);u=-(np.roll(w,1)[:,None]*np.roll(t,1,0));G=v+u-lam   # dE/dt_i (|t|=1)
    gr=np.r_[(G*ta).sum(1),(G*tp).sum(1)]
    taa=np.c_[-t[:,:2]*1.,0*a];tap=np.c_[np.sin(p)*np.sin(a),-np.sin(p)*np.cos(a),0*a];tpp=-t
    H=np.zeros((2*N,2*N));H[i,i]=(G*taa).sum(1);H[i,i+N]=H[i+N,i]=(G*tap).sum(1);H[i+N,i+N]=(G*tpp).sum(1)
    for A,oa in((ta,0),(tp,N)):
        for B,ob in((ta,0),(tp,N)):
            q=-w*(A*B[j]).sum(1);H[i+oa,j+ob]+=q;H[j+ob,i+oa]+=q
    return gr,H
def planar_reference():
    """energy of the discrete planar critical point with int_T t = int_H t = 0 (Newton). The sampled target has a closure defect of
    order cell length squared, and force times defect divided by rho is not small for small rho, so E0 alone is not a good reference"""
    a=a0.copy();on=(np.arange(N)<nT)*1.;l=np.array([-2.,0,-2*h/C**2,0])
    for _ in range(30):
        T,ta,_u=geom(a,0*a);cons=[(q,c) for q in(on,1-on) for c in(0,1)]
        J=np.array([q*ds*ta[:,c] for q,c in cons]);r=np.array([(q*ds*T[:,c]).sum() for q,c in cons])
        lam=np.zeros((N,3));lam[:,0]=ds*np.where(on>0,l[0],l[2]);lam[:,1]=ds*np.where(on>0,l[1],l[3])
        g_,H=grad_hess(a,0*a,lam);x=np.linalg.lstsq(np.block([[H[:N,:N],-J.T],[-J,np.zeros((4,4))]]),np.r_[-g_[:N],r],rcond=1e-11)[0]
        a=a+x[:N];l=l+x[N:]
        if abs(x[:N]).max()<1e-11: break
    return energy(a,0*a)
Eref=planar_reference()
def seg(P,i,Q,j):   # closest points of segments
    A,B=P[i],P[i+1];c,d=Q[j],Q[j+1];u,v,w=B-A,d-c,A-c;aa,bb,cc,dd,ee=u@u,u@v,v@v,u@w,v@w;D=aa*cc-bb*bb
    s=np.clip((bb*ee-cc*dd)/D,0,1) if D>1e-18 else .5
    r=np.clip((bb*s+ee)/cc,0,1);s=np.clip((bb*r-dd)/aa,0,1);r=np.clip((bb*s+ee)/cc,0,1);return s,r,np.linalg.norm(w+s*u-r*v)
def contacts(X,ref):
    # pairs of cells: near P0 every strand-1 cell against its closest strand-2 cell; near PR, PL one pair each. ref fixes the side
    out=[];P=X
    W=int(np.searchsorted(g,12*eps));c1=np.arange(nT-W,nT+W);c2=np.r_[np.arange(N-W,N),np.arange(0,W)]
    M1=(P[c1]+P[c1+1])/2;M2=(P[c2]+P[c2+1])/2
    for i,mm in zip(c1,M1):
        o=np.argsort(((M2-mm)**2).sum(1))[:3];best=min((seg(P,i,P,c2[q])+(c2[q],) for q in o),key=lambda z:z[2]);out.append((i,best[3],best[0],best[1],best[2],0))
    for (lo1,hi1),(lo2,hi2) in cross:
        A=np.arange(lo1,hi1);B=np.arange(lo2,hi2);D=(((P[A]+P[A+1])/2)[:,None,:2]-((P[B]+P[B+1])/2)[None,:,:2]);q=np.argsort((D**2).sum(2).ravel())[:6]
        best=min((seg(P,A[z//len(B)],P,B[z%len(B)])+(A[z//len(B)],B[z%len(B)]) for z in q),key=lambda z:z[2]);out.append((best[3],best[4],best[0],best[1],best[2],1))
    return out
def pos(a,p): return np.r_[np.zeros((1,3)),np.cumsum(ds[:,None]*tan(a,p),0)]
X0=pos(a0,0*a0);X0-=X0[nT]*0
def nearest(x,y,l,r): i=np.arange(l,r);return i[np.argmin((X0[i,0]-x)**2+(X0[i,1]-y)**2)]
xR,yR=0.49174603,-1.30639443
iTR,iTL=nearest(xR,yR,nT//2,nT),nearest(-xR,yR,0,nT//2);iHR,iHL=nearest(xR,yR,nT+5,(nT+N)//2),nearest(-xR,yR,(nT+N)//2,N-5)
cross=[((iTR-12,iTR+12),(iHR-12,iHR+12)),((iTL-12,iTL+12),(iHL-12,iHL+12))]
# start: tilt c=-1.41 eps by an elevation field that is even in s, side data of 4_1, too large gaps, random noise
rng=np.random.default_rng(seed);s=mid
near1=np.exp(-((s-LT)/1.)**2);near2=np.exp(-(np.minimum(s,L-s)/1.)**2)
a=a0.copy();p=-0.8*eps*(near1+near2)
for j in range(1,5): p+=.1*eps*rng.normal()*np.cos(2*np.pi*j*s/L+rng.uniform(0,7));a+=.1*eps*rng.normal()*np.cos(2*np.pi*j*s/L+rng.uniform(0,7))
side=[(iTR,iHR,1.),(iTL,iHL,-1.)]
lam=-ds[:,None]*np.where(np.arange(N)[:,None]<nT,2.,2*h/C**2)*np.array([1.,0,0]);t0=time.time();gauge=np.zeros((4,2*N))
T0=tan(a0,0*a0);kap=np.gradient(a0,mid);gauge[0,:N]=ds;gauge[1,:N]=ds*kap;gauge[2,N:]=ds*T0[:,0];gauge[3,N:]=ds*T0[:,1]
mult=None
for it in range(260):
    X=pos(a,p);t,ta,tp=geom(a,p)
    rows=[];rhs=[];kinds=[];cells=[]
    def drow(i,sa,j,sb,n):   # derivative of n.(X(j,sb)-X(i,sa))
        r=np.zeros((N,3))
        def add(i,sa,c): r[:i]+=c*ds[:i,None]*n;r[i]+=c*sa*ds[i]*n
        add(j,sb,1);add(i,sa,-1);cells.append(r);return np.r_[(r*ta).sum(1),(r*tp).sum(1)]
    X=pos(a,p)
    # contact normals in the normal plane; the winding side near P0 is encoded by the angle of the model curve
    for (i,j,sa,sb,dist,kind) in contacts(X,None):
        pa=X[i]+sa*(X[i+1]-X[i]);pb=X[j]+sb*(X[j+1]-X[j]);v=pb-pa
        if kind==1:
            sgn=1. if i>nT//2 else -1.;n=np.array([0,0,sgn]) if v[2]*sgn<=0.2*rho else v/np.linalg.norm(v)
        else:
            if it<12:   # first iterations: tangent planes to the disk along the winding-one path
                y=((pa+pb)/2-(X[0]+X[nT])/2)[1]/eps;d=np.array([k*y*y-2.45,-1.41*y]);d/=np.linalg.norm(d);n=-np.array([d[0],0,d[1]])
            else: n=v/dist
        rows.append(drow(i,sa,j,sb,n));rhs.append(2*rho-n@v);kinds.append(kind)
    Cn=np.array(rows);dn=np.array(rhs)
    Aeq=np.vstack([np.r_[(ds[:,None]*ta)[:,q],(ds[:,None]*tp)[:,q]] for q in range(3)]);ceq=-(ds[:,None]*t).sum(0)
    cur=np.r_[a-a0,p];Ag=np.vstack([Aeq,gauge]);bg=np.r_[ceq,-gauge@cur]
    gr,H=grad_hess(a,p,lam)
    if mult is not None: gr0,_=grad_hess(a,p,0*lam)
    else: gr0=grad_hess(a,p,0*lam)[0]
    # proximal terms (they only penalise the step): relative position of the two strands at P0 and the two crossing gaps
    pr=[drow(0,0,nT,0,np.eye(3)[q]) for q in range(3)]+[drow(l1,0,l2,0,np.eye(3)[2]) for l1,l2,_ in side];pr=np.array(pr)
    Hr=H+SIG*(pr.T@pr)+200*(Ag.T@Ag)+ PROX*np.diag(np.r_[ds,ds])   # proximal term: E alone is indefinite here
    for boost in range(12):   # enlarge the proximal term until the quadratic subproblem is convex
        try:
            Hinv=np.linalg.inv(Hr);e=len(Ag);K=np.linalg.inv(Ag@Hinv@Ag.T)
            def solve(gv,bv): y=K@(bv+Ag@(Hinv@gv));return Hinv@(Ag.T@y-gv),y
            x0,y0=solve(gr0,bg);keep=np.where(dn>-6*rho)[0];Cn,dn=Cn[keep],dn[keep]
            Z=np.array([solve(-c,np.zeros(e))[0] for c in Cn]).T;S=Cn@Z;r=dn-Cn@x0
            # dual: min 1/2 z S z - r z, z>=0
            S=(S+S.T)/2+1e-10*np.trace(S)/len(S)*np.eye(len(S));Lc=np.linalg.cholesky(S);z,_=nnls(Lc.T,np.linalg.solve(Lc,r),maxiter=20000)
            break
        except np.linalg.LinAlgError: Hr=Hr+PROX*2**(boost+1)*np.diag(np.r_[ds,ds]);Cn,dn=np.array(rows),np.array(rhs)
    x=x0+Z@z;y=solve(gr0-Cn.T@z,bg)[1][:3];mult=z;lam=ds[:,None]*y+sum(z[q]*cells[keep[q]] for q in range(len(z)))
    step=min(1.,1.5*eps/np.abs(x).max());a=a+step*x[:N];p=p+step*x[N:]
    if it%20==0 or np.abs(x).max()<1e-9: print(it,"E-Eref over rho %.5f"%((energy(a,p)-Eref)/rho),"step %.1e"%np.abs(x).max(),"active",int((z>1e-9).sum()),"%.0fs"%(time.time()-t0),flush=True)
    if np.abs(x).max()<1e-9: break
X=pos(a,p);ct=contacts(X,None);P0=[(g[c[0]]-LT) for c,q in zip(ct,range(10**9)) if c[5]==0 and c[4]<2*rho*(1+1e-6)]
print("rho",rho,"N",N,"planar reference",Eref,"(E-Eref)/rho %.4f"%((energy(a,p)-Eref)/rho),"excess over J* / sqrt(rho) %.2f"%(((energy(a,p)-Eref)/rho-5.1113)/eps),"| sampled target E0",E0,"(E-E0)/rho %.4f"%((energy(a,p)-E0)/rho))
print("closure",np.abs((ds[:,None]*tan(a,p)).sum(0)).max(),"min dist/(2rho)",min(c[4] for c in ct)/2/rho,"crossing gaps/(2rho)",[c[4]/2/rho for c in ct if c[5]==1])
print("contacts near P0 at y/eps",np.round(np.array(P0)/eps,3),"tilt/eps",(p[nT]+p[nT-1]+p[0]+p[-1])/2/eps)
nz=np.where(z>1e-6*z.max())[0];print("multipliers",[(int(keep[q]),round(float(z[q]),4)) for q in nz])
Zb=np.linalg.svd(np.vstack([Ag,Cn[nz]]))[2][len(Ag)+len(nz):].T
gr,H=grad_hess(a,p,lam);print("lowest eigenvalues of the Lagrangian Hessian (no contact curvature) on the tangent space",np.linalg.eigvalsh(Zb.T@H@Zb)[:3])
