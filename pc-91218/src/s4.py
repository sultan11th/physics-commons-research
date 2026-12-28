import sys;sys.path.insert(0,sys.argv[1]);from ipm import *;import pickle
D=pickle.load(open(sys.argv[2],'rb'))
for r in D['R']:
    l=r['lam'];r['rho']='1' if r['D']==1 else ('3' if l[0]-l[1]==1 else '3b');r['c']=tuple(p-q for p,q in r['ty']);r['s']=sum(r['c'])
    r['m']=(r['s']-{'1':1,'3':0,'3b':-1}[r['rho']])   # to be calibrated
print(sorted({(r['rho'],r['s']) for r in D['R']}))
for k in sys.argv[3].split(';'):
    f=eval('lambda r:'+k);t=time.time()
    try:
        R,T,b,C,c0,s=prep(D,f);X,y,Z=ipm(T,b,C,itmax=45,tol=1e-6,verb=False);print('##',k,'| blocks',len(R),sum(r['k'] for r in R),'eta %.7f'%(-b@y-c0),'%.0fs'%(time.time()-t),flush=True)
    except Exception as e: print('##',k,'fail',e)
