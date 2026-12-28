import sys; sys.path.insert(0,sys.argv[1])
from core import *
n=int(sys.argv[2]); mode=sys.argv[3]; g=grid(n)[1:-1]
P=[(u,v) for u in g for v in g]; net=Net(P); X=net.P
inn=lambda q,a,b: (q[:,0]>a+1e-9)&(q[:,0]<a+1-1e-9)&(q[:,1]>b+1e-9)&(q[:,1]<b+1-1e-9)
bad=np.zeros(len(net.I),bool)
if 'D' in mode:
    c=inn(X,0,2); bad|=((net.I==net.D)&c[net.J])|((net.J==net.D)&c[net.I])
if 'H' in mode:
    c=inn(X,2,0); bad|=((net.I==net.H)&c[net.J])|((net.J==net.H)&c[net.I])
ok=np.where(~bad)[0]; new=-np.ones(len(bad),int); new[ok]=np.arange(len(ok))
net.act=[new[a][new[a]>=0] for a in net.act]; net.I=net.I[ok]; net.J=net.J[ok]; net.Dm=[d[ok] for d in net.Dm]
v,w,_=net.solve(lim=45); print(n,mode,v,'viol %.1e'%w)
x,i,j,_=net.net; print('  rods',[(tuple(net.P[i[e]]),tuple(net.P[j[e]]),round(x[e],3)) for e in np.argsort(-x)[:8] if x[e]>1e-6])
