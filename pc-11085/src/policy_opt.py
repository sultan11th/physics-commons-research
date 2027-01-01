# re-optimise a policy with absolute margins and a smallest last layer
import sys,json; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); import pol; from cert import *; from pol import *
f,Dmin,mg=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); c=json.loads(open(f).read().strip().split('\n')[-1]); D,b,s=[np.array(c[k]) for k in 'Dbs']; pg,Dr,g=c['pg'],c['Dr'],c['gamma']
s0=pol.slacks
def sl(D,V,S,tot,Dr):
  o=s0(D,V,S,tot,Dr); L=len(D); o[1:L]-=mg/D[:-1][::-1]; o[0]=min(o[0]-(mg/D[-1] if S[L]>1 else 0),0.999-S[L]); o[L]-=mg/D[0]; o[L+1]-=mg/(2*Dr)
  if D[-1]<Dmin or s.min()<0: o[:]=-1
  return o
pol.slacks=sl
n=sum(1 for v in D if v>Dmin*1.6); drop=b[n:].sum(); D,b,s=D[:n].copy(),b[:n].copy(),s[:n].copy()
if sys.argv[4]=='1': D=np.r_[D,Dmin*1.1]; b=np.r_[b,min(.5,max(drop,.15))]; s=np.r_[s,s[-1]]
else: b[-1]=min(.9,b[-1]+drop)
best=None; tried=0
for r in range(3):
  e,D,b,s=pol.optimise(pg,Dr,g,D,c['eta']-.001 if best is None else best,b,s,it=25); best=e; print(f,sys.argv[2:],'L',len(D),'phi',pg*math.exp(e),'D',np.round(D[-3:],5),'b',np.round(b,3),flush=True)
  q=dict(pg=pg,Dr=Dr,gamma=g,D=[float('%.7g'%v) for v in D],b=[float('%.7g'%v) for v in b],s=[float('%.7g'%v) for v in s],eta=float(e)); json.dump(q,open('../runs/po_%g_%g_%s_%s.json'%(pg,g,sys.argv[2],sys.argv[4]),'w'))
