# Edge-to-centre design of the proof at finite n: A_2 = 1, then steps from a schedule [(step,count),...], then steps 1,2 (N times), then step 2.
# usage: design.py n "4x3,3x3" [W]   -> for each N the two block constants 2*kappa_i - log n
import sys, math
import numpy as np
H=1/16
def pattern(sched,N,top):
    A=[1]
    for st,ct in sched:
        for _ in range(ct): A.append(A[-1]+st)
    for _ in range(N): A.append(A[-1]+1); A.append(A[-1]+2)
    while A[-1]+2<=top: A.append(A[-1]+2)
    return [a for a in A if a<=top]
def blocks(sched,N,n):
    top=(n-1)//2; A2=set(pattern(sched,N,top)); A2|={n-1-t for t in A2}
    return sorted(set(range(n))-A2),sorted(A2)
class Block:
    def __init__(s,S,n,W=250):
        s.S=S; s.W=W; W=s.W; s.x=np.arange(int(-W/H),int((n//2+3+W)/H)+1)*H
        q=np.zeros(len(s.x)); c=np.zeros(len(s.x),int); S_=np.array(S,float)
        for i in range(0,len(S),64):
            d=S_[None,i:i+64]-s.x[:,None]; a=np.abs(d); z=a<1e-9; a[z]=1
            q+=np.log(a).sum(1)-1e6*z.sum(1); c+=(d<0).sum(1)
        s.q=q; s.s=1.0-2*(c%2)
        s.m=len(S); s.u=np.abs(np.arange(int(-W/H),int(W/H)+1)*H)
    def val(s,y,ker):
        c=int(round((y+s.W)/H)); w=len(s.u)//2; lo=c-w
        a=max(0,lo); b=min(len(s.x),c+w+1); e=s.q[a:b]+ker[a-lo:b-lo]
        return float(np.dot(s.s[a:b],np.exp(e-e.max())))
    def ok(s,kap):
        ker=-kap*s.u-np.log1p(np.exp(-2*kap*s.u)); S=s.S
        if s.val(S[0],ker)<=0: return False
        for k in range(1,s.m//2+1):
            if k>s.m-1: break
            if (-1)**k*s.val((S[k-1]+S[k])/2,ker)>0: continue
            if (-1)**k*s.val(S[k],ker)>0: continue
            g=S[k]-S[k-1]
            if not any((-1)**k*s.val(S[k-1]+round(f*g/H)*H,ker)>0 for f in (.65,.8,.9)): return False
        return True
    def kmin(s,lo,hi,tol=2e-4):
        if not s.ok(hi): return None
        while hi-lo>tol:
            m=(lo+hi)/2
            if s.ok(m): hi=m
            else: lo=m
        return hi
if __name__=="__main__":
    n=int(sys.argv[1]); sched=[tuple(map(int,p.split('x'))) for p in sys.argv[2].split(',')] if sys.argv[2] else []
    L=math.log(n); r=[]
    a,b=0,(n//2)//3
    def ev(N):
        out=[]
        for S in blocks(sched,N,n):
            k=Block(S,n).kmin((L-2)/2,(L+6)/2); out.append(9 if k is None else 2*k-L)
        return out
    while b-a>1:                       # block 2 constant grows with N, block 1 constant falls
        N=(a+b)//2; r.append((N,)+tuple(ev(N)))
        if r[-1][2]>r[-1][1]: b=N
        else: a=N
    for N in (a,b): r.append((N,)+tuple(ev(N)))
    best=min(r,key=lambda t:max(t[1:]))
    print(n,sys.argv[2],"N=%d c1=%.4f c2=%.4f c=%.4f"%(best+(max(best[1:]),)),flush=True)
