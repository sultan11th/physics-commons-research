import sys,time; sys.path.insert(0,sys.argv[1]); from multi import *
ex=[.1,.3,1,3,10,30,300]
K=int(sys.argv[2]);occ=eval(sys.argv[3]);g=geo(K);s=Sys(g,ex,lobes(g),[1,4]);s.eri()
if K==2: print("K2N1",s.e1()[0],.405285/-s.e1()[0])
for o in occ:
    print(K,o,"UHF",zero(lambda a:min(s.uhf(a,*o),s.uhf(a,*o,seed=1)),.4,1.1,8),"FCI",zero(lambda a:s.fci2(a),.4,1.1,8) if o==(1,1) and len(s.hx)<60 else "",len(s.hx),flush=True)
