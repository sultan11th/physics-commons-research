import sys,time;sys.path.insert(0,'work');import gen2;from gen2 import *;from win import Window
def raw(rho,N,th,eta,nb,seed,tmax,lamstop,verbose=0,keepc=.6,nadd=8000,store=None):
    phi=np.arctan(rho);o=cg3(phi,N,tmax,th=th,lamstop=lamstop,nadd=nadd,verbose=verbose,seed=seed,base=base_maker(nb,eta,store),keepc=keepc)
    if o is None or o[4]>1e-6: return None
    M,gr,sel,x,art,lam,_,_=o;x=np.where(x>1e-13,x,0);a=expand(M,gr,sel,x,N);b=expand(M,gr,M.base[0],M.base[1],N);al=[np.concatenate([u,v]) for u,v in zip(a,b)];p=al[1]>=0
    P=merge(*[u[p] for u in al]);S=merge(*[u[~p] for u in al]);return P,S,lam
def join(A,B):
    ka,kb=[np.c_[X[0],X[1],X[2],X[3]] for X in (A,B)];u,iv_=np.unique(np.r_[ka,kb],axis=0,return_inverse=True);iv_=iv_.ravel();n=len(u);wa=np.zeros(n);wb=np.zeros(n);wa[iv_[:len(ka)]]=A[4];wb[iv_[len(ka):]]=B[4];return (u[:,0],u[:,1],u[:,2:8],u[:,8:14]),wa,wb
def pairW(k,w):
    m=w>0;W=np.zeros(len(w),np.int64);W[m]=integerize(k[3].shape[0] and N_,*[z[m] for z in k],w[m]).astype(np.int64);return W
def window(r1,r2,N,eta,nb,tmax=60,lamstop=.7,seed=0,verbose=0,mid=None):
    global N_;N_=N;st=[];th=nodes(np.arctan((r1*r2)**.5 if r2<1 else (r1*r2)**.5),N,0);a=raw(r1,N,th,eta,nb,seed,tmax,lamstop,verbose,store=st);b=raw(r2,N,th,eta,nb,seed,tmax,lamstop,verbose,store=st)
    if a is None or b is None: return None
    k,wa,wb=join(a[0],b[0]);W1,W2=pairW(k,wa),pairW(k,wb);ks,ya,yb=join(a[1],b[1]);fl=1e-6*np.median(np.r_[ya[ya>0],yb[yb>0]]);m=np.maximum(ya,yb)>fl
    return dict(N=N,tau=np.tan(th[:N]),r1=r1,r2=r2,P=k+(W1,W2),S=tuple(z[m] for z in ks)+(ya[m],yb[m]),lam=(a[2],b[2]))
if __name__=='__main__':
    r1,r2,N,eta,nb=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]);t=time.time();ce=window(r1,r2,N,eta,nb)
    if ce is None: print('none');sys.exit()
    print('lam',ce['lam'],'pair',len(ce['P'][4]),'single',len(ce['S'][4]),'t',round(time.time()-t,1),flush=True);t=time.time();w=Window(ce);print('rank',w.rank,'of',w.E-4*2*N+1,'act',int(w.act.sum()),'delta',w.del_,'t',round(time.time()-t,1),flush=True)
    for x in (0,.25,.5,.75,1):
        for h in (1e-9,5e-4,2e-3):
            t=time.time();c=r1+(r2-r1)*x;c=min(max(c,r1+h*c),r2-h*c);ok=w.test(c*(1-h),c*(1+h));print(x,h,ok,'min y ratio',round(w.neg,3),'parts',[float('%.2g'%z) for z in w.parts],'lam',round(w.lam,3),'t',round(time.time()-t,2),flush=True)
