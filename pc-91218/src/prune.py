import sys;sys.path.insert(0,sys.argv[1]);from ex4 import *
import scipy.linalg as sl
t0=time.time();Z,rhs,Ts=load();Tl=float(sys.argv[2]);nmz=[sl.null_space(np.eye(1)) for _ in Ts]
# constraint row space from kernel: C = complement of N
Cs=[sl.null_space(r['Nf'].T).T for r in Z['R']];keep=[list(range(T.shape[1])) for T in Ts];ok=None
deg_=[[sum(co[0][1][1]) for co in r['cb']] for r in Z['R']]
def test(keep):
    Qs=[];T2=[]
    for C,k,T in zip(Cs,keep,Ts):
        N=sl.null_space(C[:,k],rcond=1e-9);Qs.append(N);t=T[:,k][:,:,k];T2.append(np.matmul(np.matmul(N.T,t),N))
    t,X,inf=strictf(T2,rhs);return t,[Q@x@Q.T for Q,x in zip(Qs,X)],inf,[Q.shape[1] for Q in Qs]
t,F,inf,sz=test(keep);print(t,sz,flush=True);tmin=float(sys.argv[3]);batch=40;ban=set()
while time.time()-t0<Tl and batch>=1:
    sc=[(F[i][a,a],i,k) for i in range(5) for a,k in enumerate(keep[i]) if (i,k) not in ban];sc.sort();rm={(i,k) for _,i,k in sc[:batch]}
    k2=[[k for k in keep[i] if (i,k) not in rm] for i in range(5)];t,F2,inf,sz=test(k2);good=t>tmin and inf['inc']<1e-11
    print('%.0fs'%(time.time()-t0),'batch',batch,'t %.2e'%t,'ok' if good else 'no',[len(k) for k in k2],sz,'inc %.0e rank %d'%(inf['inc'],inf['rank']),flush=True)
    if good: keep,F=k2,F2;pickle.dump(keep,open(sys.argv[4],'wb'))
    elif batch==1: ban|=rm;batch=1
    else: batch=batch//2
