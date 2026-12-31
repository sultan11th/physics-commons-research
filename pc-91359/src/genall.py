import sys,time,os;sys.path.insert(0,'work');from gen3 import *;import multiprocessing as mp
def job(a):
    for sd in range(3):
        if job1(a,sd): return
def job1(a,sd):
    r1,r2,N,eta,nb,tm=a;fn='work/cert/w_%.5f_%.5f_%d.npz'%(r1,r2,N)
    if os.path.exists(fn): return 1
    t=time.time()
    try:
        ce=window(r1,r2,N,eta,nb,tmax=tm,seed=sd,lamstop=LS)
        if ce is None: print(a,'none',flush=True);return 0
        w=Window(ce);bad=[];wl=0;nm=9;x=r1;h=1e-2;k=0
        while x<r2*(1-1e-9):
            y=min(x*(1+2*h),r2);ok=w.test(x,y)
            if ok: wl=max(wl,w.lam);nm=min(nm,w.neg);x=y;k+=1;h=min(h*1.2,1.5e-2)
            else:
                h/=2
                if h<2e-4: bad.append(round((x-r1)/(r2-r1),3));bad.append((round(w.neg,2),round(w.lam,2)));break
        print(a[:4],'lam %.2f %.2f'%ce['lam'],'OK' if not bad else 'BAD',bad,'sub',k,'maxlam %.3f minratio %.3f'%(wl,nm),'np',len(ce['P'][4]),'ns',len(ce['S'][4]),'t',round(time.time()-t),flush=True)
        if not bad: np.savez_compressed(fn,**{'P%d'%i:z for i,z in enumerate(ce['P'])},**{'S%d'%i:z for i,z in enumerate(ce['S'])},tau=ce['tau'],r=np.array([r1,r2]))
        return not bad
    except Exception as e: print(a,'ERR',repr(e)[:150],flush=True)
LS=float(sys.argv[9]) if len(sys.argv)>9 else .7
if __name__=='__main__':
    lo,hi,w,N,eta,nb,tm=[float(z) for z in sys.argv[1:8]];np_=int(sys.argv[8]);n=int(np.ceil(np.log(hi/lo)/np.log(1+w)));g=[float('%.6g'%z) for z in np.geomspace(lo,hi,n+1)]
    os.makedirs('work/cert',exist_ok=True)
    with mp.get_context('fork').Pool(np_) as p: p.map(job,[(g[i],g[i+1],int(N),eta,int(nb),tm) for i in range(n)],1)
