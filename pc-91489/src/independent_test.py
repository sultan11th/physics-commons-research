"""Independent tests, not part of the proof.  python3 -I independent_test.py words SEED | clear SEED | lemmas SEED | optimise R SEED
words:    builds random contact words as explicit curves in space and compares length and area with the arc table of verify.py.
optimise: minimises the length of a free polygon from P to P with area 2pi mod 4pi, from random starts.
          Vertices and edge midpoints stay outside the caps. The cap radius is raised in steps up to R. Heuristic."""
import sys, os, importlib.util, numpy as np
P = np.array([0, 0, 1.]); n = [np.array([np.cos(a), np.sin(a), 0]) for a in 2*np.pi*np.arange(3)/3]
def area(X):                                  # signed area of a closed polygon by a fan from P
    x, y = X[:-1], X[1:]
    return 2*np.arctan2(np.cross(x, y)@P, 1+x@P+y@P+(x*y).sum(1)).sum()
def circ(c, a, th, m=4000):                   # rotate a about c by th
    s = np.linspace(0, th, m)[:, None]
    return np.cos(s)*a+np.sin(s)*np.cross(c, a)+(1-np.cos(s))*(c@a)*c
def load():
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'verify.py')
    sp = importlib.util.spec_from_file_location('v', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
def words(seed):
    V = load(); rng = np.random.default_rng(seed); worst = 0; done = 0; used = set()
    pick = lambda q: q[rng.integers(len(q))]
    while done < 400:
        R, t = np.radians(rng.uniform(30, 60)), np.radians(rng.uniform(15, 90) if rng.random() < .4 else rng.uniform(60, 90)); H, h = R+t, t-R
        with np.errstate(all='ignore'):
            q3 = np.sqrt(3); c, s = np.cos, np.sin
            b = np.array([np.pi, np.arccos(q3/np.tan(H)), 2*np.arcsin(q3/2/s(H)), np.arccos(c(t)/s(H)), np.arccos(-1/np.tan(t)/np.tan(H)), np.arccos(c(H)/s(t)),
             np.arccos((-.5-c(h)*c(H))/s(h)/s(H)), np.arccos((c(H)+c(h)/2)/(q3/2*s(h))), np.arccos((c(h)+c(H)/2)/(q3/2*s(H))),
             np.arccos(c(t)/s(h)), np.arccos(-1/np.tan(t)/np.tan(h)), np.arccos(c(h)/s(t))])
        if h <= 0: b[6:] = np.nan
        def pos(i, u, rad): return c(rad)*n[i]+s(rad)*(c(u)*P+s(u)*np.cross(P, n[i]))
        def centre(i, ty, u): return pos(i, u, H) if ty == 'A' else pos(i, u+np.pi, h)
        z = pick(V.ENT); i = rng.integers(3); ty = z[1]; exists = lambda *q: not any(np.isnan(b[np.nonzero(x)[0]]).any() for x in q)
        if not exists(z[2], z[3], z[4][1]): continue
        ua = z[3]@np.nan_to_num(b)
        used.add('in'+z[0]+ty); C = centre(i, ty, ua); th = z[2]@np.nan_to_num(b); pts = [circ(C, P, th)]; L = th*s(t); A = (1-c(t))*th+z[4][1]@np.nan_to_num(b)
        err = np.linalg.norm(pts[-1][-1]-pos(i, ua, R)); steps = rng.integers(0, 5); ok = True
        for k in range(steps+1):
            last = k == steps; tab = [w for w in (V.EXI if last else V.ARC) if w[1] == ty]; z = pick(tab)
            tz, ud = (z[2], z[3]) if last else (z[3], z[4]); po = z[4] if last else z[6]
            if not exists(tz, ud, po[1]) or (not last and not exists(z[5])): ok = False; break
            ud = ud@np.nan_to_num(b); th = tz@np.nan_to_num(b); sg = 1 if ty == 'A' else -1
            a = np.mod(sg*(ud-ua), 2*np.pi)+2*np.pi*rng.integers(0, 2); u = np.linspace(ua, ua+sg*a, 4000)[:, None]
            pts.append(c(R)*n[i]+s(R)*(np.cos(u)*P+np.sin(u)*np.cross(P, n[i]))); start = pts[-1][-1]; C = centre(i, ty, ud)
            pts.append(circ(C, start, th)); L += a*s(R)+th*s(t); A += -(1-c(R))*sg*a+(1-c(t))*th+po[0]*2*np.pi/3+po[1]@np.nan_to_num(b)
            err = max(err, abs(C@start-c(t)))
            if last: err = max(err, np.linalg.norm(pts[-1][-1]-P)); used.add('out'+z[0]+ty)
            else:
                i2 = (i+(1 if po[0] > 0 else -1)) % 3; ua = z[5]@np.nan_to_num(b); err = max(err, np.linalg.norm(pts[-1][-1]-pos(i2, ua, R)))
                used.add(ty+z[2]+z[0]); i, ty = i2, z[2]
        if not ok: continue
        X = np.vstack(pts); X /= np.linalg.norm(X, axis=1)[:, None]
        Ln = np.linalg.norm(np.diff(X, axis=0), axis=1).sum(); d = (area(X)-A)/(4*np.pi); d = abs(d-round(d))*4*np.pi
        worst = max(worst, err, abs(Ln-L)*.1, d*.1); done += 1
    print('words: %d random words, %d of 20 arc kinds used, largest mismatch %.2e (curve sampling error about 1e-6)' % (done, len(used), worst))
    return worst < 1e-5
def optimise(Rd, seed, N=48, starts=5):
    from scipy.optimize import minimize
    V = load(); V.mp.mp.dps = 30; R = np.radians(Rd); w, t = V.m_root(V.mp.radians(V.mp.mpf(Rd))); Am, be, d, pe, _ = V.m_angles(V.mp.radians(V.mp.mpf(Rd)), t)
    al = {'SS': 2*Am-2*d+2*V.mp.pi, 'SL': 2*Am+2*V.mp.pi, 'aba': 4*Am-2*d+2*V.mp.pi}[w]; th = {'SS': 2*pe+be, 'SL': 2*V.mp.pi+be, 'aba': 2*pe+2*be}[w]
    F = float(V.mp.sin(t)*th+np.sin(R)*al); rng = np.random.default_rng(seed); NN = np.array(n); res = []; cut = 0
    def full(x): return np.vstack([P, x.reshape(-1, 3), P])
    def fg(x): D = np.diff(full(x), axis=0); return N*(D**2).sum(), 2*N*(D[:-1]-D[1:]).ravel()
    def dA(x):
        X = full(x); a, b = X[:-1], X[1:]; u = np.cross(a, b)@P; v = 1+a@P+b@P+(a*b).sum(1); m = 2/(u*u+v*v)
        ga = (m*v)[:, None]*np.cross(b, P)-(m*u)[:, None]*(P+b); gb = (m*v)[:, None]*np.cross(P, a)-(m*u)[:, None]*(P+a)
        return (gb[:-1]+ga[1:]).ravel()
    def con(x): return np.concatenate([[2*np.sin((area(full(x))-2*np.pi)/4)], (x.reshape(-1, 3)**2).sum(1)-1])
    def jcon(x):
        J = np.zeros((N, x.size)); J[0] = np.cos((area(full(x))-2*np.pi)/4)/2*dA(x); y = x.reshape(-1, 3)
        for k in range(N-1): J[k+1, 3*k:3*k+3] = 2*y[k]
        return J
    G = np.kron(np.eye(N-1), NN)
    def mid(x): X = full(x); m = X[1:-2]+X[2:-1]; return (np.cos(R)*np.linalg.norm(m, axis=1)[:, None]-m@NN.T).ravel()   # edge midpoints outside the caps
    def jmid(x):
        X = full(x); m = X[1:-2]+X[2:-1]; g = np.cos(R)*(m/np.linalg.norm(m, axis=1)[:, None])[:, None, :]-NN[None]; J = np.zeros((3*(N-2), x.size))
        for k in range(N-2): J[3*k:3*k+3, 3*k:3*k+3] = g[k]; J[3*k:3*k+3, 3*k+3:3*k+6] = g[k]
        return J
    cons = [dict(type='eq', fun=con, jac=jcon), dict(type='ineq', fun=lambda x: np.cos(R)-G@x, jac=lambda x: -G), dict(type='ineq', fun=mid, jac=jmid)]
    for _ in range(starts):
        s = np.linspace(0, 1, N+1)[1:-1, None]; X = P*rng.uniform(.2, 1)+sum(rng.normal(size=3)*np.sin(np.pi*k*s)*2/k for k in range(1, 6)); X /= np.linalg.norm(X, axis=1)[:, None]
        x = X.ravel()
        for Rc in [q for q in (45, 51, 55, 57, 58.3, 59.2) if q < Rd]+[Rd]:      # continuation: raise the cap radius in steps
            R = np.radians(Rc); last = Rc == Rd
            r = minimize(fg, x, jac=True, method='SLSQP', constraints=cons, options=dict(maxiter=300 if last else 120, ftol=1e-9 if last else 1e-6))
            if np.isfinite(r.x).all(): x = r.x
        if abs(con(r.x)).max() < 1e-6 and (np.cos(R)-G@r.x).min() > -1e-6:
            Y = full(r.x); q = np.linspace(0, 1, 21)[:, None, None]; Z = (1-q)*Y[:-1]+q*Y[1:]; Z /= np.linalg.norm(Z, axis=2)[..., None]
            depth = Rd-np.degrees(np.arccos(np.clip((Z@NN.T).max(), -1, 1)))       # how deep an edge cuts into a cap
            if depth > 0.05: cut += 1; continue
            res.append((2*np.arcsin(np.linalg.norm(np.diff(Y, axis=0), axis=1)/2).sum(), max(depth, 0)))
    res.sort(); print('optimise: R=%s predicted F=%.5f (%s), best polygon %.5f (enters a cap by %.4f deg), %d of %d starts kept, %d rejected (edge deeper than 0.05 deg in a cap), lengths %s' % (Rd, F, w, *(res[0] if res else (np.nan, np.nan)), len(res), starts, cut, ' '.join('%.3f' % q[0] for q in res)))
def lemmas(seed):
    """Lemmas 9, 10 and 11 at random points: signs and monotonicity from the raw definitions, by differences."""
    V = load(); mp = V.mp; mp.mp.dps = 30; rng = np.random.default_rng(seed); bad = 0; D = 0; h = mp.mpf(10)**-10
    fN = lambda R, t: (lambda z: 2*mp.pi*(1-mp.cos(t))-(2*mp.pi/3-z[1]*mp.cos(t)+2*z[0]*mp.cos(R))+2*(mp.pi-z[4]-z[3]*mp.cos(t)-z[2]*mp.cos(R))-2*mp.pi)(V.m_angles(R, t))
    G = lambda R: V.m_f('SS', R, 2*mp.pi/3-R)
    for _ in range(300):
        R = mp.radians(mp.mpf(rng.uniform(30, 60))); t0 = (mp.pi/2-R)/2; ts = V.m_tstar(R); u = mp.mpf(rng.uniform(.001, .999))
        bad += not G(R) < 0; bad += not G(R+h) < G(R); bad += not abs(V.m_f('SL', R, ts)-V.m_f('aba', R, ts)) < 1e-20; bad += not abs(V.m_f('SS', R, t0)-V.m_f('SL', R, t0)) < 1e-13
        t = t0+u*(2*mp.pi/3-R-t0); bad += not V.m_f('SS', R, t+h) < V.m_f('SS', R, t)
        t = t0+u*(ts-t0); bad += not V.m_f('aba', R, t+h) < V.m_f('aba', R, t)
        if R > mp.radians(36): bad += not V.m_f('SL', R, t+h) > V.m_f('SL', R, t); bad += not V.m_f('SL', R+h, V.m_tstar(R+h)) < V.m_f('SL', R, ts); bad += not V.m_f('SL', R+h, t0-h/2) < V.m_f('SL', R, t0)
        else: bad += not V.m_f('SL', R, t) > 0
        t = mp.pi/2-R+u*mp.pi/6; bad += not fN(R, t+h) > fN(R, t); bad += not fN(R, t) < 0; D += 1
    print('lemmas: %d random radii, %d violations of Lemmas 9, 10, 11' % (D, bad))
def clear(seed):
    """Lemmas 7 and 10 geometry: SS never enters a cap, SL and aba do not when delta <= A, long end arcs flagged as colliding do."""
    rng = np.random.default_rng(seed); c, s = np.cos, np.sin; w = -9.; hit = 9.; cnt = [0, 0, 0]; NN = np.array(n)
    for _ in range(4000):
        R, t = np.radians(rng.uniform(30, 60)), np.radians(rng.uniform(15, 90)); H, h = R+t, t-R
        def C(u, rad): return c(rad)*n[0]+s(rad)*(c(u)*P+s(u)*np.cross(P, n[0]))
        def depth(cen, a, th): return (circ(cen, a, th, 1500)@NN.T).max()-c(R)
        if c(t) <= s(H):
            d = np.arccos(c(t)/s(H)); pe = np.arccos(-1/np.tan(t)/np.tan(H)); k = np.sqrt(3)/np.tan(H)
            if H <= 2*np.pi/3 and t < np.pi/2:
                w = max(w, depth(C(d, H), P, pe)); cnt[0] += 1
                A = np.arcsin(np.clip(k, -1, 1)); be = 2*np.arcsin(min(1, np.sqrt(3)/2/s(H))); u = np.pi-A; cen = C(u, H)     # S arc 1 -> 0
                x = (s(R)*cen+s(t)*n[0])/s(H); w = max(w, depth(cen, x, -be))
                if d <= A: w = max(w, depth(C(-d, H), P, 2*np.pi-pe)); cnt[1] += 1
            z = [-c(H)/2+q*np.sqrt(3)/2*s(H)*s(d) for q in (1, -1)]
            if any(c(H)+1e-3 < y < (c(h) if h > 0 else 2)-1e-3 for y in z): hit = min(hit, depth(C(-d, H), P, 2*np.pi-pe)); cnt[2] += 1
        if h > 0 and c(t) <= s(h):
            d = np.arccos(c(t)/s(h)); pt = np.arccos(-1/np.tan(t)/np.tan(h)); y = -c(h)/2+np.sqrt(3)/2*s(h)*s(d)
            if c(H)+1e-3 < y < c(h)-1e-3: hit = min(hit, depth(C(-d, h), P, 2*np.pi-pt)); cnt[2] += 1
    print('clear: %d SS and %d SL/aba geometries, largest cap entry %.1e (should be about 0), %d flagged long end arcs, smallest entry %.1e (should be positive)' % (*cnt[:2], w, cnt[2], hit))
if __name__ == '__main__':
    lemmas(int(sys.argv[2])) if sys.argv[1] == 'lemmas' else clear(int(sys.argv[2])) if sys.argv[1] == 'clear' else words(int(sys.argv[2])) if sys.argv[1] == 'words' else optimise(float(sys.argv[2]), int(sys.argv[3]))
