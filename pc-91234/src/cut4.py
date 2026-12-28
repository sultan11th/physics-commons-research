"""Search for the spline W: linear program with cutting planes. Failed boxes of the rigorous checker are fed back as constraints.
usage: python3 -I cut4.py CONFIG_JSON OUTPUT_TAG   (the configuration of the certificate is in ../runs/search_config.json)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cut2 import *
V_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','verify.py'); g_={'__file__':V_,'__name__':'v'}; exec(compile(open(V_).read(),'v','exec'),g_)
def ptrows(kn1,kn2,X1,X2,cfg):
    A1,D1=bas(kn1,X1);A2,D2=bas(kn2,X2); n2=len(kn2)
    def kr(P,Q):
        P=P.tocsr();Q=Q.tocsr(); P.sort_indices();Q.sort_indices(); N=len(X1); pi_,pd=P.indices.reshape(N,4),P.data.reshape(N,4); qi,qd=Q.indices.reshape(N,4),Q.data.reshape(N,4)
        return sp.csr_matrix(((pd[:,:,None]*qd[:,None,:]).ravel(),(pi_[:,:,None].astype(np.int64)*n2+qi[:,None,:]).ravel(),np.arange(0,16*N+1,16)),(N,len(kn1)*n2))
    V=kr(A1,A2);P1=kr(D1,A2);P2=kr(A1,D2); s1,c1,s2,c2=np.sin(X1),np.cos(X1),np.sin(X2),np.cos(X2)
    H1=-P1-2*P2; H0=-sp.diags(s1**2)@P1-2*sp.diags(s2**2)@P2; g=w*s1*c1+2*(1-w)*s2*c2
    Vl,nn,pc,tt=vloc(X1,X2,cfg); rho=np.minimum(1,(tree.query(np.c_[X1,X2])[0]/cfg['r'])**2)+cfg['fl']
    return dict(X1=X1,X2=X2,V=V,H1=H1,H0=H0,g=g,Vl=Vl,nn=nn,pc=pc,tt=tt,core=corem(nn,pc,tt,cfg),rho=rho)
def grid(k1,k2,o):
    x,y=np.meshgrid(samp(k1,o),samp(k2,o),indexing='ij'); return x.ravel(),y.ravel()
def main(cfg,tag):
    t0=time.time(); kn1,kn2=mkknots(cfg); n=len(kn1)*len(kn2); rows=[];b=[]; log=lambda *a: print(*a,round(time.time()-t0,1),flush=True)
    def add(M,sel,wh):
        k=int(sel.sum()); 
        if k==0: return
        z=np.zeros((k,1)); rh=M['rho'][sel][:,None]
        if wh=='core': rows.append(sp.hstack([M['V'][sel],z,np.ones((k,1))])); b.append(M['Vl'][sel])
        elif wh=='edge': rows.append(sp.hstack([-M['V'][sel],z,np.ones((k,1))])); b.append(-M['v'][sel])
        else: rows.append(sp.hstack([M[wh][sel],rh,z])); b.append(np.full(k,B) if wh=='H1' else B-M['g'][sel])
    M=ptrows(kn1,kn2,*grid(kn1,kn2,3),cfg); o=~M['core']; add(M,o,'H1');add(M,o,'H0');add(M,M['core'],'core')
    ED=edges(cfg,1500); ex=np.concatenate([q[0] for q in ED])%pi; ey=np.concatenate([q[1] for q in ED])%pi; Me=ptrows(kn1,kn2,ex,ey,cfg); Me['v']=np.concatenate([q[2] for q in ED]); s=np.zeros(len(ex),bool); s[::15]=True; add(Me,s,'edge')
    F=ptrows(kn1,kn2,*grid(kn1,kn2,cfg['fine']),cfg); c=np.zeros(n+2); c[n]=-1; c[n+1]=-cfg['km']; sc=100.; E=sp.csr_matrix(([1.],([0],[n+1])),(1,n+2)); rng=np.random.default_rng(0)
    log(tag,len(kn1),len(kn2)); q=.8
    for rd in range(cfg['rounds']):
        A_=sp.vstack(rows+[E]).tocsr(); x,info=ipm(c,A_,np.r_[np.concatenate(b),cfg['mmax']]*sc,tl=300,tol=1e-6); x/=sc; W_=x[:n];dl,mm=x[n:]
        np.savez(tag+'.npz',x=x,kn1=kn1,kn2=kn2,cfg=json.dumps(cfg)); nv=0
        def viol(M):
            o=~M['core']; r1=M['H1']@W_-B; r0=M['H0']@W_+M['g']-B; D=M['V']@W_-M['Vl']; return o&(r1>-dl*M['rho']*q),o&(r0>-dl*M['rho']*q),M['core']&(D>-mm*q)
        vs=viol(F); cnt=[int(v.sum()) for v in vs]; ve=(Me['V']@W_-Me['v'])<mm*q; 
        for wh,v in zip(('H1','H0','core'),vs): add(F,v,wh)
        add(Me,ve,'edge'); msg='r%d it %d rows %d delta %.6f m %.6f viol %s edge %d'%(rd,info['it'],A_.shape[0],dl,mm,cnt,ve.sum())
        if sum(cnt)<cfg.get('sw',400):
            cf=np.round(W_*2**36)/2**36; ct=dict(knots1=np.round(kn1/pi*4096).astype(int).tolist(),knots2=np.round(kn2/pi*4096).astype(int).tolist(),coef_bits=36,coef=np.round(W_*2**36).astype(np.int64).tolist(),off=cfg['off'],on=cfg['on'])
            if not g_.get('LC'): g_['LC']=g_['local_checks'](); assert all(g_['LC'].values())
            Wc=g_['Cert'](ct); bc=g_['boundary_checks'](Wc); ok,st=g_['torus_check'](Wc,depth=cfg.get('dep',5)); bad=st['bad']; json.dump(ct,open(tag+'.json','w'))
            msg+=' RIG ok %s left %d bnd %s'%(ok,len(bad[0]),[(k,float('%.2g'%v[1])) for k,v in bc.items() if not v[0]])
            if ok and all(v[0] for v in bc.values()): log(msg,'CERTIFIED'); return
            if len(bad[0]):
                k=rng.permutation(len(bad[0]))[:5000]; G_=ptrows(kn1,kn2,np.clip(bad[2][k]*pi,1e-9,pi-1e-9),np.clip(bad[3][k]*pi,1e-9,pi-1e-9),cfg); vs=viol(G_); msg+=' added %s'%[int(v.sum()) for v in vs]
                for wh,v in zip(('H1','H0','core'),vs): add(G_,v,wh)
        log(msg)
main(json.loads(sys.argv[1]),sys.argv[2])
