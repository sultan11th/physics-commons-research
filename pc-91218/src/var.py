import sys;sys.path.insert(0,sys.argv[1]);from face import *
# name Fdeg FE Pdeg PE cmax filter
nm,fd,fe,pd,pe,cm,fl=sys.argv[2:9];t0=time.time()
sF=(tuple(map(int,fd)),int(fe));sP=(tuple(map(int,pd)),int(pe));D=build({1:sF,2:sF},{1:sP,2:sP},int(cm),NP=4,verb=False);D=reduce(D,eval('lambda r:'+fl))
print(nm,'blocks',len(D['R']),'size',sum(r['k'] for r in D['R']),'vars',sum(r['k']*(r['k']+1)//2 for r in D['R']),'%.0fs'%(time.time()-t0),flush=True)
t,X=strict(D,itmax=40);print(nm,'t %.2e'%t,'%.0fs'%(time.time()-t0),flush=True)
if t>1e-9: pickle.dump(dict(D=D,X=X,t=t),open(nm+'.pkl','wb'),protocol=4)
