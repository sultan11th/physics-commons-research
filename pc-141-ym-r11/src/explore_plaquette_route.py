import numpy as np
from scipy.special import ive
from scipy.optimize import minimize_scalar as ms
lz=lambda c: np.log(ive(1,2*c))+2*c-np.log(c)
def Fup(b):
    def f(h):
        m=ive(2,2*h)/ive(1,2*h); return 6*b*(2-m**2-m**4)+3*(2*h*m-lz(h))
    r=ms(f,bounds=(b/2,8*b),method='bounded'); return r.fun,r.x
def Flow(b,N):
    s=3*N**4-3; c=6*N**4*b/s; return s/N**4*(2*c-lz(c))
def du(b,N):
    F,h=Fup(b); r=ms(lambda x:(F-Flow(x,N))/(12*(b-x)),bounds=(.05*b,.95*b),method='bounded'); return r.fun,r.x,h,F
def eps(b,N,d,M):
    # smallest eps consistent
    def ok(e):
        u=1-d-e*d; q=u**N
        S=.25*(1+4*sum(q**j for j in range(1,N//2))+2*q**(N//2))
        r=1-M/S
        return 3*max(r,0)**N>e, S, r
    lo,hi=0,3.
    for _ in range(60):
        m=(lo+hi)/2
        if ok(m)[0]: lo=m
        else: hi=m
    return lo,ok(lo)[1],ok(lo)[2]
for N,bs in ((8,(7,7.5,8,8.5,9,9.5,10,11,12,16)),(16,(18,20,22,23,24,25,26,28,32)),(24,(36,40,42,44,46,48,52))):
    for b in bs:
        d,x,h,F=du(b,N); M=((1+2/b)**N-1)/8
        e,S,r=eps(b,N,d,M); 
        P=(1+min(e,e*e))/(1+e)**2
        print(N,b,'1-u<=%.4f b1=%.2f h=%.2f F=%.3f M=%.4f S=%.4f rho=%.4f eps>=%.5f Q<=%.4f'%(d,x,h,F,M,S,r,e,P**8))

for N in (10,12,14):
  for b in np.arange(9,24,.5):
    d,x,h,F=du(b,N);M=((1+2/b)**N-1)/8;e,S,r=eps(b,N,d,M);P=((1+min(e,e*e))/(1+e)**2)**8
    if P<.9696: print('first',N,b,P);break
