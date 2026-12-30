# ansatz-free trust-region SLP; violations measured on a fine grid (800 points per slot spacing) and refined at every dip
# usage (from out/, best found in a search, NOT certified, no upper delay limit imposed): python3 src/ansatz_free_search.py N fam 0 SECONDS
import numpy as np, sys, time
from scipy.optimize import linprog
from scipy.special import ellipk, ellipj
T=a=.9; L=0.033621045635933905; m0=0.26318897653795653
N=int(sys.argv[1]); mode=sys.argv[2]; seed=int(sys.argv[3]); tmax=float(sys.argv[4]); n=2*N
rng=np.random.default_rng(seed); G=32*N; tu=2*np.pi*(np.arange(G)+.5)/G; Eu=np.exp(-1j*N*tu)
def ev(x,th):
    nd,wp,wm,eta=x[:n]/N,x[n:2*n]/N,x[2*n:3*n]/N,x[-1]/N
    y=(th[:,None]-nd[None])/2; C=1/np.tan(y); Q=.5*(1+C*C)
    return wp,wm,C,Q,C@wp+eta,C@wm-eta,-.5*(Q@(wp+wm))
def margins(x,th):
    wp,wm,C,Q,xp,xm,cp=ev(x,th); s=xp+xm; d=xp-xm; p=d*d/(s*s+4)
    return p-1,1/T-p,-cp/(1+s*s/4)/N-a
def slot(x,jac=False):
    wp,wm,C,Q,xp,xm,cp=ev(x,tu); D=1j*(xp+xm)+2; d=xp-xm; r=np.sqrt(T)*1j; tN=np.mean(r*d/D*Eu); v=.5-abs(tN)**2
    if not jac: return v
    z=np.zeros_like(C); o=np.ones((G,1)); A=np.hstack([Q*wp,C,z,o])/N; B=np.hstack([Q*wm,z,C,-o])/N
    dt=r*((A-B)/D[:,None]-(1j*d/D**2)[:,None]*(A+B)); return v,-2*np.real(np.conj(tN)*(Eu@dt/G))
def jacs(x,th):
    wp,wm,C,Q,xp,xm,cp=ev(x,th); s=xp+xm; d=xp-xm; den=s*s+4; c=s/2; z=np.zeros_like(C); o=np.ones((len(th),1))
    A=np.hstack([Q*wp,C,z,o])/N; B=np.hstack([Q*wm,z,C,-o])/N; ds=A+B; dd=A-B
    dp=(2*d/den)[:,None]*dd-(2*s*d*d/den**2)[:,None]*ds
    dcp=np.hstack([-.5*Q*C*(wp+wm),-.5*Q,-.5*Q,z[:,:1]])/N
    return dp,-dp,(-dcp/(1+c*c)[:,None]+(c*cp/(1+c*c)**2)[:,None]*ds)/N
FG=800; tf=2*np.pi*(np.arange(FG*N)+.5)/(FG*N); chunks=np.array_split(tf,max(1,N//2))
def fine(x):
    """dips located on the grid, then moved to the true local minimum by three Newton/parabola steps and evaluated there"""
    M=[np.concatenate(z) for z in zip(*[margins(x,q) for q in chunks])]; out=[]; v=[]
    H=2*np.pi/(FG*N)
    for f_,g in enumerate(M):
        i=np.where((g<np.roll(g,1))&(g<=np.roll(g,-1))&(g<.03+3/N**2))[0]; t=tf[i].copy(); h=H; best=g[i].copy(); tb=t.copy()
        for _ in range(3):
            A,B,C=[margins(x,t+e)[f_] for e in (-h,0,h)]; q=A-2*B+C
            st=np.where(q>0,.5*h*(A-C)/np.where(q>0,q,1),0); t=t+np.clip(st,-h,h); h/=3
            val=margins(x,t)[f_]; b=val<best; best[b]=val[b]; tb[b]=t[b]
        out.append(tb); v.append(max(0,-min(best.min() if len(best) else 1,g.min()))*N*N)
    return v,out,M[2].max()+a
D=lambda x:N*N*(1/37-(lambda k:(1-k)/(1+k))(2/(x[n:3*n].sum()/N)))
MU=4.
def merit(x):
    v,o,lm=fine(x); s=max(0,-slot(x)); return D(x)+MU*(sum(v)+s),v,s,o,lm
j=np.arange(N); f=lambda t:2*np.arcsin(np.sqrt(m0)*ellipj(2*ellipk(m0)/np.pi*t,m0)[0])
P=2*np.pi*j/N; Pq=P+np.pi/N
if mode=="pred": p1,p2=f(P),f(Pq)
elif mode=="two": p1,p2=1.1*np.sin(2*P),1.1*np.sin(2*Pq)
elif mode=="blas":                     # one-zero deformation of Zhang and Cui, alpha=8/15
    g=lambda t:2*np.angle(1+8/15*np.exp(1j*t)); p1,p2=g(P),g(Pq)
else: p1,p2=[sum(rng.normal()*np.sin(k*q+rng.uniform(0,6.28))/k for k in (1,2,3)) for q in (P,Pq)] if False else (lambda A,B:(sum(A[k]*np.sin((k+1)*P+B[k])/(k+1) for k in range(3)),sum(A[k]*np.sin((k+1)*Pq+B[k])/(k+1) for k in range(3))))(rng.normal(size=3)*1.1,rng.uniform(0,6.28,3))
if mode=='check':
    for fn in sys.argv[5:]:
        y=np.load(fn); c=merit(y); print(fn.split('/')[-1],'D/L=%.4f true viol*N^2 (T floor, |t|<=1, delay)='%(D(y)/L),['%.1e'%q for q in c[1]],'merit/L=%.4f'%(D(y)/L+MU*sum(c[1])/L))
    sys.exit()
x=np.concatenate([N*P+p1,N*P+np.pi+p2,np.full(N,1/a),np.zeros(n),np.ones(N),[0.]])
if mode=="fam":
    sys.path.insert(0,'src')
    import importlib.util as iu
    sp=iu.spec_from_file_location('fam','src/limit_and_family.py'); F=iu.module_from_spec(sp); sp.loader.exec_module(F)
    from scipy.optimize import brentq
    mm=brentq(lambda m:F.build(N,m,.02)['tN2']-.5,.1,.6,xtol=1e-6)
    ff=np.fft.rfft(F.phi(mm,F.tg))/F.M; kk=np.arange(64)
    e=lambda th,g:2*np.real(np.exp(1j*np.outer(th,kk))@g[:64])-g[0].real
    p=P.copy()
    for _ in range(60): p=P+e(p,ff)/N
    h=e(p,ff*np.arange(len(ff))); ep=a*a*h*h/(4*F.q)+.02; aa=a+ep.mean()/N**2; k=2*T*aa/(T+aa*aa); d=k/aa-1
    w=1/(a+ep/N**2); w/=w.sum()
    Fc=lambda t:(w/np.tan((t-p)/2)).sum()
    pp=np.append(p,p[0]+2*np.pi); qn=np.array([brentq(Fc,pp[i]+1e-9,pp[i+1]-1e-9,xtol=1e-14) for i in range(N)])
    mu=np.array([(w*.5/np.sin((t-p)/2)**2).sum()*2/N for t in qn]); lq=mu*k/(1-d)
    x=np.concatenate([N*p,N*qn,N*w*(1+d)/k,np.zeros(n),1/lq,[0.]])
    c0=merit(x); print(f"start family: D={c0[0]/L:.4f}*L viol*N^2={sum(c0[1]):.1e} slotviol={c0[2]:.1e}")
if seed: x[:n]+=.05*rng.normal(size=n)
t0=time.time(); tr=.02 if mode=='fam' else .2; cur=merit(x); it=0; hist=[]
while time.time()-t0<tmax and tr>1e-6:
    it+=1; _,v,s,o,lm=cur; rows=[];rhs=[]; nv=x.size
    for f_ in range(3):
        base=np.concatenate([o[f_]+e for e in (0,-.12/N,.12/N,-.4/N,.4/N)]+[tf[::FG//10]])
        g=margins(x,base)[f_]; keep=g<.25; pts=base[keep]
        J=jacs(x,pts)[f_]; S=np.zeros((len(pts),4)); S[:,f_]=-1/N**2
        rows.append(np.hstack([-J,S])); rhs.append(g[keep])
    sv,sg=slot(x,True); rows.append(np.concatenate([-sg,[0,0,0,-1]])[None]); rhs.append([sv])
    k=2/(x[n:3*n].sum()/N); cD=N*N*2/(1+k)**2*(-k*k/2)/N
    c=np.concatenate([np.zeros(n),np.full(2*n,cD),[0],np.full(4,MU)])
    # weights enter D with factor N^2, so give them a smaller box
    box=np.concatenate([np.full(n,tr),np.full(2*n,tr/3),[tr]])
    r=linprog(c,A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=[(-b,b) for b in box]+[(0,None)]*4,method='highs')
    if r.x is None: tr/=3; continue
    pred=cur[0]-(D(x)+r.fun); xn=x+r.x[:nv]; new=merit(xn); act=cur[0]-new[0]
    if act>.1*pred and act>0: x,cur=xn,new; tr=min(.3,tr*(1.6 if act>.6*pred else 1))
    else: tr/=2.5
    if pred<1e-6: break
print(f"N={N} {mode} seed={seed} N2D={D(x):.5f} ratio={D(x)/L:.4f} merit_ratio={cur[0]/L:.4f} viol*N^2={sum(cur[1]):.1e} slotviol={cur[2]:.1e} lmax={cur[4]:.3f} eta={x[-1]:.3f} it={it} tr={tr:.1e} t={time.time()-t0:.0f}s")
np.save(f"runs/slpr_N{N}_{mode}{seed}.npy",x)
