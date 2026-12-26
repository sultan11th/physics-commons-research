"""Collect the stored flows in one file. Usage: make_certificate.py OUT OFF1.json,OFF2.json SYM1.json SYM2.json ..  Numbers are kept to 13 digits."""
import sys, json
f=lambda v:[float('%.13g'%x) for x in v]
D={'off':[],'sym':[]}
for p in sys.argv[2].split(','): o=json.load(open(p)); D['off'].append({'eps':o['eps'],'N':o['N'],'s':o['s'],'v':f(o['off'])})
for p in sys.argv[3:]:
    for q in json.load(open(p)): q['v']=f(q['v']); D['sym'].append(q)
json.dump(D,open(sys.argv[1],'w'))
