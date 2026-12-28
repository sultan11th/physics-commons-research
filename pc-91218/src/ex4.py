import sys;sys.path.insert(0,sys.argv[1]);from ex1 import *
from ipm import prep,ipm;import threadpoolctl
c5=(3+5**.5)/8
def load():
    Z=pickle.load(open('ex3.pkl','rb'));nc=Z['nc'];rhs=np.zeros(nc)
    for f,x in Z['b'].items(): rhs[f]+=float(x)
    for f,x in Z['a'].items(): rhs[f]+=c5*float(x)
    Ts=[]
    for r in Z['R']:
        n=len(r['cb']);T=np.zeros((nc,n,n))
        for (a,b),v in r['T'].items():
            for f,x in v.items(): T[f,a,b]=T[f,b,a]=float(x)
        Ts.append(T)
    return Z,rhs,Ts
def strictf(Ts,rhs,tol=1e-7,itmax=45,verb=False,wt=None):
    """max t: sum <T,Y>=rhs, Y>=t W"""
    m=len(rhs);w=wt or [np.eye(T.shape[1]) for T in Ts];a=-sum(np.einsum('mkl,kl->m',T,q) for T,q in zip(Ts,w))
    G=sum(T.reshape(m,-1)@T.reshape(m,-1).T for T in Ts);d=1/np.sqrt(np.diag(G)+1e-300);d[np.diag(G)<1e-20]=0;Gs=G*d[:,None]*d;e,U=np.linalg.eigh(Gs);k=e>1e-10*e[-1]
    inc=abs(U[:,~k].T@(d*rhs)).max() if (~k).any() else 0;zero=abs(rhs[d==0]).max() if (d==0).any() else 0
    U=(U[:,k]/np.sqrt(e[k])).T*d
    D2=dict(R=[dict(T=np.tensordot(U,T,1)) for T in Ts],b=U@rhs,a=U@a)
    import io,contextlib;bf=io.StringIO()
    with threadpoolctl.threadpool_limits(1),contextlib.redirect_stdout(bf): RR,T,bb,C,c0,s=prep(D2);X,y,Z=ipm(T,bb,C,itmax=itmax,tol=tol,verb=False)
    t=-sum((c*x).sum() for c,x in zip(C,X))-c0;return t,[x*q*q+t*v for x,q,v in zip(X,s,w)],dict(rank=int(k.sum()),gap=(e[k].min()/e[-1],e[~k].max()/e[-1] if (~k).any() else 0),inc=max(inc,zero))
if __name__=='__main__':
    t0=time.time();Z,rhs,Ts=load();Ns=[r['Nf'] for r in Z['R']];Qs=[np.linalg.qr(N)[0] for N in Ns]
    Tq=[np.einsum('ka,mkl,lb->mab',Q,T,Q,optimize=True) for Q,T in zip(Qs,Ts)];t,X,inf=strictf(Tq,rhs);print('t %.3e'%t,inf,'%.0fs'%(time.time()-t0),[ '%.1e %.1e'%tuple(np.linalg.eigvalsh(x)[[0,-1]]) for x in X])
