"""Direct search for the minimum of F at spin j. usage: multistart_high.py j seed seconds. A search, not a proof."""
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from multistart import run
j=float(sys.argv[1]); s=int(sys.argv[2]); T=time.time(); b=9e9; n=0; c=0
while time.time()-T<float(sys.argv[3]):
    o,_,_=run(j,40,s+1000*n); n+=1
    for v,_ in o:
        if v<b-1e-6: b=v;c=1
        elif v<b+1e-6: c+=1
print('j',j,'starts',40*n,'smallest F found %.8f'%b,'hits',c)
