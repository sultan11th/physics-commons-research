# filt.py POOL OUT TOP NMIN WORKERS : keep velocity solutions that admit positive gaps.
# The full word is the prefix, the centre contact and the mirrored reversed prefix.  Its valid (gaps, times) form a
# convex set that is invariant under reflection with time reversal, so the motion may be taken invariant.  The program
# has only the prefix contacts: unknown initial gaps, contact times, middle time T and margin s.  The free lines of the
# particles after the prefix are symmetric at time T (lines only: some prefix contacts may happen later than T).
import sys
import numpy as np
from multiprocessing import Pool
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
def masses(n,z):return [1.0 if i in(0,n) else z[min(i,n-i)-1] for i in range(n+1)]
def half_lp(n,M,u):
    d=n//2;P=len(u);N=n+P+2;iT=n+P;iS=N-1    # variables: gaps 0..n-1, times, T, s
    v=[0.]*(n+1);v[0]=1.;gap=[np.eye(N)[i] for i in range(n)];last=[None]*(n+1);A=[];Ae=[]
    # gap[i] = intercept form: gap(t) = row + (v[i+1]-v[i]) t
    for k,i in enumerate(u):
        r=gap[i].copy();r[n+k]+=v[i+1]-v[i];Ae.append(r)
        for j in(i,i+1):
            q=np.zeros(N);q[n+k]=-1;q[iS]=1
            if last[j] is not None:q[n+last[j]]=1
            A.append(q);last[j]=k
        a,b=M[i],M[i+1];V=(a*v[i]+b*v[i+1])/(a+b);x,y=2*V-v[i],2*V-v[i+1]
        gap[i]=gap[i].copy();gap[i][n+k]+=(v[i+1]-v[i])-(y-x)
        if i:gap[i-1]=gap[i-1].copy();gap[i-1][n+k]+=v[i]-x
        if i+1<n:gap[i+1]=gap[i+1].copy();gap[i+1][n+k]+=y-v[i+1]
        v[i],v[i+1]=x,y
    mid=[]
    for i in range(n):r=gap[i].copy();r[iT]+=v[i+1]-v[i];mid.append(r)
    for i in range(d):Ae.append(mid[i]-mid[n-1-i])
    if n%2:Ae.append(mid[d])
    for i in range(n):
        q=np.zeros(N);q[i]=-1;q[iS]=1;A.append(q)
    for j in range(n+1):
        q=np.zeros(N);q[iT]=-2;q[iS]=1    # last prefix contact of j precedes the mirror image of the last one of n-j
        for h in(j,n-j):
            if last[h] is not None:q[n+last[h]]+=1
        A.append(q)
    q=np.zeros(N);q[:n]=1;A.append(q);b=[0.]*(len(A)-1)+[1000.]
    c=np.zeros(N);c[iS]=-1
    r=linprog(c,A_ub=csr_matrix(np.array(A)),b_ub=b,A_eq=csr_matrix(np.array(Ae)),b_eq=[0.]*len(Ae),bounds=[(None,None)]*(N-1)+[(None,1)],method='highs')
    return (r.x[-1],r.x[:n]) if r.status==0 else (-1,None)
def job(l):
    t=l.split();n=int(t[0]);d=n//2;P=int(t[2]);z=[float(x) for x in t[3:3+d]];u=[int(a) for a in t[4+P:]]
    try:s=half_lp(n,masses(n,z),u)[0]
    except Exception:s=-1
    return l,n,float(t[1]),s
if __name__=='__main__':
    by={}
    for l in open(sys.argv[1]):
        t=l.split(None,2)
        if len(t)>2:by.setdefault(int(t[0]),[]).append((float(t[1]),l))
    J=[l for n in by if n>=int(sys.argv[4]) for m,l in sorted(by[n],reverse=True)[:int(sys.argv[3])]]
    with Pool(int(sys.argv[5])) as p:R=p.map(job,J,chunksize=4)
    ok=[r for r in R if r[3]>1e-5];open(sys.argv[2],'w').writelines(r[0] for r in ok)
    print('tested',len(R),'realizable',len(ok))
    for r in sorted(ok,key=lambda r:-r[2])[:6]:print('ok ',r[1],r[2],r[3])
    for r in sorted([r for r in R if r[3]<=1e-5],key=lambda r:-r[2])[:6]:print('bad',r[1],r[2],r[3])
