import numpy as np
from mcheck import *
IU=np.triu_indices(8);PK=IU[0]*8+IU[1];PKT=IU[1]*8+IU[0];WP=np.where(IU[0]==IU[1],1.,2.);UNP=np.zeros((8,8),int)
for q_,(i_,j_) in enumerate(zip(*IU)):UNP[i_,j_]=UNP[j_,i_]=q_
C6=AB2C[:6,:6]
symp=lambda X:(lambda Y:Y[...,PK]+Y[...,PKT])(X.reshape(X.shape[:-2]+(64,)))     # upper triangle of X+X^T
frop=lambda X:np.sqrt((X*X)@WP)
SLK,SMIN=1000.,10.;STAT=dict(leaves=0,below=0,slack=SLK)
def items2(M,C,ER,G,ds,dz,err,lam0,lam1,H,DH):
    n=len(M);nz=M.shape[3];PS=max(2+ds,3+ds,4);PZ=nz-1+dz
    cg=np.zeros((n,4,nz,PS+1,PZ+1));cr=0*cg;cc=0*cg
    for c in range(nz):
        for p in range(3):cg[:,:,c,p:p+ds+1,c:c+dz+1]+=DH[:,:,p,None,None]*G[:,None,...,0]
        for p in range(4):
            q=H[:,:,p,None,None];cr[:,:,c,p:p+ds+1,c:c+dz+1]+=q*G[:,None,...,1];cc[:,:,c,p:p+ds+1,c:c+dz+1]+=q*G[:,None,...,2]
            cg[:,:,c,p,c]+=2*H[:,:,p]*lam0[:,None];cg[:,:,c,p+1,c]+=2*H[:,:,p]*lam1[:,None]
    P2=(PS+1)*(PZ+1);K=np.kron(m2c(PS),m2c(PZ));CC=np.swapaxes(np.concatenate([cg,cr,cc],1).reshape(n,12*nz,P2)@K,1,2)
    q0=(H[:,None,:,0]@M[:,0,:,0].reshape(n,4,64)).reshape(n,8,8);d0=(DH[:,None,:,0]@M[:,0,:,0].reshape(n,4,64)).reshape(n,8,8);gg=G[:,0,0]
    L=KK+gg[:,1,None,None]*RR+gg[:,2,None,None]*E44;L[:,4:,:4]+=C[:,0]
    qL=q0@L;W=d0*gg[:,0,None,None]+qL+tr(qL)+2*lam0[:,None,None]*q0;sc=np.abs(np.trace(W,axis1=-2,axis2=-1))[:,None,None]+1e-300;w,V=np.linalg.eigh(W/sc);bad=w[:,0]<=1e-13
    T=V/np.sqrt(np.maximum(w,1e-13)*sc[...,0])[:,None,:];TM=(tr(T)[:,None]@M.reshape(n,24*nz,8,8)).reshape(n,6,4,nz,8,8)
    f8=lambda X,Y:(X.reshape(n,-1,X.shape[-1])@Y).reshape(n,6,4,nz,8,8)
    A=symp(f8(TM,T))/2;Br=symp(f8(TM,RR@T));Bc=symp(f8(TM[...,4:],T[:,:4]));Bk=f8(TM[...,:4],T[:,4:])
    Rt=C[:,:6]@T[:,None,:4,:];N=np.zeros((n,15,4,nz,8,8));PP=(TM[...,4:].reshape(n,192*nz,4)@np.swapaxes(Rt,1,2).reshape(n,4,48)).reshape(n,6,4,nz,8,6,8)
    for i in range(6):
        for j in range(6):N[:,TAB[i,j]]+=PP[:,i,:,:,:,j]
    N[:,:6]+=Bk;N=symp(N)                                         # (n,15,4,nz,36)
    X1=CC[:,None]@np.concatenate([A,Br,Bc],2).reshape(n,6,12*nz,36);X1=(C6.T@X1.reshape(n,6,-1)).reshape(n,6,PS+1,PZ+1,36)
    HC=np.swapaxes(H@m2c(3),1,2);X2=(HC@(AB2C.T@N.reshape(n,15,-1)).reshape(n,15,4,-1).swapaxes(1,2).reshape(n,4,-1)).reshape(n,4,15,nz,36);X2=np.einsum('npazk,zc->napck',X2,m2c(nz-1))
    X=X1;X[:,:,:4,:nz]+=X2[:,:6]
    CO=X[:,0,0,0][:,None]+(CORN@np.stack([X[:,0,1,0],X[:,0,0,1],X[:,1,0,0],X[:,2,0,0]],1));CO=CO[...,UNP]
    nq=np.zeros((n,15,PS+1,PZ+1));nq[:,:6]=frop(X);nq[:,6:,:4,:nz]=frop(X2[:,6:]);z0=nq[:,0,0,0].copy();nq[:,0,0,0]=0
    con=np.stack([nq[:,:,1:].sum((1,2,3)),nq[:,:,:,1:].sum((1,2,3)),nq[:,AB_A].sum((1,2,3)),nq[:,AB_B].sum((1,2,3))],1)
    nq[:,0,1,0]=0;nq[:,0,0,1]=0;nq[:,1,0,0]=0;nq[:,2,0,0]=0;main=nq.sum((1,2,3))
    aH=np.abs(H).sum(2);aD=np.abs(DH).sum(2);Ht=np.swapaxes(H,1,2);Dt=np.swapaxes(DH,1,2)
    def rg(B,Y):return np.sqrt(((B@np.moveaxis(Y,2,1).reshape(n,4,-1))**2).reshape(n,B.shape[1],6*nz,36)@WP).sum((1,2))
    eg=err[:,0]*rg(Dt,A);er=err[:,1]*rg(Ht,Br);ec=err[:,2]*rg(Ht,Bc)
    TQ=np.abs(Ht@np.moveaxis(TM[...,4:],2,1).reshape(n,4,-1)).reshape(n,-1,32).sum(1).reshape(n,8,4)
    E=ER+np.abs(C[:,6:]).sum(1);eR=2*fro(TQ@E@np.abs(T[:,:4,:]))
    nM=(fro(M)).sum((1,3)).max(1);aG=np.abs(G).sum((1,2));B=nM*(aD.sum(1)*aG[:,0]+2*aH.sum(1)*(4*aG[:,1]+4*aG[:,2]+3+np.abs(C).sum((1,2,3))+np.abs(lam0)+np.abs(lam1)))
    rnd=1e-12*8*(T*T).sum((1,2))*B;core=main+eg+er+ec+eR;mat=lambda k,I:chol_ok(CO[I]-((core+k*rnd)*(1+1e-9)+1e-11)[I][:,None,None,None]*np.eye(8)).all(1)&~bad[I]&(((core+k*rnd)*(1+1e-9)+1e-11)[I]<1)
    # rnd is the allowance derived in proof.md. every leaf must pass with SMIN*rnd. most leaves pass with SLK*rnd, which is tested first. slack = largest factor of rnd that a leaf tolerates
    ok=mat(SLK,np.arange(n));I=np.where(~ok)[0];STAT['leaves']+=int(ok.sum())
    if len(I):
        o=mat(SMIN,I);ok[I]=o;I=I[o];STAT['leaves']+=len(I);STAT['below']+=len(I)
        if len(I):STAT['slack']=min(STAT['slack'],float((((np.linalg.eigvalsh(CO[I])[...,0].min(1)-1e-11)/(1+1e-9)-core[I])/rnd[I]).min()))
    return ok,con,eR
class Pack:
    """several patches of one ring (same nz)"""
    def __init__(s,ring,Q,QP,lam,Rps):
        n=ring.n;D=np.diff(ring.phi)[:,None,None,None,None];s.ring=ring;s.M=np.stack([Q[:,:-1],D*QP[:,:-1],Q[:,1:],D*QP[:,1:]],3);lam=np.concatenate([lam[:,:n],lam[:,:1]],1)
        s.l0=(lam[:,:-1]+lam[:,1:])/2;s.l1=(lam[:,1:]-lam[:,:-1])/2;s.G=np.moveaxis(ring.C,2,0);s.C=np.stack([r[1] for r in Rps]);s.ER=np.stack([r[2] for r in Rps])
    def ev(s,p,j,c,w):
        m_=len(p);ring=s.ring;nz=s.M.shape[4];S=sub1(c[:,0],w[:,0],3);H=HB@S;DH=DB@S[:,:3,:3];Zs=sub1(c[:,1],w[:,1],max(nz-1,ring.dz));AB=sub2(c[:,2],w[:,2],c[:,3],w[:,3],MON3);Mi=s.M[p,j]
        if (w!=1).any():Mi=(np.swapaxes(AB[:,:6,:6],1,2)@Mi.reshape(m_,6,-1)).reshape(m_,24,nz,64);Mi=(np.swapaxes(Zs[:,:nz,:nz],1,2)[:,None]@Mi).reshape(m_,6,4,nz,8,8)
        Ci=(np.swapaxes(AB,1,2)@s.C[p].reshape(m_,10,16)).reshape(m_,10,4,4);d,e=ring.ds+1,ring.dz+1;g=s.G[j]
        Gi=np.stack([np.swapaxes(S[:,:d,:d],1,2)@g[...,q]@Zs[:,:e,:e] for q in range(3)],-1)
        return items2(Mi,Ci,s.ER[p],Gi,ring.ds,ring.dz,ring.err[j],s.l0[p,j]+s.l1[p,j]*c[:,0],s.l1[p,j]*w[:,0],H,DH)
    def adapt(s,cap,chunk=96,maxdepth=14):
        """adaptive check of all patches, returns ok flags per patch, evaluations per patch, axis record per patch (breadth first, 4=leaf)"""
        NP,n=len(s.M),s.ring.n;P=np.repeat(np.arange(NP),n);J=np.tile(np.arange(n),NP);cen=np.zeros((NP*n,4));wid=np.ones((NP*n,4));good=np.ones(NP,bool);cnt=np.zeros(NP,int);rec=[[] for _ in range(NP)]
        for dep in range(maxdepth+1):
            if not len(P):break
            ax=np.full(len(P),4)
            for a in range(0,len(P),chunk):
                sl=slice(a,a+chunk);ok,con,eR=s.ev(P[sl],J[sl],cen[sl],wid[sl]);con[:,2]+=1.5*eR;con[:,3]+=1.5*eR;ax[sl]=np.where(ok,4,con.argmax(1))
            cnt+=np.bincount(P,minlength=NP)
            for q in range(NP):rec[q].append(ax[P==q].astype(np.uint8))
            f=ax<4;P,J,cen,wid,ax=P[f],J[f],cen[f],wid[f],ax[f];nx=np.bincount(P,minlength=NP)*2;good&=~((cnt+nx>cap)|((dep==maxdepth)&(nx>0)));k=good[P];P,J,cen,wid,ax=P[k],J[k],cen[k],wid[k],ax[k];r=np.arange(len(P))
            wid[r,ax]/=2;c1,c2=cen.copy(),cen.copy();c1[r,ax]-=wid[r,ax];c2[r,ax]+=wid[r,ax];P=np.repeat(P,2);J=np.repeat(J,2);cen=np.stack([c1,c2],1).reshape(-1,4);wid=np.repeat(wid,2,0)
        return good,cnt,rec
    def leaves(s,rec,chunk=96):
        """evaluate only the leaves of the recorded trees; returns True if every leaf passes"""
        PP=[];tot=0
        for q in range(len(s.M)):
            n=s.ring.n;J=np.arange(n);cen=np.zeros((n,4));wid=np.ones((n,4));pos=0;R=rec[q]
            while len(J):
                ax=R[pos:pos+len(J)].astype(int);pos+=len(J);assert len(ax)==len(J);l=ax==4;PP.append((np.full(l.sum(),q),J[l],cen[l],wid[l]));f=~l;J,cen,wid,ax=J[f],cen[f],wid[f],ax[f];r=np.arange(len(J));wid[r,ax]/=2;c1,c2=cen.copy(),cen.copy();c1[r,ax]-=wid[r,ax];c2[r,ax]+=wid[r,ax];J=np.repeat(J,2);cen=np.stack([c1,c2],1).reshape(-1,4);wid=np.repeat(wid,2,0)
        P,J,cen,wid=[np.concatenate(v) for v in zip(*PP)];good=np.ones(len(s.M),bool)
        for a in range(0,len(P),chunk):
            sl=slice(a,a+chunk);ok=s.ev(P[sl],J[sl],cen[sl],wid[sl])[0];good[P[sl][~ok]]=False
        return good,len(P)
