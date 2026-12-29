# Collects the fitted functionals into certificates.json.
import json,re,glob,sys
from fractions import Fraction as Fr
def J(f):
    try: return [json.loads(l) for l in open(f)]
    except FileNotFoundError: return []
def ints(a,b): 
    o=[]
    for v in a:
        k=Fr(v)*2**b; assert k.denominator==1; o.append(int(k))
    return o
def pt(f,x,gap,bits=30):
    o=json.load(open(f)); assert o['ok'],f
    return dict(L=o['L'],x=x,gap=bool(gap),Ec=o.get('Ec',14),where=o['where'],sense=o['sense'],bits=bits,a=ints(o['a'],bits))
R=['0.51811','0.51820']
points=[pt('work/pt_15_half_1_1_14.json',R,1),pt('work/pt_15_half_-1_1_14.json',R,1),pt('work/pt_15_tet_1_1_18.json',R,1),pt('work/pt_15_tet_-1_1_18.json',R,1)]
allc=[]
for i in (1,2,3,4,5,6,7,8,9,10,11,12): allc+=J(f'work/cells{i}.jsonl')
src={'E0':('0.5','0.50002','0.98',['E0'],'work/gh_7_.5_.502.json',['0.5','0.502']),
 'E1':('0.50002','0.5002','0.95',['E1'],'work/gh_7_.5_.502.json',['0.5','0.502']),
 'C1':('0.5','0.501','0.86',['C1'],'work/gh_7_.5_.502.json',['0.5','0.502']),
 'C0':('0.501','0.502','0.80',['C0'],'work/gh_7_.5_.502.json',['0.5','0.502']),
 'C2':('0.502','0.505','0.75',['C2'],'work/gh_.5_.505.json',['0.5','0.505']),
 'C3':('0.505','0.51','0.70',['C3'],'work/gh_.505_.51.json',['0.505','0.51']),
 'A2':('0.51','0.515','0.68',['A2'],'work/gh_.51_.515.json',['0.51','0.515']),
 'A3':('0.515','0.5182','0.68',['A3'],'work/gh_.515_.5182.json',['0.515','0.5182']),
 'B2':('0.5182','0.5205','0.675',['B2'],'work/gh_7_.5182_.5205.json',['0.5182','0.5205']),
 'B0':('0.5182','0.53','0.65',['B0'],'work/gh_9_.5182_.53.json',['0.5182','0.53']),
 'B1':('0.53','0.5405','0.65',['B1'],'work/gh_9_.53_.5405.json',['0.53','0.5405'])}
def cells(names):
    cs=[c for c in allc if c['tile'] in names]; out=[]
    q=lambda c:[int(round(v*64)) for v in c['cell']]
    # drop cells contained in the union of others (greedy, large cells first)
    cs.sort(key=lambda c:(-(c['cell'][1]-c['cell'][0])*(c['cell'][3]-c['cell'][2]),c['L'])); keep=[]; cov=set()
    for c in cs:
        a,b,p,r=q(c); pix={(i,j) for i in range(a,b) for j in range(p,r)}
        if pix<=cov: continue
        cov|=pix; keep.append(c)
    keep.sort(key=lambda c:q(c))
    return [dict(L=c['L'],cell=q(c),bits=24,a=[ints(v,24) for v in c['a']]) for c in keep]
tiles=[]
for n,(a,b,t,names,gf,gx) in src.items():
    tiles.append(dict(name=n,x=[a,b],gap=False,t=t,upper=pt(gf,gx,0),cells=cells(names)))
tiles.insert(0,dict(name='island',x=R,gap=True,t='0.682',cells=cells(['D0','D2','D3','D4'])))
for t in tiles: print(t['name'],t['x'],t['t'],len(t['cells']),{L:sum(c['L']==L for c in t['cells']) for L in (9,11,13,15)})
s=json.dumps(dict(description='Linear functionals. a are integers, coefficient = a/2^bits. Component order: (m,n), m=1..L, n<m, m+n odd, m+n<=L. Cells: [sigma0,sigma1,phi0,phi1] in units of 1/64, corner order (s0,p0),(s1,p0),(s0,p1),(s1,p1).',points=points,tiles=tiles),separators=(',',':'))
s=s.replace('{"L"','\n{"L"').replace('{"name"','\n{"name"'); open('out/certificates.json','w').write(s+'\n'); print(len(s))
