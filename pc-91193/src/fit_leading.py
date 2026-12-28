"""Extrapolate both sides of the leading constant. python3 -I fit_leading.py LOWER_BOUND_TEST_TXT
J(delta): powers delta^(j/5), j=0,2,3,4,5. log Z_n/n^2: 1, log(n)/n, 1/n, log(n)/n^2, 1/n^2, 1/n^3."""
import sys,numpy as np
cur=None; J={}; Z={}
for l in open(sys.argv[1]):
    t=l.split()
    if l.startswith('tau2=') and len(t)==1: cur=t[0]; J[cur]=[]; Z[cur]=[]
    elif cur and l.startswith('delta'): J[cur].append((float(t[1]),float(t[t.index('J')+1])))
    elif cur and len(t)==2 and t[0].isdigit(): Z[cur].append((int(t[0]),float(t[1])))
for c in J:
    r=sorted(J[c]); a=[np.linalg.lstsq([[d**(j/5) for j in (0,2,3,4,5)[:k]] for d,_ in r[:k+1]],[v for _,v in r[:k+1]],rcond=None)[0][0] for k in (3,4,5)]
    z=Z[c][-6:]; b=np.linalg.solve([[1,np.log(n)/n,1/n,np.log(n)/n**2,1/n**2,1/n**3] for n,_ in z],[v for _,v in z])[0]
    print(c,'J at delta=0 from three fits',np.round(a,4),' limit of log Z_n/n^2',round(b,4),' largest difference',round(max(abs(x-b) for x in a),4))
