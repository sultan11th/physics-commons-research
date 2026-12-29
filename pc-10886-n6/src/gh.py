# Upper bound on G(1/2) without assumptions on the spectrum (one functional per interval).
import sys; sys.path.insert(0,'work')
from fit2 import *
L=int(sys.argv[1]); x0,x1=sys.argv[2].split(','); F=Fitter(L,x0,x1)
o=F.point('half',-1,float(sys.argv[3]),verbose=0); o['L']=L;o['gap']=0;o['x']=[x0,x1]; o['Ec']=14
if o['ok']:
    a=np.array(o['a']); I=xmerge(dot(Ball(a[None]),F.W.I,([1],[1])),1); o['G']=float((1-I).up().max())
print(L,x0,x1,o['ok'],o.get('G'),o.get('why'),flush=True)
json.dump(o,open(f'work/gh_{L}_{x0}_{x1}.json','w'))
