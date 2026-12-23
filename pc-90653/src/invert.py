# Kohn-Sham inversion of rho(r)/2 = N exp(-r^2-u)/Z for a closed-shell occupation, then exact exchange
import numpy as np, sys, time
sys.path.insert(0,sys.argv[1])
from exx import exch
from scipy.linalg import eigh
REF=(2,3)
U=1/(144*np.pi**3)
def bump(r,A):
    s=(r-1.25)/0.7; o=np.zeros_like(r); m=abs(s)<1; o[m]=A*np.exp(1-1/(1-s[m]**2)); return o
def kin(R,n):
    i=np.arange(1,n); d=i[:,None]-i[None,:]; s=i[:,None]+i[None,:]
    with np.errstate(divide='ignore'):
        T=(np.pi/R)**2/4*(-1.)**d*(1/np.sin(np.pi*d/(2*n))**2-1/np.sin(np.pi*s/(2*n))**2)
    T[np.diag_indices(n-1)]=(np.pi/R)**2/4*((2*n*n+1)/3-1/np.sin(np.pi*i/n)**2)
    return T
def go(c0,A,R,dens):
    n=int(R*max(dens*c0/np.pi,12)); h=R/n; r=h*np.arange(1,n); T=kin(R,n)
    w=np.exp(-r*r-bump(r,A)); w/=(4*np.pi*r*r*w).sum()*h
    v=-.5*c0**2*np.exp(-2*(r*r+bump(r,A))/3); mu=0.
    nl=[]; l=0
    while True:
        e=eigh(T+np.diag(v+l*(l+1)/(2*r*r)),eigvals_only=True); k=int((e<mu).sum())
        if k==0: break
        nl.append(k); l+=1
    N=sum((2*l+1)*k for l,k in enumerate(nl))
    k0=(6*np.pi**2*N*w)**(1/3)
    v=-.5*k0**2; far=N*w*r**0<.3; 
    ph=0.5*r*r; j=np.argmax(far); v=np.where(far,v[j]+ph-ph[j],v)
    tgt=4*np.pi*r*r*N*w
    last=None
    for it in range(60):
        q=np.zeros(n-1); chi=np.zeros((n-1,n-1)); H=-1e9;Lu=1e9; g=[]
        for l in range(len(nl)+1):
            e,u=eigh(T+np.diag(v+l*(l+1)/(2*r*r))); u=u/np.sqrt(h); k=nl[l] if l<len(nl) else 0
            Lu=min(Lu,e[k])
            if k==0: continue
            H=max(H,e[k-1]); o=u[:,:k]; q+=(2*l+1)*(o*o).sum(1); g.append(o)
            for a in range(k):
                M=u[:,a:a+1]*u[:,k:]; chi+=-2*(2*l+1)*(M/(e[k:]-e[a]))@M.T
        err=(q-tgt)
        res=abs(err).sum()*h; 
        if it and res<1e-9*N: break
        # Newton step in relative density, Tikhonov regularised
        s=1/np.sqrt(tgt+1e-9); B=s[:,None]*chi*h*s[None,:]   # unknown y = dv/s
        lam=1e-9*np.linalg.norm(B,2)
        W,X=np.linalg.eigh(-B); y=X@((W/(W*W+lam**2))*(X.T@(s*err)))
        dv=s*y; m=abs(dv).max(where=tgt>1e-6,initial=0); cap=0.1*c0*c0/ (1+0*it)
        dv=np.clip(dv,-cap,cap); v=v+dv
    if Lu<=H: print('A %.4f N %d gap %.4f skipped, occupation is not the ground state'%(A,N,Lu-H),flush=True); return
    if 'SAVE' in __import__('os').environ:   # potential on the grid r_i=i R/n, checked without the Newton search
        import json; json.dump(dict(N=N,R=R,n=n,occupation=nl,v=[float('%.15g'%q) for q in v]),open(__import__('os').environ['SAVE']+'/N%d.json'%N,'w'))
    Es=[]
    for f in REF:                       # sine interpolation of the orbitals to an f times finer grid
        nf=f*n; hf=R/nf; rf=hf*np.arange(1,nf)
        S=2/n*np.sin(np.pi*np.outer(np.arange(1,nf),np.arange(1,n))/nf)@np.sin(np.pi*np.outer(np.arange(1,n),np.arange(1,n))/n)
        Es.append(exch(rf,hf,np.array([(S@o)@(S@o).T for o in g]))[0])
    E=(Es[-1]*(REF[-1]/REF[-2])**4-Es[-2])/((REF[-1]/REF[-2])**4-1)   # h^4 extrapolation
    k=(6*np.pi**2*N*w)**(1/3); Wt=4*np.pi*r*r*h
    lda=-(Wt*k**4).sum()/(8*np.pi**3)
    dl=np.gradient(np.log(k),h,edge_order=2) if A else -2*r/3
    G=(Wt*(k*dl)**2).sum()
    if A:   # fine quadrature for the gradient integral
        rr=np.linspace(1e-6,R,200001); b=bump(rr,A); kk=np.interp(0,[0],[1])*np.exp(-(rr*rr+b)/3); kk*=k[n//4]/np.exp(-(r[n//4]**2+bump(r,A)[n//4])/3)
        G=np.trapezoid(4*np.pi*rr**2*np.gradient(kk,rr)**2,rr)
    print(' '.join('%d:%.5f'%z for z in zip(REF,Es)),'A %.4f N %d lmax %d n %d it %d resid/N %.1e gap %.4f Ex %.6f LDA %.6f coef %.4f  dE/N %.6f'%(A,N,len(nl)-1,n,it,res/N,Lu-H,E,lda,(E-lda)/(U*G),(E-lda)/N),flush=True)
    return N,E,lda,G
if __name__=="__main__":
    A=float(sys.argv[2]);R=float(sys.argv[3]);d=float(sys.argv[4])
    if "R" in __import__("os").environ: REF=tuple(int(q) for q in __import__("os").environ["R"].split(","))
    for c in sys.argv[5:]: t=time.time(); go(float(c),A,R,d); print('   sec %.1f'%(time.time()-t))
