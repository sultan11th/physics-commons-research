// Second, independent implementation of the box checks of Lemmas 5, 7 and 8 (proof.md).
// Differences from verify.py: hardware directed rounding, automatic differentiation instead of hand-made derivatives,
// enclosures of the entire functions by monotonicity from end points, adaptive bisection instead of fixed grids.
// g++ -O2 -frounding-math -msse2 -mfpmath=sse -o second second.cpp && ./second
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
// Rounding is upward during the whole run. A lower end is stored negated: [-n, h].
struct I { double n, h; };
static bool poison = false;                 // set when 1/a is asked for an interval that is not positive
static inline bool fine(bool c) { bool r = c && !poison; poison = false; return r; }
static inline I mk(double lo, double hi) { return {-lo, hi}; }
static inline double lo(I a) { return -a.n; }
static inline I operator+(I a, I b) { return {a.n + b.n, a.h + b.h}; }
static inline I operator-(I a) { return {a.h, a.n}; }
static inline I operator-(I a, I b) { return {a.n + b.h, a.h + b.n}; }
static inline I operator*(I a, I b) {
  double al = -a.n, bl = -b.n;             // exact
  double h = max(max(al*bl, al*b.h), max(a.h*bl, a.h*b.h));
  double n = max(max(a.n*bl, a.n*b.h), max((-a.h)*bl, (-a.h)*b.h));
  return {n, h};
}
static I inv(I a) { if (!(a.n < 0)) { poison = true; return {1.0, 1.0}; } return {(-1.0)/a.h, 1.0/(-a.n)}; }   // 1/positive
static I sq(I a) { double l = fabs(a.n), u = fabs(a.h), M = max(l, u), m = min(l, u);
  if (a.n >= 0 && a.h >= 0) m = 0; return {(-m)*m, M*M}; }
static I K(double c) { return {-c, c}; }
static I hull(I a, I b) { return {max(a.n, b.n), max(a.h, b.h)}; }
static I rat(double p, double q) { return {(-p)/q, p/q}; }        // p,q exact, q>0
static const double PIL = 3.141592653589793, PIH = 3.1415926535897936;   // consecutive floats around pi
static double fac(int n) { double f = 1; for (int i = 2; i <= n; i++) f *= i; return f; }   // exact up to 18!
// sin and cos at a point |t|<=1.7 by Taylor sums with explicit remainders (terms up to t^17, t^18)
static void sc0(I t, I &s, I &c) {
  I t2 = sq(t), a = K(0), b = K(0);
  for (int k = 8; k >= 0; k--) { double g = (k & 1) ? -1 : 1;
    a = a*t2 + rat(g, fac(2*k + 1)); b = b*t2 + rat(g, fac(2*k)); }
  double M = max(fabs(t.n), fabs(t.h)), r = 1; for (int i = 0; i < 18; i++) r *= M;      // |t|^18, upper
  double R = r/fac(18); s = a*t + mk(-R*M, R*M); c = b + mk(-R, R); }
// sin and cos on an interval: end point values and the quadrant turning points
static void sc(I x, I &s, I &c) {
  I P[2] = {mk(lo(x), lo(x)), mk(x.h, x.h)}, S[2], C[2];
  if (x.h - lo(x) > 1.5) { s = mk(-1, 1); c = s; return; }
  for (int e = 0; e < 2; e++) { double k = floor(P[e].h/1.5707963267948966 + 0.5);
    I t = P[e] - mk(PIL/2, PIH/2)*K(k), a, b; sc0(t, a, b); int q = ((long)k % 4 + 4) % 4;
    S[e] = q == 0 ? a : q == 1 ? b : q == 2 ? -a : -b; C[e] = q == 0 ? b : q == 1 ? -a : q == 2 ? -b : a; }
  s = hull(S[0], S[1]); c = hull(C[0], C[1]);
  long k0 = (long)floor(lo(x)/1.5707963267948966) - 1, k1 = (long)floor(x.h/1.5707963267948966) + 1;
  for (long k = k0; k <= k1; k++) { I t = mk(PIL/2, PIH/2)*K((double)k);
    if (t.h < lo(x) || lo(t) > x.h) continue; int q = (k % 4 + 4) % 4;
    if (q == 0) c.h = 1; if (q == 1) s.h = 1; if (q == 2) c.n = 1; if (q == 3) s.n = 1; }
  s.h = min(s.h, 1.0); s.n = min(s.n, 1.0); c.h = min(c.h, 1.0); c.n = min(c.n, 1.0); }

// value with derivatives in m and in w=h^2
struct D { I v, m, w; };
static D operator+(D a, D b) { return {a.v + b.v, a.m + b.m, a.w + b.w}; }
static D operator-(D a, D b) { return {a.v - b.v, a.m - b.m, a.w - b.w}; }
static D operator*(D a, D b) { return {a.v*b.v, a.m*b.v + a.v*b.m, a.w*b.v + a.v*b.w}; }
static D dinv(D a) { I r = inv(a.v), q = -sq(r); return {r, a.m*q, a.w*q}; }
static D dsq(D a) { I t = K(2)*a.v; return {sq(a.v), t*a.m, t*a.w}; }
static D con(double c) { return {K(c), K(0), K(0)}; }
// sum_k (-1)^k w^k c_k at a point, c_k=4^(p k)*pre/(2k+j)! times optional differentiation, 0<=w<=1.6
static I ser(double w, int j, double base, double pre, bool d) {
  I s = K(0), W = K(w);
  vector<I> c; I f = K(1); for (int i = 2; i <= j; i++) f = f*K(i);
  I bp = K(pre);
  for (int k = 0; k < 16; k++) { I q = bp*inv(f); if (k & 1) q = -q; c.push_back(q);
    bp = bp*K(base); f = f*K(2*k + j + 1)*K(2*k + j + 2); }
  if (!d) { for (int k = 15; k >= 0; k--) s = s*W + c[k]; }
  else for (int k = 15; k >= 1; k--) s = s*W + c[k]*K(k);
  return s + mk(-1e-18, 1e-18); }          // tails: (6.4)^16*4*16/(34)! < 1e-23 and smaller cases for C, S
// C=cos h, S=sin h/h, E=(1-S(4w))/w decrease and their derivatives increase on 0<=w<=1.6 (j_0,...,j_3 are positive on (0,pi), Section 3 of proof.md)
static D mono(I w, int j, double base, double pre) {
  I v = hull(ser(lo(w), j, base, pre, false), ser(w.h, j, base, pre, false));
  I d = hull(ser(lo(w), j, base, pre, true), ser(w.h, j, base, pre, true));
  return {v, K(0), d}; }
// m^2 F for (m+h, e(m-h)). sn,cs,mu are intervals for sin m, cos m, 1/m
static D Psi(I sn, I cs, I mu, I h, int e) {
  I w = sq(h); D W = {w, K(0), K(1)}, s = {sn, cs, K(0)}, c = {cs, -sn, K(0)}, u = {mu, -sq(mu), K(0)};
  D C = mono(w, 0, 1, 1), S = mono(w, 1, 1, 1), den = dinv(con(1) - dsq(u)*W);
  D a = (s*C - u*W*c*S)*den, b = (c*S - u*s*C)*den;
  if (e > 0) { D E = mono(w, 3, 4, 4); return con(2)*(dsq(a)*dinv(con(2) - W*E) + dsq(b)*dinv(E)); }
  D g = u*s*c; return con(2)*(dsq(a)*dinv(con(1) + g) + W*dsq(b)*dinv(con(1) - g)); }

static const int GN = 1024; static vector<double> T;       // T[k] <= max(G,H) beyond k/1024
static void GH(I x, I &g, I &h) { I s, c; sc(x, s, c); I u = inv(x), a = s*u, d = (c - a)*u;
  g = sq(a) + K(3)*sq(d); h = K(2)*sq(a)*inv(K(1) + s*c*u); }
static void build() { int N = GN*42; T.assign(N + 1, 0); double best = 0;
  for (int k = N; k >= 1; k--) { I g, h; GH(rat(k, GN), g, h); best = max(best, max(lo(g), lo(h))); T[k] = best; } T[0] = T[1];
  if (poison) { puts("bad table"); exit(3); } }
static double M1low(double x) { long k = (long)ceil(x*GN); return T[k]; }  // x*GN exact for dyadic x

static long cnt[4]; static long failn = 0; static double SC = 1, SHIFT = 0;
// Contact zone 0<=h<=5/4. gh: tool B certified for all h' up to the returned value on [x0,x1]. Same for C on [m0,m1].
static double reachB(double x0, double x1, int e, double H, double dh) { double h = 0;
  while (h < H) { I hh = mk(h, h + dh), m = mk(x0, x1) + hh, s, c; sc(m, s, c); I u = inv(m); D p = Psi(s, c, u, hh, e);
    I t = rat(1, 2)*p.m - u*p.v + hh*p.w; if (!fine(t.h < 0)) break; h += dh; } return h; }
static double reachC(double m0, double m1, int e, double H, double dh) { double h = 0;
  while (h < H) { I hh = mk(h, h + dh), m = mk(m0, m1), s, c; sc(m, s, c); D p = Psi(s, c, inv(m), hh, e);
    if (!fine(p.w.h < 0)) break; h += dh; } return h; }
// rows of x-width d: every h-cell closed by A, B or C, otherwise the row is halved
static void nearRow(double x0, double d, int e, int depth) {
  double H = 1.25, dh = 2*d; int n = (int)(H/dh); double b = reachB(x0, x0 + d, e, H, dh); vector<double> c(2*n + 3, -1);
  bool ok = true; long q[3] = {0, 0, 0}; double t = SC*M1low(x0 + d);
  for (int j = 0; j < n && ok; j++) { double h1 = (j + 1)*dh;
    if (h1 <= b) { q[1]++; continue; }
    I hh = mk(j*dh, h1), m = mk(x0, x0 + d) + hh, s, cc; sc(m, s, cc); I u = inv(m);
    double up = (Psi(s, cc, u, hh, e).v*sq(u)).h;
    if (fine(up < t)) { q[0]++; continue; }
    bool g = true;
    // midpoints: x0+[2j d, (2j+3) d]
    for (int r = 2*j; r <= 2*j + 2 && g; r++) { if (c[r] < 0) c[r] = reachC(x0 + r*d, x0 + (r + 1)*d, e, H, dh); g = c[r] >= h1; }
    if (g) q[2]++; else ok = false; }
  if (ok) { for (int r = 0; r < 3; r++) cnt[r] += q[r]; return; }
  if (depth == 0) { failn++; return; }
  nearRow(x0, d/2, e, depth - 1); nearRow(x0 + d/2, d/2, e, depth - 1); }
// F from Lemma 1(iii) for y=x+z, z in [5/2,12]
static I Fwide(I x, I z, int e) { I y = x + z, s, c, t; sc(x, s, c); I a = s*inv(x); sc(y, t, c); I b = t*inv(y);
  I d = e > 0 ? z : x + y; sc(d, s, c); I r = s*inv(d);
  return rat(1, 2)*(sq(a + b)*inv(K(1) + r) + sq(a - b)*inv(K(1) - r)); }
static void wideBox(double x0, double x1, double z0, double z1, int e, int depth) {
  double up = Fwide(mk(x0, x1), mk(z0, z1), e).h;
  if (fine(up < SC*M1low(x1))) { cnt[0]++; return; }
  if (depth == 0) { failn++; return; }
  double xm = (x0 + x1)/2, zm = (z0 + z1)/2; if (x1 - x0 > z1 - z0) { wideBox(x0, xm, z0, z1, e, depth - 1); wideBox(xm, x1, z0, z1, e, depth - 1); }
  else { wideBox(x0, x1, z0, zm, e, depth - 1); wideBox(x0, x1, zm, z1, e, depth - 1); } }
static void farRow(double x0, double x1, int depth) { I x = mk(x0, x1), s, c; sc(x, s, c); I a = s*inv(x);
  double A = max(fabs(a.n), fabs(a.h)); I p = mk(0, A), q = inv(K(x0) + K(12)) + p*rat(1, 12);
  I F = sq(p) + sq(q)*inv(K(1) - rat(1, 144)); if (fine(F.h < SC*M1low(x1))) { cnt[0]++; return; }
  if (depth == 0) { failn++; return; } farRow(x0, (x0 + x1)/2, depth - 1); farRow((x0 + x1)/2, x1, depth - 1); }
// tail x>=32: p=phase in units of pi/64, mu=1/m or 1/x in [0,1/32]
static void tailC(double p0, double p1, double u0, double u1, double h0, double h1, int depth) {
  I ph = mk(p0, p1)*mk(PIL/64, PIH/64), s, c; sc(ph, s, c);
  double up = Psi(s, c, mk(u0, u1), mk(h0, h1), 1).w.h;
  if (fine(up < SHIFT)) { cnt[2]++; return; }
  if (depth == 0) { failn++; return; } double a = (p1 - p0)/20, b = (u1 - u0)*2, d = h1 - h0; depth--;
  if (a >= b && a >= d) { double t = (p0 + p1)/2; tailC(p0, t, u0, u1, h0, h1, depth); tailC(t, p1, u0, u1, h0, h1, depth); }
  else if (b >= d) { double t = (u0 + u1)/2; tailC(p0, p1, u0, t, h0, h1, depth); tailC(p0, p1, t, u1, h0, h1, depth); }
  else { double t = (h0 + h1)/2; tailC(p0, p1, u0, u1, h0, t, depth); tailC(p0, p1, u0, u1, t, h1, depth); } }
static void tailW(double p0, double p1, double u0, double u1, double z0, double z1, int depth) {
  I pi = mk(PIL, PIH), ph = mk(p0, p1)*mk(PIL/64, PIH/64), z = mk(z0, z1), u = mk(u0, u1), a, b, c, d; sc(ph, a, c); sc(ph + z, b, c); sc(z, d, c);
  b = b*inv(K(1) + u*z); I r = d*inv(z), v = rat(1, 2)*(sq(a + b)*inv(K(1) + r) + sq(a - b)*inv(K(1) - r));
  I low = K(3)*inv(sq(K(1) + u*(pi - ph))); if (fine(v.h < SC*lo(low))) { cnt[0]++; return; }
  if (depth == 0) { failn++; return; } double A = (p1 - p0)/20, B = (u1 - u0)*4, C = z1 - z0; depth--;
  if (A >= B && A >= C) { double t = (p0 + p1)/2; tailW(p0, t, u0, u1, z0, z1, depth); tailW(t, p1, u0, u1, z0, z1, depth); }
  else if (B >= C) { double t = (u0 + u1)/2; tailW(p0, p1, u0, t, z0, z1, depth); tailW(p0, p1, t, u1, z0, z1, depth); }
  else { double t = (z0 + z1)/2; tailW(p0, p1, u0, u1, z0, t, depth); tailW(p0, p1, u0, u1, t, z1, depth); } }
// Lemma 5: (1-F(x,ey))/x^2 - x^2/45 > 0 for 0<x<=13/8
static void smallBox(double x0, double x1, double y0, double y1, int e, int depth) {
  I x = mk(x0, x1), y = mk(y0, y1), h = rat(1, 2)*x, m = e > 0 ? y - h : y + h, o = e > 0 ? y - x : y + x, s, c;
  sc(m, s, c); I u = inv(m), F = Psi(s, c, u, h, 1).v*sq(u); sc(o, s, c); I r = s*inv(o);
  // (1-s(x)^2)/x^2 >= 1/3-2x^2/45, alternating series
  I q = rat(1, 3) - rat(2, 45)*sq(x), t = q*(K(1) - F)*inv(K(1) - sq(r)) - sq(x)*rat(1, 45);
  if (fine(t.n < 0)) { cnt[0]++; return; } if (depth == 0) { failn++; return; }
  double a = (x0 + x1)/2, b = (y0 + y1)/2; if (x1 - x0 >= y1 - y0) { smallBox(x0, a, y0, y1, e, depth - 1); smallBox(a, x1, y0, y1, e, depth - 1); }
  else { smallBox(x0, x1, y0, b, e, depth - 1); smallBox(x0, x1, b, y1, e, depth - 1); } }

static int bad = 0;
static void rep(const char *n) { printf("%-58s A %ld B %ld C %ld open %ld\n", n, cnt[0], cnt[1], cnt[2], failn); if (failn) bad = 1;
  cnt[0] = cnt[1] = cnt[2] = failn = 0; fflush(stdout); }
static void compactAll() { const char *N[2] = {"same sign", "opposite sign"}; char b[99];
  for (int k = 0; k < 2; k++) { int e = k ? -1 : 1;
    for (int i = 104; i < 2048; i++) nearRow(i/64.0, 1/64.0, e, 4); snprintf(b, 99, "13/8<=x<=32, y-x<=5/2, %s", N[k]); rep(b);
    for (int i = 13; i < 256; i++) for (int j = 20; j < 96; j++) wideBox(i/8.0, (i + 1)/8.0, j/8.0, (j + 1)/8.0, e, 14);
    snprintf(b, 99, "13/8<=x<=32, 5/2<=y-x<=12, %s", N[k]); rep(b); } }
int main(int ac, char **) {
  fesetround(FE_UPWARD); volatile double one = 1, three = 3; if (!(one/three > -((-one)/three))) { puts("no directed rounding"); return 2; }
  if (ac > 1) {   // test mode: reads "sign m0 m1 h0 h1", prints the ends of Psi, dPsi/dw, dPsi/dm, G, H and F of Lemma 1(iii) at z=h+3
    double g, a, b, p, q;
    while (scanf("%lf %lf %lf %lf %lf", &g, &a, &b, &p, &q) == 5) {
      I m = mk(a, b), h = mk(p, q), s, c, x, y; sc(m, s, c);
      D z = Psi(s, c, inv(m), h, g > 0 ? 1 : -1); GH(m, x, y); I f = Fwide(m, h + K(3), g > 0 ? 1 : -1);
      I o[6] = {z.v, z.w, z.m, x, y, f}; fesetround(FE_TONEAREST);
      for (I t : o) printf("%.17g %.17g ", lo(t), t.h);
      puts(poison ? "1" : "0"); poison = false; fesetround(FE_UPWARD); }
    return 0; }
  build(); compactAll();
  for (int i = 13; i < 256; i++) farRow(i/8.0, (i + 1)/8.0, 12); rep("13/8<=x<=32, y-x>=12, both signs");
  for (int i = 0; i < 64; i++) for (int j = 0; j < 20; j++) tailC(i, i + 1, 0, 1/32.0, j/16.0, (j + 1)/16.0, 20); rep("m>=32, h<=5/4, tool C, same sign");
  for (int i = 0; i < 64; i++) for (int j = 20; j < 96; j++) tailW(i, i + 1, 0, 1/32.0, j/8.0, (j + 1)/8.0, 20); rep("x>=32, 5/2<=y-x<=12, same sign");
  for (int i = 0; i < 13; i++) { for (int j = 22; j < 272; j++) smallBox(i/8.0, (i + 1)/8.0, j/8.0, (j + 1)/8.0, 1, 20);
    for (int j = 16; j < 272; j++) smallBox(i/8.0, (i + 1)/8.0, j/8.0, (j + 1)/8.0, -1, 20); } rep("0<x<=13/8, larger |y| up to 34 (Lemma 5)");
  // negative controls: a wrong bound must leave boxes open in each kind of test
  int res = bad; long op[4]; SC = 0.5;
  for (int i = 13; i < 32; i++) for (int j = 20; j < 40; j++) wideBox(i/8.0, (i + 1)/8.0, j/8.0, (j + 1)/8.0, 1, 6);
  op[0] = failn; failn = 0;
  for (int i = 0; i < 64; i++) for (int j = 20; j < 96; j++) tailW(i, i + 1, 0, 1/32.0, j/8.0, (j + 1)/8.0, 4);
  op[1] = failn; failn = 0;
  for (int i = 80; i < 256; i++) farRow(i/8.0, (i + 1)/8.0, 6);
  op[2] = failn; failn = 0; SC = 1; SHIFT = -0.4;
  for (int i = 0; i < 64; i++) for (int j = 0; j < 20; j++) tailC(i, i + 1, 0, 1/32.0, j/16.0, (j + 1)/16.0, 4);
  op[3] = failn; failn = 0;
  printf("negative controls: half the bound leaves %ld, %ld, %ld boxes open, slope -0.4 instead of 0 leaves %ld\n", op[0], op[1], op[2], op[3]);
  for (int i = 0; i < 4; i++) if (op[i] == 0) res = 1;
  puts(res ? "SECOND CHECK: FAIL" : "SECOND CHECK: PASS"); return res; }
