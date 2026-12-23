import sys,time; sys.path.insert(0,sys.argv[1]); from multi import *
ex=[.03,.1,.3,1,3,10,30,100,1000]
g=geo(2)
for fr,lx in(((.5,),[1,3,10]),((.2,.5),[1,3,10,30]),((.1,.25,.5),[1,3,10,30,100])):
    s=Sys(g,ex,lobes(g,fr),lx); e=s.e1()[0];print("K2N1",e,.405285/-e,"nb",s.X.shape,flush=True)
ex=[.1,.3,1,3,10,30,300]
for K,occ in((2,[(1,1)]),(3,[(1,0),(1,1),(2,1)]),(4,[(1,0),(1,1),(2,1),(2,2)]),(5,[(1,1),(2,1),(2,2),(3,2)])):
    g=geo(K);t=time.time();s=Sys(g,ex,lobes(g),[1,4]);s.eri()
    for o in occ: print(K,o,"UHF alpha",zero(lambda a:min(s.uhf(a,*o),s.uhf(a,*o,seed=1))),"FCI" if o==(1,1) else "",zero(lambda a:s.fci2(a)) if o==(1,1) and len(s.hx)<60 else "",len(s.hx),"%.0fs"%(time.time()-t),flush=True)
