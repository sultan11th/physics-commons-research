# builds cert_stability.json: coarse linear solve + one Nystrom step. usage: python3 -I src/make_cert.py . verify.py 0.9905
import sys, json, numpy as np, importlib.util, time
od=sys.argv[1]; vf=sys.argv[2]; TG=float(sys.argv[3])
s=importlib.util.spec_from_file_location('v',vf);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
P=dict(m='2/25',alpha='3/50',eta=[['0.98','-1.31','1.87'],['1.75','1.75','-0.49']],b='2.2',R=25,Rd=400,Rfar=40000,kappa=.24,nang=18,n=10,nt=6,ng=8)
p=v.Model(P['m'],P['alpha'],P['eta']); b=float(P['b']); PI=np.pi
x,w=np.polynomial.legendre.leggauss(48); th=PI/2*(x+1); wt=w*PI/2; y=np.arange(-9,9,.04); u=np.cos(th)
Y=sum(c*u**j for r in p.c for j,c in enumerate(r)); F=1/(2*PI**2*np.sqrt(p.d)*.5*(1+Y/np.sqrt(1+Y*Y)))
Kt=[0,0]
for t in y:
    k=v.kern(p,u[:,None],np.sin(th)[:,None],np.exp(t)*u[None],np.exp(t)*np.sin(th)[None],0.)
    for i in (0,1): Kt[i]=Kt[i]+k[i]*np.exp((4-b)*t)*.04*(F*wt*np.sin(th)*(u**2 if i==0 else np.sin(th)**2))[None]
fine=v.grid_edges(p,P['kappa'],p.A,P['R'],P['Rfar'],P['nang']); fc=fine[fine[:,0]<P['R']]
nc=5; cc=v.grid_edges(p,.3,p.A,P['R'],P['Rfar'],14); core=(cc[:,0]<P['R']).sum(); tc,par=v.refine(p,cc,5,1e-3); gx,gw=np.polynomial.legendre.leggauss(5)
rt,tt=v.nodes(tc,gx); _,hr,_,ht=v.mids(tc); W0=(hr*ht)[:,None]*np.outer(gw,gw).ravel()[None]*rt**2*np.sin(tt)/p.f(rt,tt); zt=rt*np.cos(tt);Rt=rt*np.sin(tt); W=[W0*(zt-p.al)**2,W0*Rt**2]
def app(rs,ts,vecs):  # sum over t nodes
    o=[np.empty(rs.size) for _ in vecs]; z=(rs*np.cos(ts)).ravel();R=(rs*np.sin(ts)).ravel()
    for i in range(0,z.size,16):
        K=v.kern(p,z[i:i+16,None],R[i:i+16,None],zt.ravel()[None],Rt.ravel()[None])
        for k in (0,1): o[k][i:i+16]=K[k]@vecs[k]
    return o
rs,ts=v.nodes(cc[:core],v.cheb(nc)); N=rs.size; out=dict(P); L=v.dct(nc).T; ii=par<core
rm,hr1,tm,ht1=v.mids(cc[par[ii]]); X=np.einsum('ai,acp->cpi',v.dct(nc),np.cos(np.arange(nc)[:,None,None]*np.arccos(np.clip((rt[ii]-rm[:,None])/hr1[:,None],-1,1)))); Yy=np.einsum('ai,acp->cpi',v.dct(nc),np.cos(np.arange(nc)[:,None,None]*np.arccos(np.clip((tt[ii]-tm[:,None])/ht1[:,None],-1,1))))
I=np.einsum('cpi,cpj->cpij',X,Yy).reshape(ii.sum(),25,nc*nc)
z=(rs*np.cos(ts)).ravel();R=(rs*np.sin(ts)).ravel(); T=[np.zeros((N,N)),np.zeros((N,N))]; src=[None,None]; gam=[]
for k in (0,1):
    g=np.ones(48)
    for it in range(200): g=Kt[k]@g; nu=g.max(); g/=nu
    gam.append(np.polyfit(u,g,10)); print("tail value",k,nu)
gf=lambda k,t:np.polyval(gam[k],np.cos(t))
tail=[np.where(ii[:,None],0,gf(k,tt)*(rt/P['R'])**-b*W[k]).ravel() for k in (0,1)]; src=app(rs,ts,tail); t0=time.time()
ptr=np.argsort(par[ii],kind='stable'); 
for i in range(0,N,64):
    K=v.kern(p,z[i:i+64,None,None],R[i:i+64,None,None],zt[ii][None],Rt[ii][None])
    for k in (0,1):
        B=np.einsum('scp,cpj->scj',K[k]*W[k][ii][None],I,optimize=True); M=T[k][i:i+64].reshape(-1,core,nc*nc)
        for c in range(core): M[:,c]=B[:,par[ii]==c].sum(1)
print("N",N,time.time()-t0,flush=True); full=[]
for k in (0,1):
    h=np.linalg.solve(TG*np.eye(N)-T[k],src[k]); print(k,"positive",h.min()>0,h.max())
    q=np.zeros_like(rt); q[ii]=np.einsum('cpj,cj->cp',I,h.reshape(core,-1)[par[ii]]); full.append((q*W[k]).ravel()+tail[k])
rf,tf=v.nodes(fc,v.cheb(P['n'])); o=app(rf,tf,full); tn=((np.arange(P['nang'])+.5)*PI/P['nang'])[:,None]+PI/2/P['nang']*v.cheb(P['n'])[None]
for k in (0,1): out['core%d'%k]=[float('%.7g'%a) for a in o[k]/TG]; out['gamma%d'%k]=[[float('%.7g'%a) for a in r] for r in gf(k,tn)]
json.dump(out,open(od+'/cert_stability.json','w')); print("fine core cells",len(fc),"done",time.time()-t0)
