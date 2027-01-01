import sys
exec(open('src/num_part.py').read())
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1])); sc=Score(48,96); out=[]
def opt(c,v,b):
    fun=lambda z:(lambda r:(r[0]-3*z@v*0,3*(r[1]-v)))(sc(c[:,:3],c[:,3],-z))
    def f2(z): p,vv,N=sc(c[:,:3],c[:,3],-z); Phi=p; return Phi-3*z@v,3*(vv-v)
    r=minimize(f2,b,jac=True,method='BFGS',options=dict(gtol=1e-6*v.min(),maxiter=200)); return r.x,sc(c[:,:3],c[:,3],-r.x)
for it in range(int(sys.argv[2])):
    v=np.exp(rng.uniform(-2.5,3.,3)); k,L,I=standard(v,sc); K=np.linalg.inv(L)
    # start: three far balls or random sites
    s=rng.normal(size=(3,3))*rng.uniform(.2,2.); c=np.column_stack([s,np.sqrt((s**2).sum(1)+rng.uniform(.3,2,3))]); 
    if it%3==0: d=rng.normal(size=3); c[2,:3]=(c[0,:3]+c[1,:3])/3; c[2,3]=(c[0,3]+c[1,3])/3
    b=np.sqrt(np.maximum(c[:,3]**2-(c[:,:3]**2).sum(1),0))*1.3; tr=[]
    for n in range(60):
        b,(p,vv,N)=opt(c,v,b)
        if np.abs(vv/v-1).max()>1e-2: tr.append(None); break
        M=np.trace(K@N@J4@N.T); tr.append((M+I)/I); cn=K@N
        # recentre: boost so that sum of moments is at rest
        t=cn.sum(0); t=t/np.sqrt(t[3]**2-(t[:3]**2).sum()); B=np.eye(4); B[:3,:3]+=np.outer(t[:3],t[:3])/(1+t[3]); B[:3,3]=B[3,:3]=-t[:3]; B[3,3]=t[3]
        cn=cn@B.T; cn=.5*c+.5*cn if n<3 else cn
        if np.abs(cn-c).max()<1e-5*np.abs(c).max(): c=cn; break
        c=cn
    g=c@J4@c.T; gs=(np.eye(3)+1)/2-np.outer(k,k); print(it,v.round(2),'steps',len(tr),'start',tr[0],'end',tr[-1],'max',max([x for x in tr if x is not None] or [9]),'gram err',np.abs(g/gs-1).max().round(4),flush=True)
