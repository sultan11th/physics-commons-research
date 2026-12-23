# compares the error bounds used by verify.py with true errors. not part of the proof. run from the folder of verify.py: python3 -I src/audit.py [stability|trial]
import sys,os,json; sys.path.insert(0,os.getcwd()); sys.dont_write_bytecode=True
import verify as V, numpy as np
rng=np.random.default_rng(5); PI=np.pi; ALL=True; leg=np.polynomial.legendre.leggauss
def rec(name,err,bound):
    global ALL
    q=float(np.max(np.asarray(err)/np.asarray(bound))); ALL&=bool(q<=1); print('%-82s largest error/bound %.3g  %s'%(name,q,'ok' if q<=1 else 'VIOLATED'),flush=True)
def mfac(p):
    """Lemma 3 with the factors used in the code: integrands at complex points against the reference point"""
    ph=(np.arange(64)+.5)*2*PI/64
    for kind in 'rt':
        w=0.;cnt=0
        for _ in range(3000):
            r=np.exp(rng.uniform(-4,5)); th=rng.uniform(0,PI); wr=p.w(r); h=rng.uniform(.05,.3)*(wr if kind=='r' else wr/r); rho=rng.choice(V.RHOS[:8])
            M=float(np.ravel(V.Mfac(kind,np.array([h]),np.array([r]),np.array([wr]),rho))[0])
            if not np.isfinite(M): continue
            cnt+=1; f=rng.uniform(0,2*PI,24); d=h*((rho+1/rho)/2*np.cos(f)+1j*(rho-1/rho)/2*np.sin(f)); rr,tt=(r+d,th+0*d) if kind=='r' else (r+0*d,th+d)
            s=np.exp(rng.uniform(-4,5)); a=rng.uniform(0,PI); zs,Rs=s*np.cos(a),s*np.sin(a)
            def Q(z,R):
                G=zs*zs+Rs*Rs+z*z+R*R+p.C+p.lam*(zs*z+Rs*R*np.cos(ph)[:,None]); return G,G-p.lam*(zs-p.al)*(z-p.al)
            G,PQ=Q(rr*np.cos(tt),rr*np.sin(tt)); G0,P0=Q(np.array([r*np.cos(th)]),np.array([r*np.sin(th)])); w=max(w,(abs(G0*P0/(G*PQ))/M).max(),(abs(G0*G0/(G*G))/M).max())
        rec('complex displacement factor, coordinate %s, %d cases'%(kind,cnt),w,1.)
def stability():
    P=json.load(open('cert_stability.json')); pr={}; r1=np.random.default_rng(6); pick=lambda S:np.unique(np.r_[0:6,r1.integers(0,len(S),24),len(S)-1])
    res=V.supersolution(P,P,.998,'full',lambda *a:None,pick,probe=pr); print('verifier accepts the sampled cells:',res); p,gs,tc,par,cF,S=(pr[k] for k in ('p','gs','tc','par','cF','S')); n=P['n']; nt=P['nt']; mfac(p)
    def rule(x,w):               # contributions of all cells for a given one dimensional rule
        r,t=V.nodes(tc,x); rm,hr,tm,ht=V.mids(tc); T=V.Tv(nt,x); F=np.einsum('cab,ai,bj->cij',cF,T,T).reshape(len(tc),-1); W=(hr*ht)[:,None]*np.outer(w,w).ravel()*r*r*np.sin(t)*F; z,R=r*np.cos(t),r*np.sin(t)
        A=[gs[k].at(par,r,t)*W*((z-p.al)**2 if k==0 else R*R) for k in (0,1)]
        def ev(zs,Rs): K=V.kern(p,zs,Rs,z,R); return [(K[k]*A[k]).sum(1) for k in (0,1)]
        return ev
    x,w=leg(12); lo=rule(*leg(P['ng'])); hi=rule(np.r_[x/2-.5,x/2+.5],np.r_[w,w]/2); rm,_,tm,_=V.mids(tc); zc,Rc=rm*np.cos(tm),rm*np.sin(tm); q=[0.,0.]; qi=[0.,0.]; D=V.dct(n)
    for j in range(len(S)):
        r=rng.uniform(S[j,0],S[j,1]); t=rng.uniform(S[j,2],S[j,3]); zs,Rs=r*np.cos(t),r*np.sin(t); a,b=lo(zs,Rs),hi(zs,Rs); Kc=V.kern(p,zs,Rs,zc,Rc)
        m=[v[0] for v in V.mids(S[j:j+1])]; X=V.Tv(n,np.array([(r-m[0])/m[1]])); Y=V.Tv(n,np.array([(t-m[2])/m[3]]))
        for k in (0,1):
            q[k]=max(q[k],((abs(a[k]-b[k])-1e-13*b[k])/(pr['ec'][k]*Kc[k])).max()); h=pr['H'][k].reshape(len(S),n,n)[j]; In=(X.T@(D@h@D.T)@Y)[0,0]; qi[k]=max(qi[k],(abs(In-a[k].sum())-1e-11*h.max())/(pr['eps'][j]*h.max()))
    for k in (0,1):
        rec('Gauss error on each cell, sector %d, %d points s, %d cells'%(k,len(S),len(tc)),q[k],1.); rec('interpolation in s at random points, sector %d'%k,qi[k],1.)
    # part beyond R2 at the largest |s| of the core range
    x,w=leg(40); u=np.linspace(0,12,25); th=(np.arange(18)[:,None]+(x+1)/2).ravel()*PI/18; wt=np.tile(w,18)*PI/36; lr=(u[:-1,None]+.5*(x+1)/2).ravel(); wr=np.tile(w,24)*.25; r=pr['R2']*np.exp(lr)[:,None]; j=(th//(PI/18)).astype(int); Rm=S[:,1].max()
    for k in (0,1):
        gam=np.einsum('jb,bj->j',gs[k].g[j],V.Tv(n,(th-(j+.5)*PI/18)/(PI/36))); z,R=r*np.cos(th),r*np.sin(th); f=p.f(r+0*z,th+0*z); b=0
        for a in np.linspace(.01,PI-.01,9): b=max(b,(V.kern(p,Rm*np.cos(a),Rm*np.sin(a),z,R)[k]*(gam*(r/gs[k].R)**-gs[k].b)/f*((z-p.al)**2 if k==0 else R*R)*r**3*np.sin(th)*wr[:,None]*wt).sum())
        rec('part beyond R2, sector %d'%k,b,pr['far'][k])
    # scaling step: direct sums at large |s| against the bound in theta (the part beyond R2 is left out, it is below the bound)
    for k in (0,1):
        ts,h,e=pr['tail%d'%k]; w_=0; cf=(h+e)@D.T
        for sg in (400.,900.,4000.):
            for i in range(0,18,2):
                y=rng.uniform(-1,1); a=(i+.5+y/2)*PI/18; w_=max(w_,hi(sg*np.cos(a),sg*np.sin(a))[k].sum()*(sg/gs[k].R)**gs[k].b/(cf[i]@V.Tv(n,np.array([y])))[0])
        rec('scaling step, sector %d, |s| = 400, 900, 4000'%k,w_,1.)
def trial():
    P=json.load(open('cert_instability.json')); pr={}; V.trial_value(P,None,lambda *a:None,probe=pr); p,c,e=pr['p'],pr['c'],pr['e']; nx,nb=pr['C_'].shape[1:]; zc,Rc=pr['zc'],pr['Rc']
    def rule(x,w):
        r,t=V.nodes(c,x); xm,hx,tm,ht=V.mids(c); xi=(pr['sg'][:,None]*r-pr['x0'][:,None])/pr['hw']; h=np.einsum('cab,acp,bcp->cp',pr['C_'],np.cos(np.arange(nx)[:,None,None]*np.arccos(np.clip(xi,-1,1))),np.cos(np.arange(nb)[:,None,None]*t),optimize=True)
        W0=(hx*ht)[:,None]*np.outer(w,w).ravel()*np.sin(t)**3*h; s=np.exp(r); return s*np.cos(t)+p.A,s*np.sin(t),W0*np.exp(2.25*r),(W0*h*2*PI**2*np.sqrt(2*p.d*np.cosh(r)+2*p.a*(1-p.a)*np.cos(t))).sum()
    A=rule(*leg(6)); B=rule(*leg(14)); q=0; f=lambda z0,R0,A:(V.kern1(p,z0,R0,A[0],A[1],A[0]**2+A[1]**2)*A[2]).sum(1)
    for i in rng.integers(0,len(c),150):
        th=rng.uniform(0,PI); s=np.exp(rng.uniform(-12,12)); z0,R0=(zc[i],Rc[i]) if i%2 else (s*np.cos(th)+p.A,s*np.sin(th)); a,b=f(z0,R0,A),f(z0,R0,B); q=max(q,((abs(a-b)-1e-13*abs(b))/(e*V.kern1(p,z0,R0,zc,Rc,zc**2+Rc**2))).max())
    rec('trial charge: Gauss error on each cell, 150 points s, %d cells'%len(c),q,1.); rec('trial charge: error of D',max(0,abs(A[3]-B[3])-1e-12*B[3]),pr['eD'])
if __name__=='__main__':
    m=sys.argv[1] if len(sys.argv)>1 else 'all'
    if m!='trial': stability()
    if m!='stability': trial()
    print('ALL BOUNDS HOLD' if ALL else 'A BOUND IS VIOLATED'); sys.exit(0 if ALL else 1)
