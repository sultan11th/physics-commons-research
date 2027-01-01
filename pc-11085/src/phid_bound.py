# two-step upper bound of the jamming density eta*(Dr) at zero strain for preparation at the dynamical density
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from fr import *
pg=4.806779
for Dr in [float(v) for v in sys.argv[1].split(',')]:
  e,p,r,n=krsb(pg,Dr,0.,pack(np.array([1.3*Dr]),np.array([5.5]),Dr),.41); p=split(p,Dr,0); e,p,r,n=krsb(pg,Dr,0.,p,e); print('PHID k 2 Dr %.3f phi %.5f'%(Dr,pg*math.exp(e)),flush=True)
