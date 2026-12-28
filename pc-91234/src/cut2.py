import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lp2 import *
from ipm import ipm
import json,time
def samp(kn,o):
    d=np.diff(np.r_[kn,pi]); return (kn[:,None]+d[:,None]*(np.arange(o)+.5)/o).ravel()
def edges(cfg,n=300):
    out=[]; s=np.linspace(0,1.12,n)
    for sg in (0,1):
        z=za[0]-.12*S*0+S*np.linspace(-.05,1.1,2*n); c=c0+offr((z-za[0])/S,cfg)[sg]
        ok=(z>=zaF(c))&(z<=z1b(c)); z=z[ok];c=c[ok]; v=V0(z,c,np.where(z<LOFF,hhatF(c),hl(c)))
        out.append((np.arctan2(1,z),np.arctan2(1,c+2*z),v,'latoff%d'%sg))
        a=tb[0]-T*np.linspace(-.05,1.05,2*n); e=e0+(2*sg-1)*onr((tb[0]-a)/T,cfg); ec=np.clip(e,Eb[0],Eb[-1])
        ok=(a<=tbF(ec))&(a>=raF(e)); a=a[ok];e=e[ok];ec=ec[ok]
        out.append((a,e+2*a,V1(a,e,np.where(a>LON,khatF(ec),kl(e))),'laton%d'%sg))
    e=np.linspace(e0-.58,e0+.48,4*n); a=raF(e); z1=1/np.tan(a); c=1/np.tan(e+2*a)-2*z1
    lo,hi=offr((z1-za[0])/S,cfg); io=(c-c0>=lo)&(c-c0<=hi); on=abs(e-e0)<=onr((tb[0]-a)/T,cfg); ok=io^on
    out.append((a[ok],(e+2*a)[ok],V1(a,e,kl(e))[ok],'gama'))
    c=np.linspace(c0-2.9,c0+3.9,4*n); z=z1b(c); a=np.arctan2(1,z); a2=np.arctan2(1,c+2*z); e=a2-2*a
    lo,hi=offr((z-za[0])/S,cfg); io=(c-c0>=lo)&(c-c0<=hi); on=abs(e-e0)<=onr((tb[0]-a)/T,cfg); ok=io^on
    out.append((a[ok],a2[ok],V0(z,c,hl(c))[ok],'gamb'))
    return [o for o in out if len(o[0])]
def corem(nn,pc,tt,cfg):
    co=cfg['co'];ce=cfg['ce']; t=np.clip(np.nan_to_num(tt),0,1); n=np.nan_to_num(abs(nn),nan=99)
    return ((pc==2)&(n<=co[0]+(co[1]-co[0])*t))|((pc==1)&(n<=ce[0]*(ce[1]/ce[0])**t))|((pc==3)&(n<=co[0])&(np.nan_to_num(abs(tt),nan=9)<=ce[1]))|((pc==4)&(n<=co[1])&(np.nan_to_num(abs(tt),nan=9)<=ce[0]*1.3))
def build(kn1,kn2,x1,x2,cfg):
    A1,D1=bas(kn1,x1);A2,D2=bas(kn2,x2)
    X1,X2=[q.ravel() for q in np.meshgrid(x1,x2,indexing='ij')]
    V=sp.kron(A1,A2,format='csr');P1=sp.kron(D1,A2,format='csr');P2=sp.kron(A1,D2,format='csr')
    s1,c1,s2,c2=np.sin(X1),np.cos(X1),np.sin(X2),np.cos(X2)
    H1=-P1-2*P2; H0=-sp.diags(s1**2)@P1-2*sp.diags(s2**2)@P2; g=w*s1*c1+2*(1-w)*s2*c2
    Vl,nn,pc,tt=vloc(X1,X2,cfg)
    rho=np.minimum(1,(tree.query(np.c_[X1,X2])[0]/cfg['r'])**2)+cfg['fl']
    return dict(X1=X1,X2=X2,V=V,H1=H1,H0=H0,g=g,Vl=Vl,nn=nn,pc=pc,tt=tt,core=corem(nn,pc,tt,cfg),rho=rho)
def mkknots(cfg):
    A=cfg['A']; return knots(cfg['base'],[(tb[0],A,.12),(ta[0],A/2,.15)]),knots(cfg['base'],[(tb[1],A,.1),(ta[1],A/2,.15)])
def main(cfg,tag):
    t00=time.time(); kn1,kn2=mkknots(cfg); n=len(kn1)*len(kn2)
    def lines(M,sel,which):
        rh=M['rho'][sel]; z=np.zeros((sel.sum(),1))
        if which=='core': return sp.hstack([M['V'][sel],z,np.ones((sel.sum(),1))]),M['Vl'][sel]
        H=M['H1'] if which=='H1' else M['H0']; return sp.hstack([H[sel],rh[:,None],z]),(np.full(sel.sum(),B) if which=='H1' else B-M['g'][sel])
    M=build(kn1,kn2,samp(kn1,3),samp(kn2,3),cfg); rows=[];b=[];lab=[]
    for wh,sel in (('H1',~M['core']),('H0',~M['core']),('core',M['core'])):
        r,q=lines(M,sel,wh); rows.append(r);b.append(q); lab+=[(wh,i) for i in np.where(sel)[0]]
    ED=edges(cfg)
    for t1,t2,v,l in ED:
        a1,_=bas(kn1,t1%pi);a2,_=bas(kn2,t2%pi); a1=a1.tocsr();a2=a2.tocsr(); idx=range(0,len(t1),3)
        R=sp.csr_matrix(sp.vstack([sp.kron(a1[i],a2[i]) for i in idx]))
        rows.append(sp.hstack([-R,np.zeros((R.shape[0],1)),np.ones((R.shape[0],1))]));b.append(-v[::3]); lab+=[(l,(round(t1[i],3),round(t2[i]%pi,3))) for i in idx]
    rounds=cfg.get('rounds',1)
    if rounds>1: F=build(kn1,kn2,samp(kn1,cfg['fine']),samp(kn2,cfg['fine']),cfg)
    c=np.zeros(n+2); c[n]=-1; c[n+1]=-cfg['km']; sc=100.
    for rd in range(rounds):
        A_=sp.vstack(rows).tocsr(); bb=np.concatenate(b); E=sp.csr_matrix(([1.],([0],[n+1])),(1,n+2))
        x,info=ipm(c,sp.vstack([A_,E]).tocsr(),np.r_[bb,cfg['mmax']]*sc,tl=200,tol=1e-6); lam=info.pop('z'); x=x/sc
        W_=x[:n]; dl,mm=x[n:]; np.savez(tag+'.npz',x=x,kn1=kn1,kn2=kn2,cfg=json.dumps(cfg))
        msg='it %d mu %.1e rp %.1e '%(info['it'],info['mu'],info['rp'])+'delta,m %.6f %.6f %dx%d'%(dl,mm,len(kn1),len(kn2))
        if rounds>1:
            out=~F['core']; r1=F['H1']@W_-B; r0=F['H0']@W_+F['g']-B; D=F['V']@W_-F['Vl']; q=cfg.get('q',.7)
            v1=out&(r1>-dl*F['rho']*q); v0=out&(r0>-dl*F['rho']*q); vc=F['core']&(D>-mm*q)
            ok=((r1<0)&(r0<0))|((F['pc']>0)&(D<0))
            msg+=' r%d viol %d %d %d either-or fails %d worst %.2e'%(rd,v1.sum(),v0.sum(),vc.sum(),(~ok).sum(),max(r1[out].max(),r0[out].max()))
        print(msg,round(time.time()-t00,1),flush=True)
        if cfg.get('diag') and rd==rounds-1:
            for k in np.argsort(-lam[:len(lab)])[:cfg['diag']]:
                l,i=lab[k] if k<len(lab) else ('cut',k)
                print(l,'%.4f'%lam[k],i if not isinstance(i,(int,np.integer)) or l=='cut' else 'th %.3f %.3f pc %d n %.4f t %.3f'%(M['X1'][i],M['X2'][i],M['pc'][i],M['nn'][i],M['tt'][i]))
        if rounds>1:
            if v1.sum()+v0.sum()+vc.sum()==0: break
            for wh,sel in (('H1',v1),('H0',v0),('core',vc)):
                if sel.sum(): r,q_=lines(F,sel,wh); rows.append(r);b.append(q_); lab+=[('cut'+wh,'%.3f %.3f pc %d'%(F['X1'][i],F['X2'][i],F['pc'][i])) for i in np.where(sel)[0]]
    return dl,mm
if __name__=="__main__": main(json.loads(sys.argv[1]),sys.argv[2])
