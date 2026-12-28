"""facial reduction at MUBs and strict feasibility: max t with Phi>=t I at eta=c. args: dir pkl filter out"""
import sys;sys.path.insert(0,sys.argv[1]);from gsdp import *
cst=(3+5**.5)/8;L=4*cst
def mubstrings():
    w=np.exp(2j*np.pi/3);B=[np.eye(3,dtype=complex)]+[np.array([[w**(b*r*r+a*r) for r in range(3)] for a in range(3)]).T/3**.5 for b in range(3)]
    J=list(itertools.product(range(3),repeat=4));V=np.array([np.stack([B[x][:,j[x]] for x in range(4)],1) for j in J]);V=np.concatenate([V,V.conj()])
    V=np.concatenate([V[:,:,list(p)] for p in [(0,1,2,3),(1,0,2,3),(1,2,3,0),(0,2,1,3),(3,1,2,0),(0,1,3,2)]]);return V
def reduce(D,sel=None):
    V=mubstrings();S=np.einsum('sai,sbi->sab',V,V.conj());top=np.linalg.eigvalsh(S)[:,2]-L;top=abs(top)<1e-9;print('top strings',top.sum(),'of',len(V))
    KF=np.where(top[:,None,None],L*np.eye(3)-S,np.eye(3));KP=np.einsum('sai,sbi->sab',V[:,:,:1],V[:,:,:1].conj());out=[];cache={}
    for r in D['R']:
        if sel and not sel(r): continue
        kk=(r['kind'],r['typ'],r['c'])
        if kk not in cache:
            X=(aeval(1,r['gs'],V) if r['typ']==1 else aeval3(r['gs'],V));m=X.shape[1]//2;X=(X[:,:m]+1j*X[:,m:]).reshape(len(X),len(V),3,-1)
            Y=np.einsum('sab,gsbm->gsam',KF if r['kind']=='F' else KP,X).reshape(len(X),-1);cache[kk]=np.concatenate([Y.real,Y.imag],1)
        C=cache[kk].T@r['R'];u,s,vt=np.linalg.svd(np.linalg.qr(np.vstack([C,np.zeros((C.shape[1],C.shape[1]))]),mode='r'));rk=int((s>1e-8*max(1,s[0])).sum());N=vt[rk:].T
        if N.shape[1]==0: continue
        q=dict(r);q['R']=r['R']@N;q['T']=np.matmul(np.matmul(N.T,r['T']),N);q['k']=N.shape[1];q['gapf']=(s[rk-1] if rk else 9,s[rk] if rk<len(s) else 0);out.append(q)
    return dict(R=out,b=D['b'],a=D['a'])
def strict(D,tol=1e-7,itmax=60):
    b=D['b']+cst*D['a'];R=D['R'];m=len(b);a=-sum(np.einsum('mkk->m',r['T']) for r in R)
    # consistency of equations at c
    G=sum(r['T'].reshape(m,-1)@r['T'].reshape(m,-1).T for r in R);w,U=np.linalg.eigh(G);k=w>1e-11*w[-1];print('eqs',m,'rank',k.sum(),'eig gap %.1e %.1e'%(w[k].min()/w[-1],w[~k].max()/w[-1] if (~k).any() else 0),'inconsistent rhs %.1e'%(abs(U[:,~k].T@b).max() if (~k).any() else 0),flush=True)
    U=U[:,k]/np.sqrt(w[k]);D2=dict(R=[dict(r,T=np.tensordot(U.T,r['T'],1)) for r in R],b=U.T@b,a=U.T@a)
    from ipm import prep,ipm;import threadpoolctl
    with threadpoolctl.threadpool_limits(1):
        RR,T,bb,C,c0,s=prep(D2);X,y,Z=ipm(T,bb,C,itmax=itmax,tol=tol,verb=False)
    t=-sum((c*x).sum() for c,x in zip(C,X))-c0;print('max t primal %.3e dual %.3e'%(t,-bb@y-c0),flush=True)
    return t,[x*q*q+t*np.eye(len(x)) for x,q in zip(X,s)]
if __name__=='__main__':
    t0=time.time();D=pickle.load(open(sys.argv[2],'rb'));print('load %.0fs'%(time.time()-t0));D=reduce(D,eval('lambda r:'+sys.argv[3]));print('reduced blocks',len(D['R']),'size',sum(r['k'] for r in D['R']),[ (r['kind'],r['k']) for r in D['R']][:12],'gap',min(r['gapf'][0] for r in D['R']),max(r['gapf'][1] for r in D['R']),'%.0fs'%(time.time()-t0),flush=True)
    for i,r in enumerate(D['R']): r['id']=i
    t,X=strict(D);print('%.0fs'%(time.time()-t0));pickle.dump(dict(D=D,X=X,t=t),open(sys.argv[4],'wb'),protocol=4)
