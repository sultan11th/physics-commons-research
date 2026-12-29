# Fit of one cell with given settings.
import sys; sys.path.insert(0,'work')
from fit2 import *
GAP=[('1.41205','1.41315'),3]
tl,L,c,Ab,name=sys.argv[1],int(sys.argv[2]),eval(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
if tl=='D': F=Fitter(L,'.51811','.51820',gap=GAP,step=.08); t,Gh=.682,1.7693
else: F=Fitter(L,'.515','.5182',step=.08); t,Gh=.68,2.853
t0=time.time(); o=F.cell(c,t,Gh,verbose=True,Ab=Ab,maxit=40,ng=(3,3)); print({k:v for k,v in o.items() if k!='a'},time.time()-t0)
if o['ok']: o.update(tile={'D':'D4','A':'A3'}[tl],L=L); o['mu']=float(o['mu']); open('work/cells10.jsonl','a').write(json.dumps(o)+'\n')
