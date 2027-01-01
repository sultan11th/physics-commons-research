import sys,json,time;sys.argv=['x','code'];sys.path.insert(0,'code')
from edgecover import *
D=json.load(open('runs/edge.json'));C=np.array([g[:6] for g in D['good']]+[[*n,.3,1.] for n in D['neg']]);mis=[];X0=1/np.sqrt(3)
def un(b,C):
    b=list(b)
    for a in range(3):
        if len(C):C=C[(C[:,2*a]<b[2*a+1])&(C[:,2*a+1]>b[2*a])]
    if not len(C):mis.append(b);return
    full=np.all([(C[:,2*a]<=b[2*a])&(C[:,2*a+1]>=b[2*a+1]) for a in range(3)],0)
    if full.any():return
    for a in range(3):
        v=np.r_[C[:,2*a],C[:,2*a+1]];v=v[(v>b[2*a])&(v<b[2*a+1])]
        if len(v):
            m=v[np.argmin(abs(v-(b[2*a]+b[2*a+1])/2))];c,d=b[:],b[:];c[2*a+1]=m;d[2*a]=m;un(c,C);un(d,C);return
    raise RuntimeError
sys.setrecursionlimit(10000)
T=[(.25,.45,.07),(.45,.5,.055),(.5,.63,.04),(.63,.7,.055),(.7,1.,.075)]
for a,b,l in T:
    mis.clear();un((a,b,0.,l,.3475,1.),C);m=np.array(mis);u=sorted(set(tuple(np.round(q[:4],5)) for q in mis));print((a,b,l),len(mis),[tuple(map(float,q)) for q in u[:12]],u[-1] if u else '')
# neg det for the outer x parts
for xa,xb in ((.25,.32),(.86,1.)):
    x=np.linspace(xa,xb,13);l=np.linspace(0,.075,5);i,j=[v.ravel() for v in np.meshgrid(range(12),range(4),indexing='ij')];print(xa,xb,negdet(x[i],x[i+1],l[j],l[j+1]).all())
