import numpy as np
from vlib import *
from pg import centre,patchQ,J2
from Rq import Rmat
from cert import dRq
tr=lambda a:np.swapaxes(a,-1,-2)
E44=np.zeros((8,8));E44[4:,:4]=np.eye(4);RR=np.zeros((8,8));RR[:4,:4]=-J2;RR[4:,4:]=-J2;KK=np.zeros((8,8));KK[:4,4:]=np.eye(4)
# Hermite basis in sigma in [-1,1] (s=(1+sigma)/2), data order Q0,D0,Q1,D1 (D = derivative in s)
HB=np.array([[2,-3,0,1],[1,-1,-1,1],[2,3,0,-1],[1,1,-1,-1]])[:,::-1].astype(float);HB=np.array([[2,-3,0,1],[.5,-.5,-.5,.5],[2,3,0,-1],[.5,.5,-.5,-.5]])[:,::-1].astype(float)
HB[0]=[.5,-.75,0,.25];HB[1]=[.125,-.125,-.125,.125];HB[2]=[.5,.75,0,-.25];HB[3]=[-.125,-.125,.125,.125]     # exact dyadic, monomials sigma^0..3
DB=np.array([[2*(i+1)*HB[h,i+1] for i in range(3)] for h in range(4)])       # d/ds
def m2c(d):return np.array([np.pad(np.polynomial.chebyshev.poly2cheb(np.eye(d+1)[i]),(0,d))[:d+1] for i in range(d+1)])  # row: monomial i -> cheb coefs (exact dyadic)
MON2=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
MON4=[(a,d-a) for d in range(5) for a in range(d,-1,-1)]
def conv_tab():
    T=np.zeros((6,6),int)
    for i,(a,b) in enumerate(MON2):
        for j,(c,d) in enumerate(MON2):T[i,j]=MON4.index((a+c,b+d))
    return T
TAB=conv_tab()
c5=m2c(4);AB2C=np.zeros((15,15))
for i,(a,b) in enumerate(MON4):
    for p in range(a+1):
        for q in range(b+1):AB2C[i,MON4.index((p,q))]+=c5[a,p]*c5[b,q]
fro=lambda X:np.sqrt((X*X).sum((-1,-2)))
def build(ring,box,k,par):
    """float candidate: Qh data arrays (n+1,6,nz,8,8), lam (n+1)"""
    it,fr,wid,wph,fw,loops,cA,cS,cZ=par;x0,x1,t0,t1=box;xc,hx,tc,ht=(x0+x1)/2,(x1-x0)/2,(t0+t1)/2,(t1-t0)/2
    a=lambda v:np.array([[v]]);f5=lambda v,w,e:np.array([[v+w*q for q in e]]);src=centre(Rmat(f5(xc,hx,(0,.5,-.5,0,0)),f5(tc,ht,(0,0,0,.5,-.5))),None,dRq(a(xc),a(tc)),(hx*fw,ht*fw),ring.oc,ring.o2,k,it,ring.wr*fr*2,wid,wph,cA,cS,cZ)
    g=np.array([-.87,0,.87]);X,T=[v.ravel() for v in np.meshgrid(g,g,indexing='ij')];V=np.stack([X**p*T**q for p,q in MON2],-1)
    Q,QP=patchQ(Rmat(xc+hx*X[None],tc+ht*T[None]),ring.on,k,src,loops=loops)     # (n,m,9,8,8)
    Pi=np.linalg.pinv(V);Z=np.linalg.inv(np.vander(ring.zn,increasing=True)) if len(ring.zn)>1 else np.ones((1,1))
    f=lambda Q:np.einsum('ab,cm,nmbij->nacij',Pi,Z,Q,optimize=True);Q,QP=f(Q),f(QP);sy=lambda q:(q+tr(q))/2
    Q,QP=sy(Q),sy(QP);return np.concatenate([Q,Q[:1]]),np.concatenate([QP,QP[:1]]),np.array(src[1]).reshape(-1)[:ring.n+1],src[4]
MON3=MON2+[(3,0),(2,1),(1,2),(0,3)]
from math import comb
def sub1(c,w,d):
    """matrix S[i,p] with (c+w y)^i = sum_p S[i,p] y^p ; c,w arrays (items)"""
    S=np.zeros((len(c),d+1,d+1))
    for i in range(d+1):
        for p in range(i+1):S[:,i,p]=comb(i,p)*c**(i-p)*w**p
    return S
def sub2(cx,wx,ct,wt,mon):
    d=max(a+b for a,b in mon);X,T=sub1(cx,wx,d),sub1(ct,wt,d);n=len(mon);S=np.zeros((len(cx),n,n))
    for i,(a,b) in enumerate(mon):
        for j,(p,q) in enumerate(mon):S[:,i,j]=X[:,a,p]*T[:,b,q]
    return S
AB_A=np.array([a>0 for a,b in MON4]);AB_B=np.array([b>0 for a,b in MON4])
CORN=np.array([[a,b,c,d] for a in (1.,-1.) for b in (1.,-1.) for c in (1.,-1.) for d in (1.,-1.)])
def chol_ok(A):
    """floating Cholesky of the batch A (...,8,8), True where all pivots are positive"""
    A=A.copy();ok=np.ones(A.shape[:-2],bool)
    with np.errstate(all='ignore'):
        for i in range(8):
            p=A[...,i,i];ok&=p>0;r=A[...,i+1:,i]/np.sqrt(np.where(p>0,p,1.))[...,None];A[...,i+1:,i+1:]-=r[...,:,None]*r[...,None,:]
    return ok
def items(M,C,ER,G,Gd,err,lam0,lam1,H,DH):
    """rigorous bound for items. M (n,6,4,nz,8,8) data; C (n,10,4,4) R coefs (deg 3) ; G (n,ds+1,dz+1,3); H,DH (n,4,4),(n,4,3) basis in sigma. returns margin, contributions (sigma,z,xi,tau), eR"""
    n=len(M);nz=M.shape[3];ds,dz=Gd;PS=max(2+ds,3+ds,4);PZ=nz-1+dz
    cg=np.zeros((n,4,nz,PS+1,PZ+1));cr=0*cg;cc=0*cg;c1=0*cg
    for c in range(nz):
        for p in range(3):cg[:,:,c,p:p+ds+1,c:c+dz+1]+=DH[:,:,p,None,None]*G[:,None,...,0]
        for p in range(4):
            q=H[:,:,p,None,None];cr[:,:,c,p:p+ds+1,c:c+dz+1]+=q*G[:,None,...,1];cc[:,:,c,p:p+ds+1,c:c+dz+1]+=q*G[:,None,...,2];c1[:,:,c,p,c]+=H[:,:,p]
            cg[:,:,c,p,c]+=2*H[:,:,p]*lam0[:,None];cg[:,:,c,p+1,c]+=2*H[:,:,p]*lam1[:,None]
    P2=(PS+1)*(PZ+1);K=np.kron(m2c(PS),m2c(PZ));ct=lambda t:np.swapaxes(t.reshape(n,4*nz,P2)@K,1,2);CG,CR,CC,C1=ct(cg),ct(cr),ct(cc),ct(c1)
    q0=(H[:,None,:,0]@M[:,0,:,0].reshape(n,4,64)).reshape(n,8,8);d0=(DH[:,None,:,0]@M[:,0,:,0].reshape(n,4,64)).reshape(n,8,8);gg=G[:,0,0]
    L=KK+gg[:,1,None,None]*RR+gg[:,2,None,None]*E44;L[:,4:,:4]+=C[:,0]
    qL=q0@L;W=d0*gg[:,0,None,None]+qL+tr(qL)+2*lam0[:,None,None]*q0;sc=np.abs(np.trace(W,axis1=-2,axis2=-1))[:,None,None]+1e-300;w,V=np.linalg.eigh(W/sc);bad=w[:,0]<=1e-13
    T=V/np.sqrt(np.maximum(w,1e-13)*sc[...,0])[:,None,:];Tb=T[:,None,None,None];TM=tr(Tb)@M
    A=TM@Tb;Br=TM@(RR@T)[:,None,None,None];Bc=TM[...,4:]@T[:,None,None,None,:4,:];Bk=TM[...,:4]@T[:,None,None,None,4:,:]
    Rt=C[:,:6]@T[:,None,:4,:];N=np.zeros((n,15,4,nz,8,8));TR=np.swapaxes(TM[...,4:],-1,-2)
    # all pair products at once: (n,6,hc*8,4)@(n,1,4,6*8)
    left=TM[...,4:].reshape(n,6*4*nz*8,4);right=np.swapaxes(Rt,1,2).reshape(n,4,48);PP=(left@right).reshape(n,6,4,nz,8,6,8)
    for i in range(6):
        for j in range(6):N[:,TAB[i,j]]+=PP[:,i,:,:,:,j]
    N[:,:6]+=Bk;fl=lambda X:X.reshape(n,X.shape[1],4*nz,64)
    X=C1[:,None]@fl(N);X[:,:6]+=CR[:,None]@fl(Br)+CC[:,None]@fl(Bc);X=X.reshape(n,15,P2,8,8);X=X+tr(X);X[:,:6]+=(CG[:,None]@fl(A)).reshape(n,6,P2,8,8)
    X=(AB2C.T@X.reshape(n,15,-1)).reshape(n,15,P2,8,8);nr=fro(X);iz=1;ip=PZ+1;LIN=np.stack([X[:,0,ip],X[:,0,iz],X[:,1,0],X[:,2,0]],1);CO=X[:,0,0][:,None]+(CORN@LIN.reshape(n,4,64)).reshape(n,16,8,8)
    nr[:,0,0]=0;main=nr.sum((1,2))-nr[:,0,ip]-nr[:,0,iz]-nr[:,1,0]-nr[:,2,0];nq=nr.reshape(n,15,PS+1,PZ+1)
    con=np.stack([nq[:,:,1:].sum((1,2,3)),nq[:,:,:,1:].sum((1,2,3)),nr[:,AB_A].sum((1,2)),nr[:,AB_B].sum((1,2))],1)
    # ranges of the data polynomials over the item: |sigma'|<=1
    aH=np.abs(H).sum(2);aD=np.abs(DH).sum(2)          # crude sup of the basis functions, used only for the small error terms
    hs=lambda a,Y:(a*fro(Y).sum((1,3))).sum(1)
    # subtract the common value of the data to avoid cancellation loss: Hermite functions sum_{Q0,Q1}=1
    def rng(Y):
        # sup norm of the polynomial with data Y over the item via monomial coefficients
        Z=np.swapaxes(H,1,2)[:,None]@np.moveaxis(Y,3,2).reshape(n,Y.shape[1]*nz,4,-1);return np.sqrt((Z*Z).sum(-1)).sum((1,2))
    def rngd(Y):
        Z=np.swapaxes(DH,1,2)[:,None]@np.moveaxis(Y,3,2).reshape(n,Y.shape[1]*nz,4,-1);return np.sqrt((Z*Z).sum(-1)).sum((1,2))
    e=err;eg=e[:,0]*rngd(A);er=2*e[:,1]*rng(Br);ec=2*e[:,2]*rng(Bc)
    TQ=np.abs(np.swapaxes(H,1,2)[:,None]@np.moveaxis(TM[...,4:],3,2).reshape(n,6*nz,4,32)).sum((1,2)).reshape(n,8,4)
    E=ER+np.abs(C[:,6:]).sum(1);eR=2*fro(TQ@E@np.abs(T[:,:4,:]))
    nM=(fro(M)).sum((1,3)).max(1);aG=np.abs(G).sum((1,2));B=nM*(aD.sum(1)*aG[:,0]+2*aH.sum(1)*(4*aG[:,1]+4*aG[:,2]+3+np.abs(C).sum((1,2,3))+np.abs(lam0)+np.abs(lam1)))
    rnd=1e-12*8*(T*T).sum((1,2))*B;tot=main+eg+er+ec+eR+rnd;rest=tot*(1+1e-9)+1e-11
    ok=chol_ok(CO-rest[:,None,None,None]*np.eye(8)).all(1)&~bad&(rest<1);m=np.where(ok,1.,-1.)
    return m,con,eR,np.stack([nr[:,0,0],eg,er,ec,rnd,w[:,0]],1)
def check_adapt(ring,Rp,Q,QP,lam,maxitems=6000,chunk=128,maxdepth=14,stat=None,order=(1.,1.,1.,1.)):
    """adaptive verification. returns (ok, number of item evaluations, unresolved list)"""
    mon,C,ER=Rp;n=ring.n;nz=Q.shape[2];D=np.diff(ring.phi)[:,None,None,None,None]
    M=np.stack([Q[:-1],D*QP[:-1],Q[1:],D*QP[1:]],2);lam=np.append(lam[:n],lam[0]);G=np.moveaxis(ring.C,2,0);l0,l1=(lam[:-1]+lam[1:])/2,(lam[1:]-lam[:-1])/2
    J=np.arange(n);cen=np.zeros((n,4));wid=np.ones((n,4));dep=np.zeros(n,int);cnt=0;info=[]
    while len(J):
        nj,nc,nw,nd=[],[],[],[]
        for a in range(0,len(J),chunk):
            j=J[a:a+chunk];c=cen[a:a+chunk];w=wid[a:a+chunk];m_=len(j);cnt+=m_
            if cnt>maxitems:return False,cnt,[("max",)]
            S=sub1(c[:,0],w[:,0],3);H=HB@S;DH=DB@S[:,:3,:3];Zs=sub1(c[:,1],w[:,1],max(nz-1,ring.dz));AB=sub2(c[:,2],w[:,2],c[:,3],w[:,3],MON3)
            Mi=M[j];
            if (w!=1).any():
                Mi=(np.swapaxes(AB[:,:6,:6],1,2)@Mi.reshape(m_,6,-1)).reshape(m_,6,4*nz,64);Mi=(np.swapaxes(Zs[:,:nz,:nz],1,2)[:,None]@Mi.reshape(m_,24,nz,64)).reshape(m_,6,4,nz,8,8)
            Ci=(np.swapaxes(AB,1,2)@C.reshape(10,16)).reshape(m_,10,4,4)
            Gi=np.einsum('nij,nip,njq->npq',G[j][...,0],S[:,:ring.ds+1,:ring.ds+1],Zs[:,:ring.dz+1,:ring.dz+1])
            Gi=np.stack([np.swapaxes(S[:,:ring.ds+1,:ring.ds+1],1,2)@G[j][...,q]@Zs[:,:ring.dz+1,:ring.dz+1] for q in range(3)],-1)
            m,con,eR,oth=items(Mi,Ci,ER,Gi,(ring.ds,ring.dz),ring.err[j],l0[j]+l1[j]*c[:,0],l1[j]*w[:,0],H,DH)
            f=np.where(~(m>0))[0]
            if len(f)==0:continue
            if dep[a:a+chunk][f].max()>=maxdepth:
                i=f[0];return False,cnt,[(int(j[i]),c[i],w[i],float(m[i]),con[i],float(eR[i]),oth[i])]
            cc=con[f]*np.array(order);cc[:,2]+=1.5*eR[f];cc[:,3]+=1.5*eR[f];ax=cc.argmax(1)
            if stat is not None:np.add.at(stat[0],j,1);np.add.at(stat[1],(j[f],ax),1)
            for sg in (-1,1):
                c2=c[f].copy();w2=w[f].copy();r=np.arange(len(f));w2[r,ax]/=2;c2[r,ax]+=sg*w2[r,ax];nj.append(j[f]);nc.append(c2);nw.append(w2);nd.append(dep[a:a+chunk][f]+1)
        if not nj:break
        if cnt+sum(len(q) for q in nj)>maxitems:return False,cnt,[('max',)]
        J=np.concatenate(nj);cen=np.concatenate(nc);wid=np.concatenate(nw);dep=np.concatenate(nd);o=np.argsort(J,kind='stable');J,cen,wid,dep=J[o],cen[o],wid[o],dep[o];info.append(len(J))
    return True,cnt,info
def indefinite(Q):
    w=np.linalg.eigvalsh(Q[0,0,0]);return w[0]<0<w[-1]
