# data for the join claim: k=4 plateaus at several Dr for gamma around the join
import sys,json; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from fr import *; import math
out=[]; g=float(sys.argv[1])
for side in (1,-1):
  Dr=1.666; p=pack(np.array([.95*Dr]),np.array([6.]),Dr); e=.29
  for k in range(1,5):
    if k>1: p=split(p,Dr,k-2)
    e,p,r,n=krsb(5.5,Dr,g,p,e,tol=1e-10)
  for i in range(6):
    D,x=unp(p,Dr); 
    if side==1 or i>0: out.append(dict(gamma=g,Dr=Dr,eta=e,D=list(map(float,D)),x=list(map(float,x)),slope=float(-r[3][1]/r[3][0]*Dr),res=float(n[1])))
    Dr*=math.exp(.1*side); e,p,r,n=krsb(5.5,Dr,g,p,e,tol=1e-10,it=30)
out.sort(key=lambda o:o['Dr']); json.dump(out,open('../runs/join_%g.json'%g,'w'))
print(g,[('%.3f'%o['Dr'],'%.2e'%o['slope'],'%.5f'%(5.5*math.exp(o['eta'])),'%.0e'%o['res']) for o in out])
