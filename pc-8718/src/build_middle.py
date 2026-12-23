import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from verify import *
import search as S
def job(a):
    kind,v0,v1,seed=a; C=Cells(kind); cy=Cycle(C,kind); Wt,_=S.search(C,v1,seed=seed,iters=100)
    cuts=[v0]; d=5e-5; mn=9
    f=lambda v:cy.run(C.assemble(C.corners(v,*Wt)))
    n=0
    while cuts[-1]<v1:
        a=cuts[-1]; d*=1.25; 
        while True:
            b=min(v1,a+d); n+=1; sl=4*a-f(b)
            if sl>2e-9: break
            d*=.75
            if d<2e-7: return (kind,v0,v1,None,a,sl)
        d=b-a if b<v1 else d; cuts.append(b); mn=min(mn,sl)
    print(kind,v0,v1,'cells',len(cuts)-1,'evals',n,'min slack %.2e'%mn,flush=True)
    return (kind,v0,v1,cuts,Wt.astype(np.uint8),mn)
if __name__=='__main__':
    e=[.5,.501,.5025,.505,.5075,VE]; b=[VE,.515,.52,.525,.53,.535,.54,.55,.56,.57,.58,.59,.6,.61,.62,.64,.66,.68,.70,VMAX]
    jobs=[('edge',e[i],e[i+1],1) for i in range(len(e)-1)]+[('bulk',b[i],b[i+1],1) for i in range(len(b)-1)]
    with Pool(5) as p: r=p.map(job,jobs,chunksize=1)
    bad=[x for x in r if x[3] is None]; print('failed',bad)
    if not bad:
        d={}
        for i,x in enumerate(r): d['c%d'%i]=np.array(x[3]); d['w%d'%i]=x[4]; 
        z=np.load(sys.argv[1]); np.savez_compressed(sys.argv[2],nv=z['nv'],nw=z['nw'],edge=np.array([x[0]=='edge' for x in r]),**d)
