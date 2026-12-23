import sys,time; sys.path.insert(0,sys.argv[1]); from multi import *
t0=time.time();cfg=sys.argv[2]
g=geo(3);ex=[.1,.3,1,3,10,30,300];lx=[1,4];fr=(.5,);extra=[]
if cfg=="iso": g[2]=(.5,.7,0)
if cfg=="iso2": g[2]=(.5,1.05,0)
if cfg=="lin": g=np.array([(0,0,0),(1,0,0),(2,0,0.)])
if cfg=="lob3": fr=(.25,.5);lx=[1.5,6]
if cfg=="cent": extra=[g.mean(0)]
if cfg=="z": extra=[g.mean(0)+[0,0,.4],g.mean(0)-[0,0,.4]]
if cfg=="dens": ex=[.05,.15,.4,1,2.5,6,16,40,120,400]
if cfg=="small": ex=[.2,1,4,20]; lx=[2.]
if cfg=="small0": ex=[.2,1,4,20]; lx=[2.];fr=()
if cfg=="tiny": ex=[.3,2,15]; lx=[2.]
s=Sys(g,ex,lobes(g,fr,1.1)+extra,lx,top=1e280 if cfg!="top60" else 1e60);s.eri();E=[s.fci2(a) for a in(.60,.62,.64,.66)]
print(cfg,len(s.hx),"zero",zero(s.fci2,.55,.8,12) if len(s.hx)<40 else np.interp(0,-np.array(E),[.6,.62,.64,.66]),"E",np.round(E,5),"%.0fs"%(time.time()-t0),flush=True)
