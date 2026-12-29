import sys; sys.path.insert(0,sys.argv[1])
import allsdp2
from allsdp2 import *
from fractions import Fraction as Fr
import json
S=pickle.load(open(sys.argv[1]+'/allS.pkl','rb'))
v,z,X,gap,it=ipm2([A0[i] for i in S],[A[i] for i in S],B@c,mu=1e-1,end=float(sys.argv[2])); print('dual value',v+c@y0-gap,'gap',gap)
# unscale: C raw basis; X_raw=d X d
dd=[1/np.sqrt(np.tensordot(y0,bl[i][1],1).diagonal()) for i in S]
Xr=[d[:,None]*x*d for d,x in zip(dd,X)]
off={}; q=5
for k,L in B22.items(): off[k]=q; q+=len(L)*(len(L)+1)//2
cols=[];num=[];siz=[];pos=[]
for bi,i in enumerate(S):
    k=bl[i][0]; m=len(Xr[bi]); q=off[k]
    for a in range(m):
        for b in range(a,m):
            cols.append([x*(1 if a==b else 2) for x in co[q]]); q+=1; num.append(Xr[bi][a,b]); siz.append((Xr[bi][a,a]*Xr[bi][b,b])**.5); pos.append((bi,a,b))
siz=np.array(siz); tgt=[Fr(1,4),Fr(9,10),Fr(3,2),Fr(1)]+[Fr(0)]*84
Af=np.array([[float(x) for x in c_] for c_ in cols]).T; As=Af*siz; rs=np.linalg.norm(As,axis=1); As=As/rs[:,None]
As1=As[1:]; sv=np.linalg.svd(As1,compute_uv=False); print('cond',sv[0]/sv[-1])
E=2**150
xe=[Fr(round(Fr(x)*E),E) for x in num]
def resid(xe): return [tgt[l]-sum((x*cols[q][l] for q,x in enumerate(xe) if cols[q][l]),Fr(0)) for l in range(88)]
Ls=[np.linalg.cholesky(x) for x in Xr]
def Jmat():
    J=[]
    for bi,i in enumerate(S): J.append(np.einsum('pa,lpq,qb->lab',Ls[bi],bl[i][1],Ls[bi]).reshape(88,-1))
    return np.concatenate(J,1)
idx={p:q for q,p in enumerate(pos)}
def step(r):
    J=Jmat()[1:]; rf=np.array([float(x) for x in r[1:]]); mx=max(abs(rf)); n=np.linalg.norm(J,axis=1); Q_,R_=np.linalg.qr((J/n[:,None]).T); u=Q_@np.linalg.solve(R_.T,rf/mx/n); o=0; de=np.zeros(len(num)); 
    for bi in range(len(S)):
        m=len(Ls[bi]); U=u[o:o+m*m].reshape(m,m); o+=m*m; U=(U+U.T)/2; D_=Ls[bi]@U@Ls[bi].T
        for a in range(m):
            for b in range(a,m): de[idx[bi,a,b]]=D_[a,b]
    return de,mx,np.linalg.norm(u)*mx,np.linalg.cond(R_)
for k in range(14):
    r=resid(xe); de,mx,rel,cd=step(r); print(k,'%.1e rel %.1e cond %.0e'%(mx,rel,cd),end=' | ')
    if mx<1e-33: break
    xe=[x+Fr(round(Fr(float(d))*Fr(mx)*E),E) for x,d in zip(xe,de)]
print(); lam=r[0]; print('lambda',float(lam))
mn=[]
for bi in range(len(S)):
    m=len(Xr[bi]); G=np.zeros((m,m))
    for x,p,s in zip(xe,pos,siz):
        if p[0]==bi: G[p[1],p[2]]=G[p[2],p[1]]=float(x)/s
    mn.append(np.linalg.eigvalsh(G)[0])
print('min scaled eig',['%.1e'%x for x in mn])
# reduce digits: round entries relative to size later; save ints over 2^150
json.dump(dict(den_log2=150,blocks=[dict(J=int(bl[i][0][0]),sign=bl[i][0][1],pairs=[list(p) for p in B22[bl[i][0]]],X=[str(x*E) for x,p in zip(xe,pos) if p[0]==bi]) for bi,i in enumerate(S)]),open(sys.argv[1]+'/allcert.json','w'))
print('size',__import__('os').path.getsize(sys.argv[1]+'/allcert.json'), 'max raw X %.1e'%max(abs(np.array(num))))
