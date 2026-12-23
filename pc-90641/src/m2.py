import sys,time; sys.path.insert(0,sys.argv[1]); from multi import *
np.seterr(all='ignore')
g=geo(2)
for nm,ex,lx,fr,top in (("dense",.02*3.**np.arange(12),[1,3,10],(.5,),1e280),("dense+",.02*3.**np.arange(18),[1,3,10],(.5,),1e280),("wide",.02*3.**np.arange(12),[1,3,10],(.5,),1e100),
   ("lobes",.02*3.**np.arange(12),[1,3,10,30],(.12,.3,.5),1e280),("outer",.02*3.**np.arange(12),[1,3,10,30],(1.12,1.3,.5),1e280)):
    s=Sys(g,ex,lobes(g,fr),lx,top=top); e=s.e1()[0];print(nm,e,.405285/-e,"nb",s.X.shape,flush=True)
# fractional weights of singular function alone, one nucleus
s=Sys([(0,0,0)],[],[],[]);print("single nucleus singular fn: h/S*scale",s.h,flush=True)
