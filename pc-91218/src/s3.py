import sys;sys.path.insert(0,sys.argv[1]);from ipm import *;import pickle
D=pickle.load(open(sys.argv[2],'rb'))
t11=lambda ty:sum(x==(1,1) for x in ty)
tests={'D<=1':lambda r:r['D']<=1,'D<=3':lambda r:r['D']<=3,'D<=8':lambda r:r['D']<=8,'D<=15':lambda r:r['D']<=15,'F D<=3':lambda r:r['kind']=='P' or r['D']<=3,'P D<=3':lambda r:r['kind']=='F' or r['D']<=3,'P D<=1':lambda r:r['kind']=='F' or r['D']<=1,'F D1':lambda r:r['kind']=='P' or r['D']<=1,
'no20 in F':lambda r:r['kind']=='P' or t11(r['ty'])==4}
for k in sys.argv[3].split(';'):
    R,T,b,C,c0,s=prep(D,tests[k]);
    X,y,Z=ipm(T,b,C,itmax=50,tol=1e-6,verb=False);print(k,'blocks',len(R),sum(r['k'] for r in R),'eta %.7f'%(-b@y-c0),flush=True)
