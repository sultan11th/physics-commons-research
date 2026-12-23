import sys,json,time;sys.path.insert(0,sys.argv[1]);from multi import *;import gauss
from scipy.linalg import eigh
np.set_printoptions(linewidth=150)
which=sys.argv[2]; top=1e200
def build(nuc,ex,lobs,lx,a0=2.):
    s=3.**np.arange(np.ceil(np.log(a0)/np.log(3)),np.log(top)/np.log(3));w=(1-np.log(s/a0)/np.log(top/a0));w[0]*=.6;w=w*s**-.25
    fn=[]
    for R in nuc:
        fn.append(dict(e=[float(x) for x in s],R=[float(x) for x in R],w=[float("%.9g"%x) for x in w]))
        fn+=[dict(e=[float(x)],R=[float(y) for y in R],w=[1.]) for x in ex]
    for R in lobs: fn+=[dict(e=[float(x)],R=[float(y) for y in R],w=[1.]) for x in lx]
    return fn
t=time.time()
if which=="h2p":
    nuc=[[0,0,0],[1,0,0]];ex=[.02,.06,.2,.6,2,6,20,60,200,600,2000,10000]
    fn=build(nuc,ex,[[.5,0,0]],[1,3,10]);cert=dict(nuclei=nuc,functions=fn)
    h,S=gauss.contracted(cert);h=(h.a+h.b)/2;S=(S.a+S.b)/2
    w,U=np.linalg.eigh(S);g=w>1e-8;X=U[:,g]/np.sqrt(w[g]);e,c=np.linalg.eigh(X.T@h@X);c=X@c[:,0]
    cert["c"]=[float("%.8g"%x) for x in c]; a,b=gauss.one_electron(cert)
    print("energy",a.a/b.b,a.b/b.a,"norm",b.a,b.b,"alpha<",.4052847346/-(a.b/b.b),"maxc",abs(c).max(),"%.0fs"%(time.time()-t))
else:
    al=float(sys.argv[3]);H=float(sys.argv[4]);nuc=[[0,0,0],[1,0,0],[.5,H,0]];ex=[.1,.3,1,3,10,30,300];lob=[[.5,0,0],[.25,H/2,0],[.75,H/2,0]]
    fn=build(nuc,ex,lob,[1,4]);cert=dict(nuclei=nuc,functions=fn)
    s=Sys(nuc,ex,lob,[1,4],top=top);s.eri()
    # same basis order; overwrite one-body with certified contraction
    h,S=gauss.contracted(cert);h=(h.a+h.b)/2;S=(S.a+S.b)/2;d=1/np.sqrt(np.diag(S));print("diff",abs(S*d*d[:,None]-s.S).max(),abs(h*d*d[:,None]-s.h).max(),"%.0fs"%(time.time()-t))
    n=len(s.hx);i,j=s.bi;f=np.where(i==j,1/np.sqrt(2),1.);D=np.eye(n);hx=s.hx
    HH=(hx[np.ix_(i,i)]*D[np.ix_(j,j)]+hx[np.ix_(j,j)]*D[np.ix_(i,i)]+hx[np.ix_(i,j)]*D[np.ix_(j,i)]+hx[np.ix_(j,i)]*D[np.ix_(i,j)])
    G=s.G[i[:,None],i[None],j[:,None],j[None]]+s.G[i[:,None],j[None],j[:,None],i[None]]
    e,x=eigh((HH+al*G)*f*f[:,None],subset_by_index=[0,0]);x=x[:,0]*f;C=np.zeros((n,n));C[i,j]=x;C=(C+C.T)/np.sqrt(2)*1.
    C=s.X@C@s.X.T;C=C*d*d[:,None];C/=np.sqrt(np.trace(C@S@C@S));cert["C"]=[[float("%.8g"%v) for v in r] for r in C]
    print("float E",e[0]+(2/np.pi)**2/al*s.rep,"maxC",abs(C).max(),"nb",n)
    al2=(int(round(al*1000)),1000)
    E,N,e1,r=gauss.two_electron(cert,al2);print("total",E.a,E.b,"norm",N.a,N.b,"e1",e1.a,e1.b,"rep",r,"%.0fs"%(time.time()-t))
json.dump(cert,open(sys.argv[1]+"/../runs/"+which+".json","w"))
