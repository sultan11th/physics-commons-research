# usage: sim.py OUT Jmax n Omega reps_per_worker workers seed.  Scaled units (block 0 has local density 1).
import os,sys
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,json
from multiprocessing import Pool
import law
def sample(rng,Jm,n,Om):
    d=[2*j+1 for j in range(Jm+1)];o=np.cumsum([0]+[x*n for x in d]);H=np.zeros((o[-1],o[-1]))
    for j in range(Jm+1):
        a=rng.standard_normal((d[j]*n,d[j]*n));H[o[j]:o[j+1],o[j]:o[j+1]]=(a+a.T)*np.sqrt(n/(2*np.pi**2*d[j]))
        if j<Jm:
            s=Om/4*np.sqrt((1/d[j]+1/d[j+1])/(4/3));c=s*rng.standard_normal((d[j]*n,d[j+1]*n))
            H[o[j]:o[j+1],o[j+1]:o[j+2]]=c;H[o[j+1]:o[j+2],o[j]:o[j+1]]=c.T
    return H
ES=np.array([-2,-1,0,1,2.]);NW=8
def job(a):
    Jm,n,Om,seed,reps=a;rng=np.random.default_rng([seed,Jm,n,int(1000*Om)]);P=[];T=[];cnt=0
    for _ in range(reps):
        e,v=np.linalg.eigh(sample(rng,Jm,n,Om));v0=v[:n];m=np.abs(e)<4;P.append((v0[:,m]**2).sum(0));cnt+=m.sum()
        s2=(rng.standard_normal((NW,n))*np.sqrt(2*law.KAP/np.pi)@v0)**2
        for E in ES:
            K=.5*(s2/(e-E)).sum(1);T.append(.5*(s2/(e-E)**2).sum(1)/(1+K*K)/np.pi)
    return np.concatenate(P),np.concatenate(T),cnt/reps/8
def stats(P,T,Jm):
    G=(Jm+1)**2;w=P/P.sum();lt=law.LG[::10];r={}
    r["pbarG"]=P.mean()*G;r["cv2"]=P.var()/P.mean()**2;r["tail"]=float((w*P**-1.5).sum())
    r["pinvhalf"]=float(G*(P**-.5).mean())
    F=law.mix(P,P,lt);cs=np.exp(np.linspace(-.1,2*np.log(Jm+1)+.8,600));r["Dlaw"],r["c"]=law.best(F,lt,cs)
    Ft=np.searchsorted(np.sort(T),np.exp(lt))/len(T);r["KSlaw"]=np.abs(Ft-F).max();r["KSresc"],r["cT"]=law.best(Ft,lt,cs)
    r["tail_over_fit"]=r["tail"]/r["c"]**1.5;r["tail_over_mean"]=r["tail"]/G**1.5;r["P9"]=float(np.mean(P>.9))
    return {k:float(x) for k,x in r.items()}
if __name__=="__main__":
    out,Jm,n,Om,R,W,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7])
    with Pool(W) as pl:z=pl.map(job,[(Jm,n,Om,seed*1000+s,R) for s in range(W)],chunksize=1)
    A=stats(np.concatenate([a[0] for a in z]),np.concatenate([a[1] for a in z]),Jm);A["dens"]=float(np.mean([a[2] for a in z]))
    g=np.array_split(np.arange(W),10);B=[stats(np.concatenate([z[i][0] for i in k]),np.concatenate([z[i][1] for i in k]),Jm) for k in g]
    se={k:float(np.std([b[k] for b in B],ddof=1)/np.sqrt(10)) for k in B[0]}
    P=np.concatenate([a[0] for a in z]);q=np.quantile(P,(np.arange(1000)+.5)/1000)
    rec=dict(Jmax=Jm,n=n,Omega=Om,matrices=R*W,levels=len(P),stats=A,se=se)
    open(out,"a").write(json.dumps(rec)+"\n");np.save(out+f".J{Jm}_n{n}_O{Om}.npy",q.astype(np.float32))
    print(Jm,n,Om,{k:(round(A[k],4),round(se.get(k,0),4)) for k in A},flush=True)
