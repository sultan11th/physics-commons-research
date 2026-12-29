# usage: python3 -I thermodynamic_integration.py PATH_TO_COMPILED_mc_polyakov   (g++ -O3 -o mc mc_polyakov.cpp)
import numpy as np,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
x,w=np.polynomial.legendre.leggauss(14); b=(x+1)*2.5; w=w*2.5
def run(a):
    N,bb,sd=a; ns=60000 if N==2 else 5000
    o=subprocess.run([sys.argv[1],str(N),repr(float(bb)),str(ns),'500',str(sd),'0'],capture_output=True,text=True).stdout
    s=o.split('1-u=')[1]; return float(s.split('(')[0]),float(s.split('(')[1].split(')')[0])
jobs=[(N,bb,100*N+i) for i,bb in enumerate(b) for N in (4,2)]
with ThreadPoolExecutor(10) as ex: r=list(ex.map(run,jobs))
r4=np.array(r[0::2]);r2=np.array(r[1::2])
d=(r2[:,0]-r4[:,0]); e=np.hypot(r2[:,1],r4[:,1])
for i in range(len(b)): print('b=%.4f 1-u(2)=%.5f 1-u(4)=%.5f'%(b[i],r2[i,0],r4[i,0]))
print('log Q_2(5) = %.3f +- %.3f'%(12*256*(w*d).sum(),12*256*np.sqrt(((w*e)**2).sum())))
