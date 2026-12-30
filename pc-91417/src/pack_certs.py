"""Collect the certificates into certificates.json. usage: pack_certs.py OUTDIR"""
import json,sys
from fractions import Fraction as Fr
o=sys.argv[1]; den=10**7
def fam(f):
    d=json.load(open(o+'/runs/'+f)); r=lambda v:str(Fr(round(v*den),den))
    return dict(d=str(Fr(d['D'])),step=str(Fr(d['step'])),p=[r(v) for v in d['p']],q=[r(v) for v in d['q']])
out={'family':fam('famm_4.5_.125_6e-3.json'),'family_small':fam('famm_2.5_.25_0.01.json'),
 'finite':[json.load(open(o+'/runs/pol_%s.json'%r)) for r in ('3.5','6.5','9.5','10.5','13.5','15.5','6.25','10.25','6.75','10.75')]}
json.dump(out,open(o+'/certificates.json','w'),indent=0)
