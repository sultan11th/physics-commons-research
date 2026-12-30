# find two rational points q0,q1 of M+ (n=8), same chamber S, opposite det sign, straight segment stays in M+ and off the walls
import sys; sys.path.insert(0,sys.argv[1]); from fraction_chain import *
import numpy as np, time
n=8; rng=random.Random(int(sys.argv[2])); t0=time.time()
def info(q):
    r=peel(list(q)+[Fr(1)],n)
    if r is None:return None
    a,u=r
    if min(a)<=0 or min(u)<=0:return None
    P=Fr(1);S=[]
    for i,x in enumerate(a[:-1]):
        P*=x
        if i%2==1:
            if P==1:return None
            S.append(P>1)
    return a,u,tuple(S)
def flt(q):  # quick float version
    return info(q)
# start points: critical chains of the main example (floats -> rational q)
U=[(9.49785505275291,0.631240638532688,1.810366038996248,3.119397418725087e-6,6.505423276970084,0.3961981736430391,1.158913699707612),
(9.843441881867156,0.546741514060229,1.771843335219292,0.01563167861669626,6.2647158057045,0.358257692860379,1.199368091671747),
(10.16903029,0.4363404266,1.741663868,0.08073915624,6.030785451,0.3006195082,1.240821294)]
a=[Fr(x) for x in '2,4,1/4,1,2,2,1/4,1/2'.split(',')]
Q=[chain(a[:7],[Fr(x) for x in u[:6]])[:7] for u in U]
for k in range(3):
    for D in (10**3,10**4,10**5,10**6,10**8):
        q=[Fr(round(x*D),D) for x in Q[k]]; r=info(q)
        if r: print(k,D,r[2],'det',float(detDF(r[0],r[1])),[str(x) for x in q]); break
    else: print(k,'none')
def seg(q0,q1,N=200):
    s=set();sg=[]
    for j in range(N+1):
        y=Fr(j,N); r=info([(1-y)*c+y*d for c,d in zip(q0,q1)])
        if r is None:return j,None,None
        s.add(r[2]); sg.append(detDF(r[0],r[1])>0)
    return N,s,sg.count(True)
qq=[[Fr(round(x*10**8),10**8) for x in z] for z in Q]
print('seg 1-2',seg(qq[1],qq[2]))
