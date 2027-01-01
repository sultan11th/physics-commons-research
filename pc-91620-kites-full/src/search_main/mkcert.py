import json,os
PARS=[[2,0.3,0.1,0.03,0.05,4,0.1,0,0.1],[2,0.15,0.1,0.05,0.05,4,0.1,0,0.1],[8,0.3,0.1,0.03,0.05,3,0.1,0,0.1],[8,0.15,0.1,0.05,0.05,3,0.1,0,0.1]]
R={}
for f in sorted(os.listdir('runs/fin')):
    if not f.endswith('.txt'):continue
    ua,ub,rest=f.split(',');r=R.setdefault(ua,dict(ua=float(ua),ub=float(ub),mid=float(rest[0]),boxes=[],trees=[],neg=[]))
    for l in open('runs/fin/'+f):
        if not l.strip().endswith('}'):continue
        l=json.loads(l)
        if (l.get('box') or l.get('neg') or [0,0,0])[1]>.65625 and (l.get('box') or l.get('neg') or [0,0,0,0])[3]>.86+1e-9:continue
        if 'box' in l:r['boxes'].append([*l['box'],l['k'],l['p']]);r['trees'].append(l['tree'])
        if 'neg' in l:r['neg'].append(l['neg'])
        if 'fail' in l:print('fail',f,l)
C=dict(pars=PARS,rings=sorted(R.values(),key=lambda r:r['ua']),edge=json.load(open('runs/edge.json')));json.dump(C,open('out/certificate.json','w'));print([(r['ua'],len(r['boxes']),len(r['neg'])) for r in C['rings']],os.path.getsize('out/certificate.json'))
