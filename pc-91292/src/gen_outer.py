# Linear programs for the outer cells (floating point search, not part of the proof). usage: gen_outer.py OUT.json
import numpy as np, sys, json
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
def run(t1,t2,lo,hi,d,deg,target):
    b=np.exp(2*d*np.arange(int(round(lo/d)),int(round(hi/d))+1)); n=len(b)
    tc=(t1+t2)/2; w=(t2-t1)/2
    x=np.linspace(-9,9,901); v=np.exp(2*x); rows=[]; rhs=[]
    for s in np.linspace(-1,1,7):
        B=b+4*(tc+w*s)
        M=b/B*np.exp(-np.minimum(np.outer(v,1/B),700))-np.exp(-np.minimum(np.outer(1/v,1/b),700))
        rows.append(np.hstack([M*s**k for k in range(deg+1)])); rhs.append(x**2)
    A=np.vstack(rows); r=np.concatenate(rhs); m=(deg+1)*n
    q=linprog(np.r_[np.zeros(m),-1],A_ub=np.c_[A,np.ones(len(r))],b_ub=r,bounds=[(-40/t1,40/t1)]*m+[(None,None)],method='highs')
    best=q.x[-1]; goal=min(target,best-0.15*(best-0.559))
    q=linprog(np.ones(2*m),A_ub=np.c_[A,-A],b_ub=r-goal,bounds=[(0,None)]*(2*m),method='highs')
    c=q.x[:m]-q.x[m:]
    print(t1,t2,'best',round(best,5),'goal',round(goal,5),'sum|c|',round(abs(c).sum(),1),'n',n,flush=True)
    return dict(t1=t1,t2=t2,b=[float('%.17g'%z) for z in b],c=[[float('%.10g'%z) for z in c[k*n:(k+1)*n]] for k in range(deg+1)])
E=[.0005,.00075,.001,.0015,.002,.003,.004,.006,.008,.012,.016,.024,.032,.048,.064,.09,.125,.16,.19,.21,.23,.25]
F=[.45,.47,.5,.55,.65,.75,.9,1.1,1.5,2]
from multiprocessing import Pool
def job(a): return run(a[0],a[1],-6,4,1/3,2,.575)
if __name__=='__main__':
    with Pool(10) as P: cells=P.map(job,list(zip(E,E[1:]))+list(zip(F,F[1:])),chunksize=1)
    json.dump(dict(cells=cells),open(sys.argv[1],'w'))
