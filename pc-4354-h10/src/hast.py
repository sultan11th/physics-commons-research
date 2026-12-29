# effect of the missing proposal factor in the burn-in of #9755. usage: hast.py SPINS.npz RESULTS_DIR (both public)
import numpy as np, glob, csv, sys
N=256;Er=-0.760115*N
s=np.unpackbits(np.load(sys.argv[1])['bits'],axis=1)[:,:512].reshape(-1,2,16,16).astype(int)
nh=sum((s*(1-np.roll(s,sh,ax))).sum((1,2,3)) for ax in (2,3) for sh in (1,-1));docc=(s[:,0]*s[:,1]).sum((1,2))
rows={}
for f in glob.glob(sys.argv[2]+'/nv4_*_72.csv'):
    for r in csv.DictReader(open(f)): rows[int(float(r['chain_idx']))]=[float(r[k]) for k in('n_hops','V','e0','c3_raw')]
k=np.array(sorted(rows));R=np.array([rows[i] for i in k]);n=len(k);na=R[:,0];Va=R[:,1]/8;e=R[:,2];c3=R[:,3]
p=lambda nm,x:print('%s %.5f +- %.5f z=%.2f'%(nm,x.mean(),x.std()/len(x)**.5,x.mean()/x.std()*len(x)**.5))
print('start: mean hops %.2f sd %.2f, docc %.3f; archive after burn: hops %.2f docc %.3f'%(nh[k].mean(),nh[k].std(),docc[k].mean(),na.mean(),Va.mean()))
p('paired drift of n_hops',na-nh[k]);p('paired drift of docc',Va-docc[k])
full=nh.var()/nh.mean();print('drift expected at full wrong stationarity: hops +%.3f, docc +%.4f'%(full,np.cov(nh,docc)[0,1]/nh.mean()))
print('corr(n_start,n_after) %.3f'%np.corrcoef(nh[k],na)[0,1],'corr(n,e) %.3f'%np.corrcoef(na,e)[0,1])
def E(w,a): A=e+2*a*e*e+a*a*c3;B=1+2*a*e+a*a*e*e;return ((w*A).mean()/(w*B).mean()+Er)/N
r=np.random.default_rng(0)
for nm,q in(('all 6912',np.arange(n)),('test 2304..6911',np.where(k>=2304)[0])):
    for a in(0,-.03,-.04):
        A=e+2*a*e*e+a*a*c3;B=1+2*a*e+a*a*e*e;w=1/na
        g=lambda i,w:(w[i]*A[i]).sum()/(w[i]*B[i]).sum()/N
        d0=g(q,w)-g(q,np.ones(n));bs=[(lambda i:g(i,w)-g(i,np.ones(n)))(r.choice(q,len(q))) for _ in range(300)]
        print(nm,'a=%g: E %.6f, shift if fully reweighted by 1/n: %.2e +- %.1e'%(a,g(q,np.ones(n))+Er/N,d0,np.std(bs)))
