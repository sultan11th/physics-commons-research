import numpy as np, math, time
from fractions import Fraction as Fr
P=2147483579
def isprime(n): return all(n%q for q in range(2,int(n**.5)+1))
def pick():
    p=(1<<31)-1
    while not (p%4==3 and p%5 in (1,4) and isprime(p)): p-=2
    return p,pow(5,(p+1)//4,p)
def mulmod(A,B,p):
    """matrix product mod p, p<2^31, via 16 bit split"""
    n=A.shape[1];hi=(B>>16).astype(float);lo=(B&65535).astype(float);Ah=(A>>16).astype(float);Al=(A&65535).astype(float)
    # each float product < 2^32*n < 2^53
    hh=np.mod(Ah@hi,p);hl=np.mod(Ah@lo+Al@hi,p);ll=np.mod(Al@lo,p);t=np.mod(hh*65536.,p)
    return ((( (t+hl)%p).astype(np.int64)*65536)%p+ll.astype(np.int64))%p
def invmod(M,p):
    n=len(M);A=np.hstack([M%p,np.eye(n,dtype=np.int64)])
    for c in range(n):
        nz=np.flatnonzero(A[c:,c]);k=c+nz[0]
        if k!=c: A[[c,k]]=A[[k,c]]
        A[c]=mm(A[c],pow(int(A[c,c]),-1,p),p);nz=np.flatnonzero(A[:,c]);nz=nz[nz!=c]
        A[nz]=(A[nz]-mm(A[nz,c][:,None],A[c][None],p))%p
    return A[:,n:]
def mm(a,b,p):
    a=np.asarray(a,np.int64);b=np.asarray(b,np.int64);return (((a>>16)*b%p)*65536+(a&65535)*b)%p
def dixon(Ma,Mb,ra,rb,verb=True):
    """solve (Ma+s Mb)(x+s y)=ra+s rb over Q(sqrt5), integer data. returns integer vectors X,Y and denominator D"""
    t0=time.time();p,s=pick();n=len(Ma);A=np.mod(Ma,p).astype(np.int64);B=np.mod(Mb,p).astype(np.int64);Bs=mm(B,s,p)
    Ip=invmod((A+Bs)%p,p);Im=invmod((A-Bs)%p,p);i2=pow(2,-1,p);i2s=pow(2*s,-1,p)
    if verb: print('inverse mod p %.0fs'%(time.time()-t0),flush=True)
    # limbs of the matrices (signed)
    bits=max(int(abs(v)).bit_length() for M in (Ma,Mb) for v in M.ravel());nl=(bits+20)//21
    def limbs(M):
        sg=np.where(M<0,-1,1);R=abs(M);out=[]
        for _ in range(nl): out.append(((R&((1<<21)-1))*sg).astype(np.int64));R=R>>21
        return out
    LA,LB=limbs(Ma),limbs(Mb);ra=ra.copy();rb=rb.copy();xs=[];ys=[]
    mv=lambda L,x: sum((l@x).astype(object)*(1<<(21*i)) for i,l in enumerate(L))
    def step():
        nonlocal ra,rb
        a=np.mod(ra,p).astype(np.int64);b=mm(np.mod(rb,p).astype(np.int64),s,p);u=mulmod(Ip,((a+b)%p)[:,None],p)[:,0];v=mulmod(Im,((a-b)%p)[:,None],p)[:,0]
        x=mm((u+v)%p,i2,p);y=mm((u-v)%p,i2s,p);xs.append(x);ys.append(y)
        ra=(ra-mv(LA,x)-5*mv(LB,y));rb=(rb-mv(LA,y)-mv(LB,x));ra//=p;rb//=p
    k=0;target=60
    def assemble(v):
        # base-p digits to integers by divide and conquer
        w=[d.astype(object) for d in v];q=p
        while len(w)>1:
            w=[w[i]+(w[i+1]*q if i+1<len(w) else 0) for i in range(0,len(w),2)];q=q*q
        return w[0]
    while True:
        while k<target: step();k+=1
        mod=p**k;x=assemble(xs);y=assemble(ys);nb=math.isqrt(mod)//(1<<40);D=1;ok=True
        for z in (x,y):
            for v in z[:]:
                a=int(v)*D%mod
                if min(a,mod-a)<nb: continue
                r0,r1,s0,s1=mod,a,0,1
                B_=math.isqrt(mod)//4
                while r1>B_: q=r0//r1;r0,r1=r1,r0-q*r1;s0,s1=s1,s0-q*s1
                D*=abs(s1)
                if D>nb: ok=False;break
            if not ok: break
        if ok:
            f=lambda v:(lambda a:a if a<mod-a else a-mod)(int(v)*D%mod)
            X=np.array([f(v) for v in x],object);Y=np.array([f(v) for v in y],object)
            if max(abs(v) for v in list(X)+list(Y))<nb:
                if verb: print('digits',k,'denominator bits',D.bit_length(),'%.0fs'%(time.time()-t0),flush=True)
                return X,Y,D
        target=int(target*1.5)
        if verb: print('steps',k,'%.0fs'%(time.time()-t0),flush=True)
