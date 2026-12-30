# polish all centres to 200 digits (untrusted step) and write certificate.json. args: folder with the branch files, output file
import json, sys, mpmath as mp
mp.mp.dps=320
from fractions import Fraction as Fr
def poly(a,u):
    p0=[mp.mpf(1)];p1=[a[0],mp.mpf(1)]
    for j in range(1,len(a)):
        r=[mp.mpf(0)]*(j+2)
        for q,x in enumerate(p1): r[q+1]+=x; r[q]+=a[j]*x
        for q,x in enumerate(p0): r[q+1]-=u[j-1]*x
        p0,p1=p1,r
    return p1
def polish(a,u):
    n=len(a); am=[mp.mpf(x.numerator)/x.denominator for x in a]; u=[mp.mpf(x) for x in u]
    for it in range(40):
        b=poly(am,u); F=mp.matrix([b[q]-mp.binomial(n,q)*(-1)**(n-q) for q in range(1,n)]); J=mp.matrix(n-1,n-1)
        for c in range(n-1):
            v=u[:];v[c]+=1;w=poly(am,v)
            for q in range(1,n): J[q-1,c]=(w[q]-b[q])*u[c]
        d=mp.lu_solve(J,-F); s=max(abs(x) for x in d); u=[x*(1+y) for x,y in zip(u,d)]
        if s<mp.mpf(10)**-230: return u
    raise SystemExit('no convergence')
out=[]
main=[Fr(x) for x in '2,4,1/4,1,2,2,1/4,1/2'.split(',')]
U=[['9.49785505275291','0.631240638532688','1.810366038996248','3.119397418725087e-6','6.505423276970084','0.3961981736430391','1.158913699707612'],
['9.843441881867156','0.546741514060229','1.771843335219292','0.01563167861669626','6.2647158057045','0.358257692860379','1.199368091671747'],
['10.16903029','0.4363404266','1.741663868','0.08073915624','6.030785451','0.3006195082','1.240821294']]
def add(name,a,us):
    ps=[polish(a,u) for u in us]; out.append({'name':name,'a':[str(x) for x in a],'u':[[mp.nstr(x,200,min_fixed=1,max_fixed=0) for x in p] for p in ps]}); print(name,len(ps),[mp.nstr(min(p),4) for p in ps])
add('main n=8',main,U)
for n,i,e in ((10,2,'0.01'),(12,3,'0.001')):
    d=json.load(open('%s/br_%d_%d_%s.json'%(sys.argv[1],n,i,e))); k=2*i;l=n-k;P=1-Fr(e); b=Fr(2)
    add('near wall n=%d i=%d'%(n,i),[1/b]*(k-1)+[b**(k-1)*P]+[b**(1-l)/P]+[b]*(l-1),d['u'])
json.dump(out,open(sys.argv[2],'w'),indent=0)
