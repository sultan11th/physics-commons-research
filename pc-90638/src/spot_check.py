# independent spot check of T_k g <= nu g: original unshifted formulas, phi integral done numerically, true f. run from the folder of verify.py: python3 -I src/spot_check.py
import json,numpy as np,importlib.util,sys
s=importlib.util.spec_from_file_location('v','verify.py');v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
P=json.load(open('cert_stability.json'));m=.08;a=1/1.08;A=1/2.08;al=.06;p=v.Model(P['m'],P['alpha'],P['eta'])
c=v.grid_edges(p,P['kappa'],p.A,25.,P['Rfar'],18);nc=(c[:,0]<25).sum(); g=[v.G(c,nc,25.,2.2,18,10,np.array(P['core%d'%k]),np.array(P['gamma%d'%k])) for k in (0,1)]
def eta(s,q):
    S=np.linalg.norm(s,axis=-1);Q=np.linalg.norm(q,axis=-1);t=(S-Q)/(S+Q);u=(s*q).sum(-1)/(S*Q); Y=t*(.98-1.31*u+1.87*u*u)+t**3*(1.75+1.75*u-.49*u*u); return .5*(1+Y/np.sqrt(1+Y*Y))
def L(s,q): return 2*np.pi**2*np.sqrt(m*(m+2)/(m+1)**2*((s*s).sum(-1)+(q*q).sum(-1))+2*m/(m+1)**2*(s*q).sum(-1))
rng=np.random.default_rng(5); s=rng.normal(size=(50,3));q=rng.normal(size=(50,3)); print("partition",abs(eta(s,q)+eta(q,s)-1).max())
gx,gw=np.polynomial.legendre.leggauss(6)
def comp(a0,b0,n): e=np.linspace(a0,b0,n+1);h=(e[1]-e[0])/2;return ((e[:-1]+h)[:,None]+h*gx).ravel(),np.tile(h*gw,n)
x,wx=comp(-7,9.5,70);th,wt=comp(0,np.pi,24);X,T=np.meshgrid(np.exp(x),th,indexing='ij');W=np.outer(wx*np.exp(3*x),wt*np.sin(th)); zp=X*np.cos(T);R=X*np.sin(T); ez=np.array([0,0,1.]); t=np.stack([R,0*R,zp-A],-1); f=L(t,ez)*eta(t,ez)
def geval(k,r,th):
    o=np.empty(r.size);r=r.ravel();th=th.ravel()
    j=np.empty(r.size,int)
    for i in range(r.size): j[i]=np.where((c[:,0]<=r[i])&(c[:,1]>=r[i])&(c[:,2]<=th[i]+1e-12)&(c[:,3]>=th[i]-1e-12))[0][0] if r[i]<c[-1,1] else len(c)-1-(17-min(17,int(th[i]/np.pi*18)))
    return g[k].at(j,r[:,None],th[:,None])[:,0]
G_=[geval(k,X,T).reshape(X.shape) for k in (0,1)]; ph=2*np.pi*(np.arange(64)+.5)/64
for r0,t0 in ((.2,.3),(1.,1.),(3.,2.5),(20.,.7),(60.,1.5)):
    s=np.array([r0*np.sin(t0),0,r0*np.cos(t0)-A]); out=[]
    acc=[0,0]
    for f_ in ph:
        tv=np.stack([R*np.cos(f_),R*np.sin(f_),zp-A],-1); D=s@s+(tv*tv).sum(-1)+1+2*a*(tv@s+s[2]+tv[...,2]); z0=s[2]+A
        acc[0]=acc[0]+(1/(D-2*a*(z0-al)*(zp-al))-1/D)*(zp-al)/(z0-al); acc[1]=acc[1]-np.cos(f_)/D*R/(s[0])
    for k in (0,1): out.append((acc[k]*2*np.pi/64*G_[k]/f*W).sum()/geval(k,np.array([r0]),np.array([t0]))[0])
    print((r0,t0),np.round(out,5))
