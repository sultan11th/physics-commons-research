import numpy as np, sys
np.seterr(all='ignore')
from scipy.special import hyp1f1, erf
v=2/np.pi
def F0(t):
    t=np.maximum(t,1e-13); s=np.sqrt(t); return .5*np.sqrt(np.pi)/s*erf(s)
def oneel(cen,ex,nuc):
    A=cen;a=ex;d2=((A[:,None]-A[None])**2).sum(-1);p=a[:,None]+a[None];r=np.minimum.outer(a,a)/np.maximum.outer(a,a)
    mx=np.maximum.outer(a,a);mn=np.minimum.outer(a,a); m=mn/(1+r)
    N=(2/np.pi)**1.5*(a**.75)[:,None]*(a**.75)[None]
    K=np.exp(-np.minimum(m*d2,700))
    S=K*(2*np.sqrt(r)/(1+r))**1.5
    # <|p|> = S0 * 4 sqrt(m/pi)/... : for d=0 value S*2*sqrt(2 m')..., general factor 1F1(2,3/2,-m d2)
    S0=(2*np.sqrt(r)/(1+r))**1.5
    T=S0*4*np.sqrt(m)/np.sqrt(np.pi)*np.where(m*d2<1e4,hyp1f1(2,1.5,-np.minimum(m*d2,1e4)),0)
    P=(a[:,None,None]/p[...,None])*A[:,None]+(a[None,:,None]/p[...,None])*A[None]
    V=0
    for R in nuc:
        V=V+2*S*np.sqrt(p/np.pi)*F0(np.minimum(p*(((a[:,None]/p)[...,None]*(A-R)[:,None]+(a[None]/p)[...,None]*(A-R)[None])**2).sum(-1),1e30))
    return S,T,V,P,p
class Sys:
    def __init__(s,nuc,ex,lob,lex,a0=2.,top=1e280,erimax=1e9):
        nuc=np.asarray(nuc,float);s.nuc=nuc;K=len(nuc)
        cen=[];e=[];rows=[]   # primitives and contraction
        tail=3.**np.arange(np.ceil(np.log(a0)/np.log(3)),np.log(top)/np.log(3))
        L=np.log(top/a0); w=1-np.log(tail/a0)/L; w[0]*=.6
        cw=w*tail**(-.25)  # normalised gaussians: s^{1/2-3/4}
        nf=0;C=[]
        for R in nuc:
            for x,c in zip(tail,cw): cen.append(R);e.append(x);C.append((len(e)-1,nf,c))
            nf+=1
            for x in ex: cen.append(R);e.append(x);C.append((len(e)-1,nf,1));nf+=1
        for R in lob:
            for x in lex: cen.append(np.asarray(R,float));e.append(x);C.append((len(e)-1,nf,1));nf+=1
        cen=np.array(cen);e=np.array(e);M=np.zeros((len(e),nf))
        for i,j,c in C:M[i,j]=c
        S,T,V,P,p=oneel(cen,e,nuc)
        h=T-v*V; s.S=M.T@S@M;s.h=M.T@h@M
        nrm=1/np.sqrt(np.diag(s.S)); s.S=s.S*nrm*nrm[:,None];s.h=s.h*nrm*nrm[:,None];M=M*nrm
        s.rep=sum(1/np.linalg.norm(nuc[i]-nuc[j]) for i in range(K) for j in range(i))
        w,U=np.linalg.eigh(s.S);g=w>1e-9;s.X=U[:,g]/np.sqrt(w[g])
        k=e<erimax; s.M=M[k];s.eri_in=(S[np.ix_(k,k)],P[np.ix_(k,k)],p[np.ix_(k,k)]);s.G=None
    def eri(s):
        S,P,p=s.eri_in;M=s.M;n=len(p);iu=np.triu_indices(n)
        q=S[iu];keep=np.abs(q)>1e-13; I=iu[0][keep];J=iu[1][keep]
        q=q[keep];pp=p[I,J];PP=P[I,J];B=M@s.X;nb=B.shape[1]
        bi=np.triu_indices(nb);D=B[I][:,bi[0]]*B[J][:,bi[1]]+np.where(I==J,0,1)[:,None]*B[J][:,bi[0]]*B[I][:,bi[1]]
        D=D*q[:,None];out=np.zeros((len(bi[0]),)*2)
        for a in range(0,len(I),1500):
            b=slice(a,a+1500);r2=((PP[b][:,None]-PP[None])**2).sum(-1);rho=pp[b][:,None]*pp[None]/(pp[b][:,None]+pp[None])
            out+=D[b].T@((2/np.sqrt(np.pi)*np.sqrt(rho)*F0(rho*r2))@D)
        s.bi=bi;s.Gp=out;idx=np.zeros((nb,nb),int);idx[bi]=np.arange(len(bi[0]));idx=np.maximum(idx,idx.T);s.idx=idx
        s.G=out[idx][:,:,idx];s.K=s.G.transpose(0,2,1,3).copy();s.hx=s.X.T@s.h@s.X
    def e1(s): return np.linalg.eigvalsh(s.X.T@s.h@s.X)
    def uhf(s,al,na,nb,its=150,seed=0):
        rng=np.random.default_rng(seed);h=s.hx;n=len(h)
        R=rng.normal(size=(n,n))*.05*(seed>0)
        w,c=np.linalg.eigh(h+(R+R.T));Da=c[:,:na]@c[:,:na].T
        w,c=np.linalg.eigh(h-(R+R.T));Db=c[:,:nb]@c[:,:nb].T;Eo=9
        for i in range(its):
            J=np.tensordot(s.G,Da+Db,2);Ka=np.tensordot(s.K,Da,2);Kb=np.tensordot(s.K,Db,2)
            Fa=h+al*(J-Ka);Fb=h+al*(J-Kb);E=.5*np.sum(Da*(h+Fa))+.5*np.sum(Db*(h+Fb))
            ca=np.linalg.eigh(Fa-.3*Da)[1][:,:na];cb=np.linalg.eigh(Fb-.3*Db)[1][:,:nb]
            Na=ca@ca.T;Nb=cb@cb.T;Da=.4*Da+.6*Na;Db=.4*Db+.6*Nb
            if i>10 and abs(E-Eo)<1e-8:break
            Eo=E
        Da,Db=Na,Nb;J=np.tensordot(s.G,Da+Db,2)
        Fa=h+al*(J-np.tensordot(s.K,Da,2));Fb=h+al*(J-np.tensordot(s.K,Db,2))
        return .5*np.sum(Da*(h+Fa))+.5*np.sum(Db*(h+Fb))+v*v/al*s.rep
    def fci2(s,al):   # singlet
        n=len(s.hx);i,j=s.bi;m=len(i);f=np.where(i==j,1/np.sqrt(2),1.)
        d=np.eye(n);h=s.hx
        H=(h[np.ix_(i,i)]*d[np.ix_(j,j)]+h[np.ix_(j,j)]*d[np.ix_(i,i)]+h[np.ix_(i,j)]*d[np.ix_(j,i)]+h[np.ix_(j,i)]*d[np.ix_(i,j)])
        G=s.G[i[:,None],i[None],j[:,None],j[None]]+s.G[i[:,None],j[None],j[:,None],i[None]]
        H=(H+al*G)*f*f[:,None]
        from scipy.linalg import eigh
        return eigh(H,eigvals_only=True,subset_by_index=[0,0])[0]+v*v/al*s.rep
def zero(f,a=.5,b=1.1,n=9):
    if f(b)>0: return None
    if f(a)<0: return -a
    for _ in range(n):
        c=(a+b)/2
        if f(c)<0:b=c
        else:a=c
    return b
def geo(K):
    s=1/2**.5
    return np.array({2:[(0,0,0),(1,0,0)],3:[(0,0,0),(1,0,0),(.5,3**.5/2,0)],4:[(0,0,0),(s,s,0),(s,0,s),(0,s,s)],5:[(0,0,(2/3)**.5),(0,0,-(2/3)**.5)]+[(np.cos(t)/3**.5,np.sin(t)/3**.5,0) for t in(0,2*np.pi/3,4*np.pi/3)],
     6:[(s,0,0),(-s,0,0),(0,s,0),(0,-s,0),(0,0,s),(0,0,-s)],8:[(i,j,k) for i in(0,1) for j in(0,1) for k in(0,1)]}[K],float)
def lobes(nuc,fr=(.5,),cut=1.3):
    L=[]
    for i in range(len(nuc)):
        for j in range(i):
            if np.linalg.norm(nuc[i]-nuc[j])<cut:
                for f in fr:
                    L.append(nuc[i]*f+nuc[j]*(1-f))
                    if f!=.5:L.append(nuc[j]*f+nuc[i]*(1-f))
    return L
