import sys,json,time;sys.path.insert(0,sys.argv[1]);import barta;from barta import *
import fit3,lp
C=json.load(open(sys.argv[1]+"/../runs/"+sys.argv[2]+".json"));kind=sys.argv[3];al=eval(sys.argv[4])
# compare with plain floating point
rng=np.random.default_rng(1);r=10**rng.uniform(-4,2,8);u=rng.uniform(-1,1,8);z=.5+r*u;q=r*np.sqrt(1-u*u)
F,H=fit3.basis(np.array(C["Ts"]),[(int(l),c,t) for l,c,t in C["fam"]],z,q)
if not C["far0"]:F=F[:-1];H=H[:-1]
c=np.array(C["c"]);sg=r+np.hypot(z+.5,q);g=(2/np.pi)**2*al[1]/al[0] if kind=="const" else 8/np.pi/(2+sg)-al/2/sg
f=c@F;L=c@H+g*f;o=0*r+1
p,l=trial(C,kind,al,"N",J(con(r),con(o),con(0*o)),J(con(u),con(0*o),con(o)));print(np.abs(p.v.a/(r*f)-1).max(),np.abs(l.v.a/(r*L)-1).max(),(l.v.b-l.v.a).max())
k=1 if C["far0"] else 2
p,l=trial(C,kind,al,"F",J(con(1/r),con(o),con(0*o)),J(con(u),con(0*o),con(o)));print(np.abs(p.v.a/(r**k*f)-1).max(),np.abs(l.v.a/(r**2*L)-1).max())
t=time.time();print(sys.argv[2],check(C,kind,al,maxboxes=int(sys.argv[5])),"%.0fs"%(time.time()-t))
