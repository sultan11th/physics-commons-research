# Round a search result (opt.py output) to integers. Float only. The result is checked by verify.py.
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1]); import opt
d=json.load(open(sys.argv[2])); nu=d['nu']; x=np.array(d['x']); w=np.array(d['w']); M=10**9
b=[round(v*M) for v in opt.Bk]; opt.IB=M/np.array(b,float); opt.G=2/opt.RP/np.sqrt(opt.IB[:,None]+opt.IB[None,:])
a11,a12,a22,*_=opt.unpack(x); A=[[round(p*M),round(q*M),round(r*M)] for p,q,r in zip(a11,a12,a22)]
Af=np.array(A,float)/M; l1=np.sqrt(Af[:,0]); q=Af[:,1]/l1; y=np.concatenate([np.log(l1),q,np.log(np.sqrt(Af[:,2]-q*q))])
E,w=opt.scf(y,w,nu); E,c=opt.eig(y,w,nu); c=c/abs(c).max()
C=[round(v*10**13) for v in c]; W=[round(v*M) for v in w]
print('float E',E,'N',len(A),'min|c|',min(map(abs,C)))
json.dump(dict(scale=M,A=A,c=C,b=b,w=W,nu0=[23354,10000],s_cross='1.088637079429044995767',s_turn='1.088637079429044995773'),open(sys.argv[3],'w'))
