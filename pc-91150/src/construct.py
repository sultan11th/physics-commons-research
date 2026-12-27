"""Explicit pair of nonnegative unit-yield fits for the critical regime (two plateaus plus transport)."""
import sys
from mpmath import mp, mpf, sqrt, findroot
mp.dps = 60
P = lambda x: x*(x+2)
W = lambda x: (1+x)**2
D = lambda x: x**4*(11*x**3+77*x**2+217*x+175)/210

def bis(f, lo, hi, n=210):
    """root of f with f(lo)>0>f(hi)"""
    for _ in range(n):
        m = (lo+hi)/2
        if f(m) > 0: lo = m
        else: hi = m
    return (lo+hi)/2

def halfcell(M):
    """pieces of f with f'''=48u: list of (v,kappa), knots (t,J)"""
    v, k, st, kn = mpf(1), mpf(16), [(mpf(1), mpf(16))], []
    for _ in range(M):
        q = lambda x: -1+k*(x-v)**2/2+8*v*(x-v)**3+2*(x-v)**4
        d2 = lambda w: bis(lambda d: 2-4*w*d**3-2*d**4, mpf(0), mpf(1), 200)
        def tang(w):
            r = w-v; d = d2(w); g = 24*w*d+8*d*d
            a = (-g-(k+48*v*r+24*r*r))/2; b = -(k*r+24*v*r*r+8*r**3); c = 1-q(w)
            return b*b-4*a*c, w-b/(2*a), d, g
        A = v+bis(lambda r: 2-(k*r*r/2+8*v*r**3+2*r**4), mpf(0), mpf(2))
        w = bis(lambda w: tang(w)[0], A, A+2, 190)
        _, t, d, g = tang(w)
        kn.append((t, k+48*v*(w-v)+24*(w-v)**2+g))
        v, k = w+d, 24*w*d+16*d*d
        st.append((v, k))
    return st, kn

class Half:
    def __init__(s, M):
        s.st, s.kn = halfcell(M)
        s.a = [v+bis(lambda r: 2-(k*r*r/2+8*v*r**3+2*r**4), mpf(0), mpf(2)) for v, k in s.st]
    def ev(s, m, u):
        """value, slope, curvature of the last piece of the half-cell with m knots"""
        v, k = s.st[m]; y = u-v
        return (-1+k*y*y/2+8*v*y**3+2*y**4, k*y+24*v*y*y+8*y**3, k+48*v*y+24*y*y)

def build(N, c, x1, n1, n2, mu, kap=mpf(1)/100, y8=None, H=None):
    N0 = N; eps = mpf(c)*mpf(N)**(-mpf(9)/2); C3 = 6*sqrt(mpf(3))
    nu = mpf(1)/10
    H = H or Half(int(mu)+2)
    pieces = []   # right to left: (left, right, S, F''(left+), F''(right-), interior [(x,Hatom)])
    def cap(p, q, S, J_q, F0, G0, F1, G1):
        """F with value/slope (F0,G0) at p and (F1,G1) at q, S constant, one interior knot"""
        l = q-p; Jp = J_q+S*l; T0 = (1+p)*S-3*Jp
        # F'''=12(T0+4S s): particular 2T0 s^3+2S s^4
        r0 = F1-F0-G0*l-2*T0*l**3-2*S*l**4
        r1 = (G1-G0-6*T0*l**2-8*S*l**3)*l
        # c0+c1/4=r0, 2c0+c1=r1 (scaled by l^2)
        c0 = 2*(r0-r1/4); c1 = 2*(r1-2*r0)
        c0 /= l*l; c1 /= l*l
        pieces.append((p, q, S, 2*c0, 2*c0+2*c1+12*T0*l+24*S*l*l, [((p+q)/2, -c1)]))
        return Jp
    def plateau(right, M, S, h, J):
        """M ripples and two caps, F=F'=0 at the outer ends"""
        q = right; p = q-nu*h; J0 = J
        T = lambda x: (1+x)*S-3*(J0+S*(right-x))
        J = cap(p, q, S, J, mpf(0), h*h*T(p), mpf(0), mpf(0))
        b = p; a = b-M*h
        # (9): F''(left+) = -6hT-3h^2T' +..., use exact second derivatives of the ripple at z=0 and z=1
        def ends(x0):
            t0, t1, dT = T(x0), T(x0+h), 4*S
            # F=2h^3 T B3 - 1.5 h^4 T' B4 ; second derivatives at z=0,1
            f2 = lambda t, z: (2*h**3*(2*h*dT*(3*z*z-3*z+mpf(1)/2)+t*(6*z-3))-mpf(3)/2*h**4*dT*(2-12*z+12*z*z))/h**2
            return f2(t0, 0), f2(t1, 1)
        inner = []
        for i in range(1, M):
            x = a+i*h; inner.append((x, -(ends(x)[0]-ends(x-h)[1])/2))
        pieces.append((a, b, S, ends(a)[0], ends(b-h)[1], inner))
        J = J+S*(b-a)
        J = cap(a-nu*h, a, S, J, mpf(0), mpf(0), mpf(0), h*h*T(a))
        return a-nu*h, J
    # plateau S>0 above 8
    M1 = int(n1*N)-8; s8 = y8/D(mpf(8)); L1 = mpf(0)
    for _ in range(60):
        Tm = (9+L1)*s8; h = (C3*(1-kap)*eps/W(8+L1)/Tm)**(mpf(1)/3); L1 = (M1+2*nu)*h
    x, J = plateau(8+L1, M1, s8, h, mpf(0))
    # transport
    a0 = H.a[0]; g0 = None; er = (1-kap)*eps/W(x); acc = mpf(0); ncell = 0; mul = nu
    first = True; prev = None; stop = mpf(x1)
    while True:
        p0 = x if first else None
        acc += mu; m = int(acc); acc -= m
        if first:
            p = x; el = er; uR = a0; ext = mul
        else:
            zr, lr, Sr, erp, mr = prev
            # left end of the right cell, moved left by yy
            fv = H.ev(mr, H.a[mr]); gr = erp/lr*fv[1]
            nom = zr-lr*H.a[mr]
            beta = Sr*4*lr*(H.a[mr]+a0)/(1+nom)
            gl = erp/lr*H.ev(0, a0)[1]
            yy = min((gl+gr)**2/(4*gr*mpf('1.5')*P(nom)*beta), lr/20)
            p = nom-yy; el = (1-kap)*eps/W(p)
            uR = bis(lambda u: erp/el-H.ev(0, u)[0], mpf(1), a0); ext = mpf(0)
            Jp = J+Sr*(x-p)
            J = Jp; x = p
        # solve for l: J = S((1+z)/3-(p-z)), S=el/l^4, p-z=l(uR+ext)
        fJ = lambda l: el/l**4*((1+x)/3-mpf(4)/3*l*(uR+ext))-J
        l = bis(fJ, mpf(1)/N/1000, (1+x)/(8*(uR+ext)))
        S = el/l**4; z = x-l*(uR+ext)
        if first:
            fe = H.ev(0, uR)
            J = cap(x-l*ext, x, S, J, el, el/l*fe[1], mpf(0), mpf(0)); x = x-l*ext
            first = False
        else:
            fl = H.ev(0, uR); Fr = H.ev(mr, (zr-p)/lr)
            # F-Fr = A0 (x-q)^2 on [p,q]
            dv = el*fl[0]-erp*Fr[0]; ds = el/l*fl[1]+erp/lr*Fr[1]
            tau = -2*dv/ds; A0 = dv/tau**2; q = p+tau
            Fq = erp/lr**2*H.ev(mr, (zr-q)/lr)[2]
            left = pieces.pop()              # trim the right cell to start at q
            pieces.append((q,)+left[1:3]+(Fq,)+left[4:])
            pieces.append((p, q, Sr, erp/lr**2*Fr[2]+2*A0, Fq+2*A0, []))
        fl = H.ev(0, uR); aL = H.a[m]
        kn = [(z-l*t, -el/l**2*Jm/2) for t, Jm in H.kn[:m]]
        lend = z-l*aL
        pieces.append((lend, x, S, el/l**2*H.ev(m, aL)[2], el/l**2*fl[2], kn))
        ncell += 1
        prev = (z, l, S, el, m)
        if lend < stop+l*(aL+a0+mu/2):
            # closing cap on the left
            J = J+S*(x-lend); q = lend; p = q-l*mul/4
            J = cap(p, q, S, J, mpf(0), mpf(0), el, -el/l*H.ev(m, aL)[1]); x = p
            break
        J = J+S*(x-lend); x = lend
    kJ = (1+x)**3*J; xt = x
    # plateau S<0
    M2 = int(n2*N)-8; e1 = (1-kap)*eps/W(x)
    def g(h):
        l = (M2+2*nu)*h; s = J/l
        return C3*e1-h**3*((1+x)*s+3*J)
    h = bis(g, mpf(0)+mpf(10)**-20, mpf(1))
    l2 = (M2+2*nu)*h; s1 = J/l2
    if x-l2 < 1: raise ValueError('plateau leaves [1,12]')
    x, J = plateau(x, M2, -s1, h, J)
    # atoms
    at = {}
    def add(x, HH, B):
        a, b = at.get(x, (mpf(0), mpf(0))); at[x] = (a+HH, b+B)
    prevp = None
    for pc in pieces:
        p, q, S, fl, fr, inn = pc
        if prevp is None: add(q, fr/2, S)
        else: add(q, -(prevp[3]-fr)/2, S-prevp[2])
        for (xx, HH) in inn: add(xx, HH, mpf(0))
        prevp = pc
    add(prevp[0], -prevp[3]/2, -prevp[2])
    atoms = sorted((x, h-P(x)*b, b) for x, (h, b) in at.items())
    return atoms, dict(eps=eps, cells=ncell, k=kJ, xt=xt, s1=s1, J_end=J, M1=M1, M2=M2, l1=L1, l2=l2)

def dA(z): return z**3*(z*z+5*z+10)/30
def dB(z): return D(z)-P(z)*dA(z)

def finish(atoms):
    """add an allowed bump above 8 that makes the signed yield zero, then split by sign and top up at 12"""
    mis = sum(a*dA(x)+b*dB(x) for x, a, b in atoms)
    lo, hi, r = mpf('8.6'), mpf('11.9'), mpf('0.4')
    u = 2/r**2
    unit = [(lo, -u), (lo+r/2, 2*u), (lo+r, -u), (hi-r, u), (hi-r/2, -2*u), (hi, u)]
    amp = -mis/sum(h*dA(x) for x, h in unit)
    d = {}
    for x, a, b in atoms+[(x, amp*h, mpf(0)) for x, h in unit]:
        a0, b0 = d.get(x, (mpf(0), mpf(0))); d[x] = (a0+a, b0+b)
    sg = sorted((x, a, b) for x, (a, b) in d.items())
    y1 = sum(max(a, 0)*dA(x)+max(b, 0)*dB(x) for x, a, b in sg)
    n1 = sum(1 for x, a, b in sg if a > 0 or b > 0)+1
    n2 = sum(1 for x, a, b in sg if a < 0 or b < 0)+1
    return sg, amp, y1, n1, n2

def measure(sg, per=6):
    """sup|E-E~| on a grid and Y-Y~, straight from the defining formulas (signed atoms)"""
    # E/W = sum_{z>=x} (z-x)^2 (a + (P(x)+(z-x)^2) b)
    M = [mpf(0)]*8; sup = mpf(0); where = None
    xs = [mpf(0)]+[x for x, _, _ in sg]
    for i in range(len(sg), 0, -1):
        z, a, b = sg[i-1]
        M[0] += a; M[1] += a*z; M[2] += a*z*z
        zz = mpf(1)
        for j in range(5): M[3+j] += b*zz; zz *= z
        l, r = xs[i-1], xs[i]
        n = per if l > 0 else 40
        for t in range(n):
            x = l+(r-l)*(mpf(t)+mpf(1)/2)/n
            sA = M[2]-2*x*M[1]+x*x*M[0]
            b2 = M[5]-2*x*M[4]+x*x*M[3]
            b4 = M[7]-4*x*M[6]+6*x*x*M[5]-4*x**3*M[4]+x**4*M[3]
            e = abs(W(x)*(sA+P(x)*b2+b4))
            if e > sup: sup, where = e, x
    # Gauss-Legendre with 5 nodes is exact for degree 9
    from mpmath import legendre, polyroots, taylor
    nodes = [mpf(0), sqrt(5-2*sqrt(mpf(10)/7))/3, sqrt(5+2*sqrt(mpf(10)/7))/3]
    wt = [mpf(128)/225, (322+13*sqrt(mpf(70)))/900, (322-13*sqrt(mpf(70)))/900]
    pts = [(nodes[0], wt[0])]+[(s*nodes[i], wt[i]) for i in (1, 2) for s in (1, -1)]
    Y = mpf(0)
    for z, a, b in sg:
        if z <= 8: continue
        hi = min(z, mpf(9))
        for u, w in pts:
            y = (8+hi)/2+(hi-8)/2*u; x = z-y
            Y += (hi-8)/2*w*y*y*W(x)*(a+(P(x)+y*y)*b)
    return sup, where, Y

if __name__ == "__main__":
    N, c, x1, n1, n2, mu, y8 = int(sys.argv[1]), *[mpf(v) for v in sys.argv[2:8]]
    at, info = build(N, c, x1, n1, n2, mu, y8=y8)
    sg, amp, y1, k1, k2 = finish(at)
    sup, where, Y = measure(sg)
    n = max(k1, k2); ceff = sup*mpf(n)**(mpf(9)/2)
    f = lambda v: mp.nstr(v, 7)
    print('N', N, 'lists', k1, k2, 'cells', info['cells'], 'sup/eps', f(sup/info['eps']), 'at', f(where), 'yield', f(y1),
          'xt', f(info['xt']), 'amp*W/eps', f(amp*W(mpf('11.9'))/info['eps']), 'ceff', f(ceff), 'ratio/K', f(abs(Y)/(sup**(mpf(1)/3)*n)/mpf('0.0401402544')))
