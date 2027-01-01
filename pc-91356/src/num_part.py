# ---------------------------------------------------------------- numerical part: independent tests in H^3
import numpy as np
def sphere(nt,nph):
    z,w=np.polynomial.legendre.leggauss(nt); ph=2*np.pi*(np.arange(nph)+.5)/nph; r=np.sqrt(1-z*z)
    U=np.stack([np.outer(r,np.cos(ph)),np.outer(r,np.sin(ph)),np.outer(z,np.ones(nph))],-1).reshape(-1,3)
    return U,np.repeat(w*2*np.pi/nph,nph)
class Score:
    """Exact radial integration of the score partition s_i=sig_i.X-a_i t-beta_i (i=1..3), s_0=0."""
    def __init__(s,nt=60,nph=120,seed=0):
        U,s.w=sphere(nt,nph); A=np.linalg.qr(np.random.default_rng(seed).normal(size=(3,3)))[0]; s.U=U@A
    def __call__(s,sig,a,be):
        sg=np.vstack([np.zeros(3),sig]); a=np.concatenate([[0],a]); be=np.concatenate([[0],be]); P=s.U@sg.T; n=len(s.U); br=[np.zeros(n)]
        for i in range(4):
            for j in range(i):      # (p-a)/2 e^r -(p+a)/2 e^-r - b = 0 ,  z=e^r
                p=P[:,i]-P[:,j]; A=(p-(a[i]-a[j]))/2; C=-(p+(a[i]-a[j]))/2; B=-(be[i]-be[j]); dd=B*B-4*A*C; sq=np.sqrt(np.maximum(dd,0))
                with np.errstate(all='ignore'):
                    for sgn in (1,-1):
                        z=(-B+sgn*sq)/(2*A); r=np.where((dd>0)&(z>1)&np.isfinite(z),np.log(np.maximum(z,1)),0.); br.append(np.minimum(r,30.))
        br=np.sort(np.array(br),0); lo,hi=br[:-1],br[1:]; m=(lo+hi)/2; sh,ch=np.sinh(m),np.cosh(m)
        val=np.stack([P[:,i]*sh-a[i]*ch-be[i] for i in range(4)]); arg=np.argmax(val,0)
        V=lambda r:np.sinh(2*r)/4-r/2; Ct=lambda r:np.sinh(r)**3/3; Sx=lambda r:np.cosh(r)**3/3-np.cosh(r)
        dV,dT,dX=V(hi)-V(lo),Ct(hi)-Ct(lo),Sx(hi)-Sx(lo); v=np.zeros(3); N=np.zeros((3,4))
        for i in (1,2,3):
            k=arg==i; v[i-1]=(s.w*(dV*k).sum(0)).sum(); N[i-1,3]=3*(s.w*(dT*k).sum(0)).sum(); N[i-1,:3]=3*((s.w*(dX*k).sum(0))[:,None]*s.U).sum(0)
        phi=(sig*N[:,:3]).sum()-(a[1:]*N[:,3]).sum()-3*(be[1:]*v).sum(); return phi,v,N
J4=np.diag([1.,1,1,-1]); SST=np.linalg.cholesky((np.eye(3)+np.ones((3,3)))/2)
def standard(v,sc):
    from scipy.optimize import brentq
    k=np.array([1/np.tanh(brentq(lambda r:np.pi*(np.sinh(2*r)-2*r)-x,1e-6,20)) for x in v])
    def L_of(k):       # N=L c for the standard bubble
        L=sc(SST,k,-k)[2][:,:3]@np.linalg.inv(SST); return (L+L.T)/2
    for _ in range(60):
        f=sc(SST,k,-k)[1]-v
        if np.abs(f/v).max()<1e-7: break
        d=np.linalg.solve(L_of(k)*(k-1),f); k=1+(k-1)*np.exp(d*min(1,.4/np.abs(d).max()))
    L=L_of(k); g=(np.eye(3)+np.ones((3,3)))/2-np.outer(k,k); return k,L,-np.trace(L@g)
def mi_test(log,seed=1,n=24):
    rng=np.random.default_rng(seed); sc=Score(); U,wu=sphere(36,72); nr=500; worst=-9; eq=0
    for it in range(n):
        R=rng.uniform(.8,3.); r=(np.arange(nr)+.5)*(R+1.5)/nr; wr=np.sinh(r)**2*(R+1.5)/nr; X=np.sinh(r)[:,None,None]*U[None]; t=np.cosh(r)[:,None]*np.ones(len(U))
        lab=np.zeros(t.shape,int)
        for j in range(3+3*(it%3)):     # one, two or three balls per cell, later balls cut earlier ones
            d=rng.uniform(0,R); u=rng.normal(size=3); u/=np.linalg.norm(u); rad=rng.uniform(.3,1.4); cd=np.cosh(d)*t-np.sinh(d)*(X@u); lab[cd<np.cosh(rad)]=j%3+1
        W=wr[:,None]*wu; v=np.array([W[lab==i].sum() for i in (1,2,3)])
        if v.min()<1e-2: continue
        N=np.array([np.concatenate([3*(W[lab==i][:,None]*X[lab==i]).sum(0),[3*(W*t)[lab==i].sum()]]) for i in (1,2,3)])
        k,L,I=standard(v,sc); M=np.trace(np.linalg.solve(L,N@J4@N.T)); worst=max(worst,(M+I)/I)
        Ns=sc(SST,k,-k)[2]; eq=max(eq,abs(np.trace(np.linalg.solve(L,Ns@J4@Ns.T))+I)/I)
    log('  %d random clusters with up to three balls per cell: largest (M(E)+I(v))/I(v) = %.4f (must be <0), equality error for standard bubbles %.1e'%(n,worst,eq)); return worst<-1e-3 and eq<2e-3
def sqrtm(S): w,Q=np.linalg.eigh(S); return (Q*np.sqrt(w))@Q.T
def concavity_test(log,seed=2,n=12):
    from scipy.optimize import minimize
    rng=np.random.default_rng(seed); sc=Score(40,80); worst=-9; cnt=0
    while cnt<n:
        sig=rng.normal(size=(3,3))*rng.uniform(.3,1.5); S0=sig@sig.T
        if np.linalg.eigvalsh(S0)[0]<.02: continue
        s0=sqrtm(S0); nn=np.linalg.norm(s0,axis=1); a0=nn*rng.uniform(1.05,2.,3); b0=-np.sqrt(np.maximum(a0**2-nn**2,0))*rng.uniform(1.1,2.5,3); f0,v,N=sc(s0,a0,b0)
        if v.min()<.02*v.sum(): continue
        T=N[:,3]; R=rng.normal(size=(3,3)); Sd=R+R.T; Sd*=np.linalg.eigvalsh(S0)[0]/np.abs(np.linalg.eigvalsh(Sd)).max()
        def H(S):
            s=sqrtm(S); sl=np.linalg.norm(s,axis=1)
            def fun(z):
                a,b=sl+np.exp(z[:3]),z[3:]; p,vv,NN=sc(s,a,b); return p+a@T+3*b@v,np.concatenate([(T-NN[:,3])*np.exp(z[:3]),3*(v-vv)])
            return minimize(fun,np.concatenate([np.log(a0-nn),b0]),jac=True,method='BFGS',options=dict(gtol=1e-7*v.sum(),maxiter=300)).fun
        eps=.3; h0=f0+a0@T+3*b0@v; d=(H(S0+eps*Sd)+H(S0-eps*Sd)-2*h0)/(eps**2*abs(h0)); worst=max(worst,d); cnt+=1
    log('  %d random second differences of S -> H(S,T): largest relative value %.2e (must be <0)'%(n,worst)); return worst<0
def axis_rule(sg,a,be):
    """Angular rule for partitions symmetric about the z axis.  Panels are graded towards every angle where the radial
    integral is not smooth: directions tangent to an interface, triple points and the two poles."""
    from itertools import combinations
    S=np.append(0,sg[:,2]); A=np.append(0,a); B=np.append(0,be); brk=[0.,np.pi]
    for i,j in combinations(range(4),2):
        d=(A[i]-A[j])**2-(B[i]-B[j])**2; s=S[i]-S[j]
        if d>=0 and s!=0 and np.sqrt(d)<abs(s): c=np.sqrt(d)/abs(s); brk+=[np.arccos(c),np.arccos(-c)]
    for i,j,k in combinations(range(4),3):
        M=np.array([[S[i]-S[j],-(A[i]-A[j])],[S[i]-S[k],-(A[i]-A[k])]])
        if abs(np.linalg.det(M))>1e-12:
            x,t=np.linalg.solve(M,[B[i]-B[j],B[i]-B[k]]); q=t*t-x*x-1
            if t>0 and q>=0: brk.append(np.arctan2(np.sqrt(q),x))
    brk=np.unique(brk); g,w=np.polynomial.legendre.leggauss(10); grade=np.concatenate([[0],.5*.2**np.arange(11,-1,-1.)]); grade=np.concatenate([grade,1-grade[-2::-1]]); th=[]; W=[]
    for lo,hi in zip(brk[:-1],brk[1:]):
        e=lo+(hi-lo)*grade; m=np.diff(e)[:,None]; t=e[:-1,None]+m*(g+1)/2; th.append(t.ravel()); W.append((w/2*m*np.sin(t)).ravel())
    th=np.concatenate(th); W=np.pi*np.concatenate(W); z=0*th
    return np.concatenate([np.stack([c*np.sin(th),z,np.cos(th)],-1) for c in (1,-1)]),np.concatenate([W,W])
def ring_model_test(log,seed=3,n=40):
    """second derivative of Phi in H^3 along planar directions against the exact planar form; also N=L_E c"""
    rng=np.random.default_rng(seed); sc=Score(8,8); worst=0; wn=0
    for it in range(n):
        e=[1.,1+rng.uniform(.5,2)]; e.append(e[1]+rng.uniform(.5,2)); om=rng.dirichlet([3,3,3]); X=rng.uniform(.3,.8,3); cen=rng.uniform(.3,.8)/e[1]; e=[z*cen for z in e]
        R,D=ring_form(e,list(om),list(X),0.,1.); z=rng.normal(size=9); S=sum(om/X); th=om/X/S
        E=[(q,1/q) for q in e]; p=[sum(om[i]*E[i][c] for i in range(3)) for c in (0,1)]; V=[[p[c]+X[k]*(E[k][c]-p[c]) for c in (0,1)] for k in range(3)]
        ell=[]                      # ell_i=s_i-s_m, zero on V_jV_k, -1 at p, light-cone coefficients (c0,c1,b)
        for i in range(3): j,k=[y for y in range(3) if y!=i]; ell.append(np.linalg.solve(np.array([[*V[j],-1.],[*V[k],-1.],[*p,-1.]]),[0,0,-1.]))
        f=[]                        # first variation of the same four scores, d_i=(psi+S chi_i)/S
        Zh=[(E[k][0]-p[0],E[k][1]-p[1]) for k in range(3)]; g=lambda k,i,j,Y:np.array([Zh[k][0]*Y[1][0]-Zh[k][1]*Y[0][0],Zh[k][0]*Y[1][1]-Zh[k][1]*Y[0][1]])/(om[i]*om[j])
        Y=np.array([[z[2]+z[8],z[3]],[z[4],z[2]-z[8]]]); c01=np.append(g(2,0,1,Y),z[6]); c31=np.append(-g(0,1,2,Y),z[7]); psi=np.array([z[0],z[1],z[5]]); ch1=-th[0]*c01-th[2]*c31
        f=[psi/S+c for c in (ch1+c01,ch1,ch1+c31)]
        conv=lambda c:(-(c[0]-c[1]),-(c[0]+c[1]),c[2])   # c0(t+x)+c1(t-x)-b = sigma x - a t - b  with sigma=c0-c1, a=-(c0+c1)
        sc4=lambda ep:[ell[i]+ep*f[i] for i in range(3)]
        def Phi(ep):
            l=sc4(ep); rel=[l[0]-l[1],l[2]-l[1],-l[1]]; sg=np.zeros((3,3)); a=np.zeros(3); b=np.zeros(3)
            for q in range(3): sg[q,2]=rel[q][0]-rel[q][1]; a[q]=-(rel[q][0]+rel[q][1]); b[q]=rel[q][2]
            sc.U,sc.w=axis_rule(sg,a,b); return sc(sg,a,b),sg,a
        rd=[f[0]-f[1],f[2]-f[1],-f[1]]
        def dPhi(ep): _,vv,NN=Phi(ep)[0]; return sum((rd[g][0]-rd[g][1])*NN[g,2]+(rd[g][0]+rd[g][1])*NN[g,3]-3*rd[g][2]*vv[g] for g in range(3))
        (P0,v,N),sg,a=Phi(0); h=1e-3*min(1,1/np.abs(np.array(f)).max()); d2=(8*(dPhi(h)-dPhi(-h))-(dPhi(2*h)-dPhi(-2*h)))/(12*h)
        q=lambda u,w:(u[0]*w[1]+u[1]*w[0])/2-1; Fu=3*v[2]; tot=0; LE=np.zeros((4,4)); gam=f+[np.zeros(3)]     # the unbounded cell is the one opposite to the middle point
        for i in range(3):
            j,k=[y for y in range(3) if y!=i]; w=Fu*th[i]*(q(V[j],V[j])+q(V[k],V[k])+q(V[j],V[k]))/3; c=f[i]; tot+=w*4*c[0]*c[1]; LE[i,3]=LE[3,i]=w; c=f[j]-f[k]; w=Fu*th[j]*th[k]*D[i]; tot+=w*4*c[0]*c[1]; LE[j,k]=LE[k,j]=w
        W=z@np.array(R)@z/S**2; worst=max(worst,abs((d2+tot)/Fu-W)/(abs(d2/Fu)+abs(W)))
        L=np.diag(LE.sum(1))-LE; c=np.column_stack([sg,a]); wn=max(wn,np.abs(L[np.ix_([0,2,3],[0,2,3])]@c-N).max()/np.abs(N).max())
    log('  %d random rings in H^3: planar form against the derivative of the exact gradient of Phi, relative error %.1e.  N=L_E c, relative error %.1e'%(n,worst,wn)); return worst<1e-6 and wn<1e-9

