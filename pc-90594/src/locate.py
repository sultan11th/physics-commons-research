# Unvalidated: locate s* with 60-digit-ish integer Taylor arithmetic (no error tracking, fixed step).
import time
P=160; ONE=1<<P
def run(s,R=34,h_=8,N=34):
    # s: scaled int. series about r0=0 replaced by small start series
    a=[s];b=[ONE]
    for k in range(60):
        d=(2*k+2)*(2*k+3)
        x=sum(a[i]*b[k-i] for i in range(k+1))>>P; y=sum(a[i]*a[k-i] for i in range(k+1))>>P
        a.append(-x//d); b.append(-y//d)
    # r0=1
    p=sum(a); q=sum(b); dp=sum((2*k+1)*c for k,c in enumerate(a)); dq=sum((2*k+1)*c for k,c in enumerate(b))
    r=h_  # in units 1/h_
    while r<R*h_:
        A=[p,dp];Q=[q,dq]
        for k in range(N-2):
            x=sum(A[i]*Q[k-i] for i in range(k+1))>>P; y=sum(A[i]*A[k-i] for i in range(k+1))>>P
            d=(k+1)*(k+2)
            A.append(-(x+(k+1)*k*A[k+1])*h_//(r*d)); Q.append(-(y+(k+1)*k*Q[k+1])*h_//(r*d))
        p=q=dp=dq=0
        for k in range(N-1,-1,-1):
            p=p//h_+A[k]; q=q//h_+Q[k]
        for k in range(N-1,0,-1):
            dp=dp//h_+k*A[k]; dq=dq//h_+k*Q[k]
        r+=1
        if p<=0: return -1,r/h_,q,dq
        if dp*r-p*h_>=0: return 1,r/h_,q,dq
    return 0,r/h_,q,dq
t=time.time(); lo,hi=ONE,ONE*6//5
for i in range(70):
    m=(lo+hi)//2; c,r,q,dq=run(m)
    if c==0: break
    if c<0: lo=m
    else: hi=m
    if i==0: print('one shot',time.time()-t,flush=True)
M=(q-dq*r)/ONE; V=dq/ONE
print(i,m/ONE,(hi-lo)/ONE,'s* ~',m*10**30//ONE,'r',r,'M',M,'Vinf',V,'eP',4*V/3/M**2,time.time()-t)
