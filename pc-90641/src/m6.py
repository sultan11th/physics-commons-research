import sys,time; sys.path.insert(0,sys.argv[1]); from multi import *
h=float(sys.argv[2]);mode=sys.argv[3];g=np.array([(0,0,0),(1,0,0),(.5,h,0)],float)
D=[.05,.15,.4,1,2.5,6,16,40,120,400]
ex,lx,fr=(D,[1,4],(.5,)) if "D" in mode else ([.1,.3,1,3,10,30,300],[1,4],(.5,))
extra=[]
c=np.array([.5,h/2.6,0])
if "z" in mode: extra=[c+[0,0,.4],c-[0,0,.4]]
if "l" in mode: fr=(.25,.5)
if "o" in mode: extra+=[g[i]+.35*(g[i]-c) for i in range(3)]
s=Sys(g,ex,lobes(g,fr,1.6)+extra,lx);s.eri()
print(h,mode,len(s.hx),"zero",zero(s.fci2,.6,.7,9),flush=True)
