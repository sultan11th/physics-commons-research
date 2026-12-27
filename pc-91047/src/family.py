# Structured symmetric splits at finite n. A_2 = 1, steps from a head, step 2 up to X, then periods (1, 2 repeated q times) until balanced, then 2.
# usage: family.py n outfile procs      (best found in a scan, not optimal)
import sys, math, itertools, importlib.util, os
from multiprocessing import Pool
sp=importlib.util.spec_from_file_location("design",os.path.join(os.path.dirname(os.path.abspath(__file__)),"design.py")); d=importlib.util.module_from_spec(sp); sp.loader.exec_module(d)
n=int(sys.argv[1]); L=math.log(n)
def A2(head,X,q,N):
    top=(n-1)//2; A=[1]
    for h in head: A.append(A[-1]+h)
    while A[-1]+2<=X: A.append(A[-1]+2)
    for _ in range(N): A+= [A[-1]+1]; A+=[A[-1]+2*i for i in range(1,q+1)]
    while A[-1]+2<=top: A.append(A[-1]+2)
    return [a for a in A if a<=top]
def ks(U):
    B=set(U)|{n-1-t for t in U}; r=[]
    for S in (sorted(set(range(n))-B),sorted(B)):
        k=d.Block(S,n).kmin((L-1.5)/2,(L+3)/2,1e-3); r.append(9. if k is None else 2*k-L)
    return r
def job(p):
    head,X,q=p; lo,hi=0,max(1,((n-1)//2-X)//(2*q+1)); best=(9,)
    while hi-lo>1:                        # more periods: block 2 gets worse, block 1 better
        N=(lo+hi)//2; r=ks(A2(head,X,q,N)); best=min(best,(max(r),r[0],r[1],head,X,q,N))
        if r[1]>r[0]: hi=N
        else: lo=N
    for N in (lo,hi): r=ks(A2(head,X,q,N)); best=min(best,(max(r),r[0],r[1],head,X,q,N))
    return best
if __name__=="__main__":
    heads=[(3,),(3,3),(3,3,3),(4,),(4,3),(4,3,3),(5,4,3),(5,3)]
    jobs=[(h,X,q) for h in heads for X in (30,60,120) for q in (1,2,4)]
    with Pool(int(sys.argv[3])) as p, open(sys.argv[2],"w") as f:
        res=sorted(p.imap_unordered(job,jobs),key=lambda t:t[0])
        for r in res: print(*r,file=f)
    print(*res[0])
