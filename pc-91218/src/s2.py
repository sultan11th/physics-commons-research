import sys;sys.path.insert(0,sys.argv[1]);from ipm import *;import pickle
D=pickle.load(open(sys.argv[2],'rb'));t=time.time()
R,T,b,C,c0,s=prep(D);X,y,Z=ipm(T,b,C,itmax=int(sys.argv[3]),tol=float(sys.argv[5]),verb=False)
po=sum((c*x).sum() for c,x in zip(C,X));print('eta primal %.9f dual %.9f  c %.9f'%(-po-c0,-b@y-c0,(3+5**.5)/8),'%.0fs'%(time.time()-t))
pickle.dump(dict(X=X,y=y,Z=Z,s=s),open(sys.argv[4],'wb'))
