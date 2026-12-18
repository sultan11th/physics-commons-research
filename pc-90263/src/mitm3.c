// Meet-in-the-middle search for exact braids C = A*B with C^{-1} z close to U^{-1} z on the Bloch sphere.
// Then U = Rz(alpha) * C * (small error) for some alpha.
// BFS over distinct PSU(2) elements (float dedup) of reduced words up to length LMAX.
// Usage: ./mitm LMAX DELTA ntargets  then per target 4 doubles: Re psi0 Im psi0 Re psi1 Im psi1  (psi = U^dag |0>)
// Output lines: t delta wordA wordB   (words as digit strings over 0..3)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <complex.h>
#include <omp.h>

typedef double complex cd;
typedef struct { cd a, b; } q_t;   // U = [[a, b], [-conj(b), conj(a)]]

static q_t G[4];
static q_t *Q; static uint32_t *PAR; static uint8_t *GEN; static uint8_t *LEN;
static uint32_t *HT; static uint64_t HMASK;

static inline q_t qmul(q_t x, q_t y) {
  q_t r; r.a = x.a * y.a - x.b * conj(y.b); r.b = x.a * y.b + x.b * conj(y.a); return r;
}
static inline void qkey(q_t x, int64_t k[4]) {
  double v[4] = {creal(x.a), cimag(x.a), creal(x.b), cimag(x.b)};
  int im = 0; for (int i = 1; i < 4; i++) if (fabs(v[i]) > fabs(v[im])) im = i;
  double s = v[im] < 0 ? -1.0 : 1.0;
  for (int i = 0; i < 4; i++) k[i] = llround(s * v[i] * 1e9);
}
static inline uint64_t hk(int64_t k[4]) {
  uint64_t h = 1469598103934665603ULL;
  for (int i = 0; i < 4; i++) { h ^= (uint64_t)k[i]; h *= 1099511628211ULL; h ^= h >> 29; }
  return h;
}
// insert; return 1 if new
static int insert(uint32_t idx) {
  int64_t k[4], k2[4]; qkey(Q[idx], k); uint64_t h = hk(k) & HMASK;
  while (HT[h] != 0xFFFFFFFFu) {
    qkey(Q[HT[h]], k2);
    if (k2[0] == k[0] && k2[1] == k[1] && k2[2] == k[2] && k2[3] == k[3]) return 0;
    h = (h + 1) & HMASK;
  }
  HT[h] = idx; return 1;
}
static void word(uint32_t i, char *buf) {
  int n = LEN[i]; buf[n] = 0;
  while (n > 0) { buf[--n] = '0' + GEN[i]; i = PAR[i]; }
}
static inline void bloch(cd p0, cd p1, double v[3]) {
  cd x = conj(p0) * p1; v[0] = 2 * creal(x); v[1] = 2 * cimag(x); v[2] = creal(p0 * conj(p0) - p1 * conj(p1));
}

int main(int argc, char **argv) {
  // usage: mitm3 LMAX DELTA queryfile LB  [1-D: L1D DELTA1D L2 targetfile out1d]
  int LMAX = atoi(argv[1]); double DELTA = atof(argv[2]); int LB = atoi(argv[4]);
  static cd psi[4096][2]; int NT = 0;
  { FILE *f = fopen(argv[3], "r"); double r0, i0, r1, i1;
    while (fscanf(f, "%lf %lf %lf %lf", &r0, &i0, &r1, &i1) == 4) { psi[NT][0] = r0 + I * i0; psi[NT][1] = r1 + I * i1; NT++; }
    fclose(f); }
  fprintf(stderr, "queries %d\n", NT);
  // generators in SU(2): s1 = zeta20 * diag(w^-4, w^3) = diag(e^{-7 i pi/10}, e^{7 i pi/10}); s2 = F s1 F
  double tau = (sqrt(5.0) - 1) / 2, st = sqrt(tau);
  cd e = cexp(-7 * I * M_PI / 10);
  G[0].a = e; G[0].b = 0;
  G[1].a = conj(e); G[1].b = 0;
  // F diag(e, conj e) F, F = [[tau, st], [st, -tau]]
  for (int s = 0; s < 2; s++) {
    cd d0 = s == 0 ? e : conj(e), d1 = conj(d0);
    cd m00 = tau * tau * d0 + st * st * d1, m01 = tau * st * d0 - st * tau * d1;
    G[2 + s].a = m00; G[2 + s].b = m01;
  }
  size_t CAP = (size_t)atoll(getenv("CAP") ? getenv("CAP") : "600000000");
  Q = malloc(CAP * sizeof(q_t)); PAR = malloc(CAP * 4); GEN = malloc(CAP); LEN = malloc(CAP);
  uint64_t HS = 1; while (HS < 2 * CAP) HS <<= 1; HMASK = HS - 1;
  HT = malloc(HS * 4); memset(HT, 0xFF, HS * 4);
  Q[0].a = 1; Q[0].b = 0; PAR[0] = 0; GEN[0] = 255; LEN[0] = 0; insert(0);
  size_t n = 1, lo = 0;
  for (int L = 1; L <= LMAX; L++) {
    size_t hi = n;
    for (size_t i = lo; i < hi; i++) {
      for (int g = 0; g < 4; g++) {
        if (L > 1 && (GEN[i] ^ 1) == g) continue;
        if (n >= CAP) { fprintf(stderr, "cap\n"); exit(1); }
        Q[n] = qmul(Q[i], G[g]); PAR[n] = i; GEN[n] = g; LEN[n] = L;
        if (insert(n)) n++;
      }
    }
    fprintf(stderr, "L=%d new=%zu total=%zu\n", L, n - hi, n);
    lo = hi;
  }
  free(HT);
  if (argc > 5) {   // 1-D matching for the two-rotation form, done first
    int L1D = atoi(argv[5]); double D1 = atof(argv[6]); int L2 = atoi(argv[7]);
    size_t n1 = 0; while (n1 < n && LEN[n1] <= L1D) n1++;
    typedef struct { double s; uint32_t i; } pr;
    pr *PR = malloc(n1 * sizeof(pr));
    for (size_t i = 0; i < n1; i++) { PR[i].s = cabs(Q[i].a); PR[i].i = i; }
    int cmp(const void *x, const void *y) { double a = ((pr*)x)->s, b = ((pr*)y)->s; return a < b ? -1 : a > b; }
    qsort(PR, n1, sizeof(pr), cmp);
    fprintf(stderr, "sorted %zu\n", n1);
    FILE *f = fopen(argv[8], "r"); FILE *fo = fopen(argv[9], "w"); double r0, i0, r1, i1; int t = 0;
    char wa[64], wb[64];
    while (fscanf(f, "%lf %lf %lf %lf", &r0, &i0, &r1, &i1) == 4) {
      q_t U; U.a = r0 + I * i0; U.b = r1 + I * i1;
      for (size_t j = 0; j < n && LEN[j] <= L2; j++) {
        q_t Ci; Ci.a = conj(Q[j].a); Ci.b = -Q[j].b;
        q_t W = qmul(U, Ci); double w = cabs(W.a);
        size_t lo2 = 0, hi2 = n1;
        while (lo2 < hi2) { size_t m = (lo2 + hi2) / 2; if (PR[m].s < w - D1) lo2 = m + 1; else hi2 = m; }
        for (size_t k = lo2; k < n1 && PR[k].s <= w + D1; k++) {
          word(PR[k].i, wa); word(j, wb);
          fprintf(fo, "%d %.6e %s %s\n", t, fabs(PR[k].s - w), wa[0] ? wa : "-", wb[0] ? wb : "-");
        }
      }
      t++;
    }
    fclose(fo); free(PR);
    fprintf(stderr, "1-D done\n");
  }
  // A-table: points p_A = A^{-1} z = bloch(conj a, conj b)
  double h = 1.0 / 4096;   // grid cell
  uint64_t CS = 1; while (CS < n) CS <<= 1; uint64_t CM = CS - 1;
  uint32_t *head = malloc(CS * 4), *nxt = malloc(n * 4); memset(head, 0xFF, CS * 4);
  float *P = malloc(n * 3 * sizeof(float));
  double *PD = malloc(n * 3 * sizeof(double));
  for (size_t i = 0; i < n; i++) {
    double v[3]; bloch(conj(Q[i].a), conj(Q[i].b), v);
    PD[3*i] = v[0]; PD[3*i+1] = v[1]; PD[3*i+2] = v[2];
    int64_t ix = (int64_t)floor((v[0] + 1) / h), iy = (int64_t)floor((v[1] + 1) / h), iz = (int64_t)floor((v[2] + 1) / h);
    uint64_t c = ((ix * 1000003ULL) ^ (iy * 998244353ULL) ^ (iz * 1000000007ULL)) * 0x9E3779B97F4A7C15ULL;
    c = (c >> 17) & CM;
    nxt[i] = head[c]; head[c] = (uint32_t)i;
  }
  free(P);
  fprintf(stderr, "table built\n");
  long nmatch = 0;
  size_t nb = 0; while (nb < n && LEN[nb] <= LB) nb++;
  #pragma omp parallel for schedule(dynamic, 65536) reduction(+:nmatch)
  for (size_t j = 0; j < nb; j++) {
    char wa[64], wb[64];
    for (int t = 0; t < NT; t++) {
      cd p0 = Q[j].a * psi[t][0] + Q[j].b * psi[t][1];
      cd p1 = -conj(Q[j].b) * psi[t][0] + conj(Q[j].a) * psi[t][1];
      double v[3]; bloch(p0, p1, v);
      int64_t bx[2], by[2], bz[2]; int nx = 1, ny = 1, nz = 1;
      bx[0] = (int64_t)floor((v[0] + 1) / h); by[0] = (int64_t)floor((v[1] + 1) / h); bz[0] = (int64_t)floor((v[2] + 1) / h);
      int64_t t1;
      t1 = (int64_t)floor((v[0] + 1 + DELTA) / h); if (t1 != bx[0]) bx[nx++] = t1; else { t1 = (int64_t)floor((v[0] + 1 - DELTA) / h); if (t1 != bx[0]) bx[nx++] = t1; }
      t1 = (int64_t)floor((v[1] + 1 + DELTA) / h); if (t1 != by[0]) by[ny++] = t1; else { t1 = (int64_t)floor((v[1] + 1 - DELTA) / h); if (t1 != by[0]) by[ny++] = t1; }
      t1 = (int64_t)floor((v[2] + 1 + DELTA) / h); if (t1 != bz[0]) bz[nz++] = t1; else { t1 = (int64_t)floor((v[2] + 1 - DELTA) / h); if (t1 != bz[0]) bz[nz++] = t1; }
      for (int a = 0; a < nx; a++) for (int b = 0; b < ny; b++) for (int c2 = 0; c2 < nz; c2++) {
        uint64_t c = ((bx[a] * 1000003ULL) ^ (by[b] * 998244353ULL) ^ (bz[c2] * 1000000007ULL)) * 0x9E3779B97F4A7C15ULL;
        c = (c >> 17) & CM;
        for (uint32_t i = head[c]; i != 0xFFFFFFFFu; i = nxt[i]) {
          double dx = PD[3*i] - v[0], dy = PD[3*i+1] - v[1], dz = PD[3*i+2] - v[2];
          double d2 = dx*dx + dy*dy + dz*dz;
          if (d2 <= DELTA * DELTA) {
            word(i, wa); word(j, wb);
            #pragma omp critical
            { printf("%d %.6e %s %s\n", t, sqrt(d2), wa[0] ? wa : "-", wb[0] ? wb : "-"); fflush(stdout); }
            nmatch++;
          }
        }
      }
    }
  }
  fprintf(stderr, "matches %ld\n", nmatch);
  return 0;
}
