"""Direct test of the theorem on the exceptional cells: python3 -I direct_test.py SEED COUNT (run in the folder of verify.py).
Integrates the reduced equation over a full period at random points and compares with the four invariants of the half orbit."""
import sys
src=open('verify.py').read().split('if __name__==')[0];exec(src)
rng=np.random.default_rng(int(sys.argv[1]));E=np.argwhere(exceptional_cells());low=np.inf;bad=0;miss=0
P=[(.452084,.893596,.019937)] if sys.argv[1]=='0' else []
while len(P)<int(sys.argv[2]):
    i,j=E[rng.integers(len(E))];P.append((.25+(i+rng.random())/1024,.86+(j+rng.random())*.00025,np.exp(-rng.uniform(1.354,3.9))))
for x,t,b in P:
    e=(1-b*b)/(1+b*b);m=np.abs(red8(Rmat(x,t),e)).max();v=xpoint(x,t,b,b**.5,b**.5,XBox(x,t,1e-9,1e-9))[0].real;c=(np.abs(v)/np.array(BIN)).max();bad+=m<=1.001;miss+=c<=1
    if m<low:low=m;at=(round(float(x),5),round(float(t),5),round(float(e),5))
print("seed %s: %d points, smallest leading modulus %.4g at x,t,e=%s, points without instability %d, points where no invariant leaves its interval %d"%(sys.argv[1],len(P),low,at,bad,miss))
