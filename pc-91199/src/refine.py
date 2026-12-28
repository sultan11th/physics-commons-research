import sys; sys.path.insert(0,sys.argv[1])
from core import *
d=np.load(sys.argv[2]); e=d['x']>1e-7; sup=d['P'][np.unique(np.r_[d['i'][e],d['j'][e]])]; h=1/20; t0=time.time()
while time.time()-t0<60:
    P=set()
    for p in sup:
        for a in range(-2,3):
            for b in range(-2,3):
                q=np.round(p+h*np.array([a,b]),10)
                if 0<q[0]<3 and 0<q[1]<3: P.add(tuple(q))
        for k in(1,2): P.add((k,p[1])) if 0<p[1]<3 else 0; P.add((p[0],k)) if 0<p[0]<3 else 0
    net=Net(list(P)); v,w,_=net.solve(lim=15); x,i,j,_=net.net; ks=np.concatenate([[k]*len(a) for k,a in enumerate(net.act)])[:0]
    e=x>1e-8; new=net.P[np.unique(np.r_[i[e],j[e]])]
    print(len(P),'h',h,v,'viol %.1e'%w,'support',len(new),'rods',e.sum(),round(time.time()-t0),flush=True)
    U=[np.c_[L(a,net.P[:,0]),L(a,net.P[:,1])] for a in names]
    np.savez(sys.argv[3],P=net.P,x=x,i=i,j=j,act=np.array([len(a) for a in net.act]))
    same=len(new)==len(sup) and np.allclose(new,sup); sup=new
    if same: h/=2
    if h<1/400: break
