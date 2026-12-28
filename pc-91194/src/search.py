"""Search for the box list. usage: python3 -I search.py DIR_OF_VERIFY OUT_FILE SIDE   (SIDE = L or R)"""
import sys,time; sys.path.insert(0,sys.argv[1]); import numpy as np; from verify import *
np.seterr(all="ignore")
K=5.4566366772539; rK=(K+np.sqrt(K*K-4))/2; w=1.0e-7
side=sys.argv[3]; t0=time.time()
if side=="L":
    d=[w*0.9]
    while rK-d[-1]>1.0: d.append(d[-1]*1.35 if d[-1]<0.3 else d[-1]+0.1)
    pts=[max(1.0,rK-t) for t in d][::-1]
else:
    d=[w*0.9]
    while rK+d[-1]<63.99: d.append(d[-1]*1.35 if d[-1]<0.6 else d[-1]*1.1)
    pts=[min(63.99,rK+t) for t in d]
todo=list(zip(pts[:-1],pts[1:])); done=[]; rnd=0
while todo and time.time()-t0<float(sys.argv[4]):
    lo=np.array([t[0] for t in todo]); hi=np.array([t[1] for t in todo])
    res,qf,eps=run(lo,hi,q0=0.0625,N=12,th=0.2)
    new_=[]
    for l,h,s in zip(lo,hi,res):
        if s=="?": m=0.5*(l+h); new_+=[(l,m),(m,h)]
        else: done.append((float(l),float(h),str(s)))
    rnd+=1; print(rnd,len(todo),len(new_),len(done),round(time.time()-t0,1),"max unresolved width",max([b-a for a,b in new_],default=0), new_[0] if new_ else "",new_[-1] if new_ else "",flush=True)
    todo=new_
done.sort()
with open(sys.argv[2],"w") as f:
    for l,h,s in done: f.write("%s %s %s\n"%(l.hex(),h.hex(),s))
print("unresolved",len(todo),"labels",{s:sum(1 for t in done if t[2]==s) for s in "ZG"})
