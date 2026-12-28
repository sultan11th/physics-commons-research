import sys;sys.path.insert(0,sys.argv[1]);from dixon import *;import pickle
Z=pickle.load(open('ex5a.pkl','rb'));Ma,Mb,ra,rb=Z['Ma'],Z['Mb'],Z['ra'],Z['rb'];n=len(Ma);cg=[]
for c in range(n): g=math.gcd(*map(int,Ma[:,c]),*map(int,Mb[:,c]));cg.append(g);Ma[:,c]//=g;Mb[:,c]//=g
for q in range(n):
    g=math.gcd(*map(int,Ma[q]),*map(int,Mb[q]))
    if g>1: print('row content',q,g)
print('bits',max(int(abs(v)).bit_length() for M in (Ma,Mb) for v in M.ravel()))
X,Y,D=dixon(Ma,Mb,ra,rb)
print('num bits',max(abs(v) for v in list(X)+list(Y)).bit_length());assert all(sum(int(a)*int(x)+5*int(b)*int(y) for a,b,x,y in zip(Ma[q],Mb[q],X,Y))==D*ra[q] and sum(int(a)*int(y)+int(b)*int(x) for a,b,x,y in zip(Ma[q],Mb[q],X,Y))==D*rb[q] for q in range(n)),'exact check';print('exact check ok')
from mpmath import mp,mpf;mp.dps=60
val=[(mpf(int(x))/D+mp.sqrt(5)*mpf(int(y))/D)/Z['dd']/g for x,y,g in zip(X,Y,cg)];R=10**10
e=[abs(float(v)/R-Z['Y'][i][a,b]) for v,(i,a,b) in zip(val,Z['J'])];print('max change of pivot entries',max(e))
for i in range(5):
    M=np.array([[float(v)/R for v in r] for r in Z['Yi'][i]])
    for v,(k,a,b) in zip(val,Z['J']):
        if k==i: M[a,b]=M[b,a]=float(v)/R
    d=1/np.sqrt(np.diag(M));print(i,'min eig (diagonal scaled) %.3e'%np.linalg.eigvalsh(M*d[:,None]*d)[0],'orig %.3e'%np.linalg.eigvalsh(M)[0])
pickle.dump(dict(X=X,Y=Y,D=D,cg=cg),open('ex6.pkl','wb'))
