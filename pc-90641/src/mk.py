import sys,json,time; sys.path.insert(0,sys.argv[1]); from lp import *
# one-sided LP: maximise s with L >= s*wt, F>=.02 ref, F<=ref
def run(name,Ts,fam,Gf,dig=6,far0=True,wtp=1):
    z,q,F,H=mats(Ts,fam,2);r1=np.hypot(z-.5,q);r2=np.hypot(z+.5,q);sig=r1+r2;R=np.hypot(z,q)
    if not far0: F=F[:-1];H=H[:-1]
    ref=1/r1+1/r2; 
    if not far0: ref=ref/(1+R)
    wt=ref/(1+R)**wtp; L=H+Gf(sig)*F;k=len(F);n=len(z);sc=1/np.abs(F/ref).max(1);F=F*sc[:,None];L=L*sc[:,None]
    A=np.vstack([np.c_[-(L/wt).T,np.ones(n)],np.c_[-(F/ref).T,np.zeros(n)],np.c_[(F/ref).T,np.zeros(n)]])
    r=linprog(np.r_[np.zeros(k),-1],A_ub=A,b_ub=np.r_[np.zeros(n),-.001*np.ones(n),np.ones(n)],bounds=[(-60,60)]*k+[(None,None)],method="highs")
    if r.status: print(name,"status",r.status); return
    c=r.x[:-1]; s=(c@L/wt).min(); rel=(c@L/(c@F)*(1+R)).min()
    print(name,"n",k,"slack %.3g"%s,"rel margin*(1+R) %.3g"%rel,"minF/ref %.3g"%(c@F/ref).min(),"max scaled c %.3g"%abs(c).max(),flush=True)
    json.dump(dict(Ts=list(map(float,Ts)),fam=[list(map(float,x)) for x in fam],c=list(map(float,c*sc)),far0=far0),open(sys.argv[1]+"/../runs/"+name+".json","w"))
C0=[(0,.3),(0,.6),(0,1.2),(0,2.4),(2,.5),(2,1.),(2,2.)]
def r_(a): return np.array([float("%.2g"%x) for x in a])
B={"a":(r_(ls(.01,30,9)),fit3.fam([r_(ls(.05,3,5)),r_(ls(.02,3,6))],C0)),
 "b":(r_(ls(.003,30,11)),fit3.fam([r_(ls(.01,3,8)),r_(ls(.003,3,9)),r_(ls(.02,3,6))],C0)),
 "m":(r_(ls(.01,30,8)),fit3.fam([r_(ls(.02,2,6)),r_(ls(.01,2,7))],C0[:4]+C0[5:6])),
 "e":(r_(ls(.001,30,14)),fit3.fam([r_(ls(.003,3,11)),r_(ls(.001,3,12)),r_(ls(.01,3,8)),r_(ls(.02,2,6))],C0))}
j=sys.argv[2];bn=sys.argv[3];al=float(sys.argv[4])
if j=="two": run("two_%s_%g"%(bn,al),*B[bn],lambda s:4*v/(2+s)-al/(2*s))
else: run("one_%s_%g"%(bn,al),*B[bn],lambda s:v*v/al+0*s,far0=False,wtp=0)
