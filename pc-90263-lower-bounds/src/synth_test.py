import sys, time, random, json
sys.path.insert(0, sys.argv[1])
import zw
import mpmath as mp
t=time.time(); table = zw.bfs_table(int(sys.argv[2])); print("table", len(table), round(time.time()-t,1), flush=True)
def uv_to4(u, v):
    u0,u1 = u; v0,v1 = v
    return (u0+u1+v1, v0, u1+v1, -u1)
def zconj(x):
    r = (x[0],0,0,0)
    for k,cf in zip((9,8,7),(x[1],x[2],x[3])):
        p = zw.wpow(k); r = zw.zadd(r, tuple(cf*e for e in p))
    return r
random.seed(1)
for trial in range(2):
    w=[random.randrange(4)]
    while len(w)<40:
        g=random.randrange(4)
        if g!=zw.INV[w[-1]]: w.append(g)
    M=zw.word_matrix(w); t=time.time()
    b=zw.beam_synth(M, table, width=int(sys.argv[3]))
    ok = b is not None and zw.canon(zw.word_matrix(b))==zw.canon(M)
    print("random40 ->", None if b is None else len(b), ok, round(time.time()-t,1), flush=True)
for fn in sys.argv[4:]:
    for l in open(fn):
        r=json.loads(l)
        for (ua,va),(uc,vc) in r['genuine']:
            a=uv_to4(tuple(ua),tuple(va)); c=uv_to4(tuple(uc),tuple(vc))
            res=[]
            for j in range(10):
                det=zw.wpow(j)
                M=(a, zw.zneg(zw.zmul(det,zconj(c))), c, zw.zmul(det,zconj(a)))
                t=time.time(); b=zw.beam_synth(M, table, width=int(sys.argv[3]))
                ok = b is not None and zw.canon(zw.word_matrix(b))==zw.canon(M)
                res.append((j, zw.disp_p(M)/float(2*mp.asinh(1/(2*mp.sqrt((1+mp.sqrt(5))/2)))), None if b is None else len(b), ok))
            print(r['target'], r['eps'], r['L'], r['k'], [(j, round(h,1), lb, ok) for j,h,lb,ok in res], flush=True)
