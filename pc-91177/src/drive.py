"""Runs search.py on all sigma pieces with 12 processes. usage: python3 -I drive.py OUTDIR"""
import subprocess,sys,os
H=os.path.dirname(os.path.abspath(__file__)); O=sys.argv[1]
from concurrent.futures import ThreadPoolExecutor
E=[0,.02,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.6,.7,.8,.9,1,1.05,1.1,1.15,1.2,1.225,1.25,1.275,1.3,1.3125,1.325,1.3375,1.35,1.3625,1.375,1.3875,1.4,1.4125,1.425,1.4375,1.45,1.475,1.5,1.55,1.6,1.65,1.7,1.75,1.8,1.9,2,2.1,2.2,2.3,2.5,2.75,3,3.5,4,4.8]
def go(i):
    a,b=E[i],E[i+1]; mode=0 if i==0 else (1 if b<=1.4125 else 2)
    r=subprocess.run([sys.executable,'-I',os.path.join(H,'search.py'),str(a),str(b),str(mode),f'{O}/{i:03d}.bin'],capture_output=True,text=True,env={**os.environ,'OMP_NUM_THREADS':'1'})
    return (r.stdout+r.stderr[-300:]).strip()
os.makedirs(O,exist_ok=True)
import json; json.dump(E,open(O+'/ends.json','w'))
with ThreadPoolExecutor(12) as ex:
    for o in ex.map(go,range(len(E)-1)): print(o,flush=True)
