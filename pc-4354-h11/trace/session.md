# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-4354. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-26T08:54:22 to 2026-12-27T00:11:33.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

Numbers from PC-8300000 on are working numbers for single blocks of a collection. They have no public number of their own.

## USER  2026-12-26T08:54:22

[Instruction text removed. It starts the work on PC-4354 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-26T08:54:25

````
command:
cd /WORK/PC-8300012; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-8300012 | head -40; head -c 9000 notes_plan.md
````

### TOOL CALL Bash  2026-12-26T08:54:25

````
command:
cd /WORK/PC-8300012; head -c 14000 notes_statement.md; echo; echo =======; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-26T08:54:25

````
Sat Dec 26 08:54:25 UTC 2026
.:
total 124
drwxrwxr-x   7 user user  4096 Dec 26 08:54 .
drwxrwxr-x 639 user user 36864 Dec 26 08:52 ..
-rw-rw-r--   1 user user  6551 Dec 26 08:34 notes_statement.md
-rw-rw-r--   1 user user  8135 Dec 26 08:35 code_search.md
drwxrwxr-x   7 user user  4096 Dec 26 08:38 dl
drwxrwxr-x   2 user user  4096 Dec 26 07:57 input
drwxrwxr-x   2 user user  4096 Dec 26 08:34 out
-rw-rw-r--   1 user user  6393 Dec 26 08:34 notes_plan.md
-rw-rw-r--   1 user user  7551 Dec 26 08:39 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 26 08:31 probe
drwxrwxr-x   2 user user  4096 Dec 26 08:38 runs

input:
total 44
drwxrwxr-x 2 user user  4096 Dec 26 07:57 .
drwxrwxr-x 7 user user  4096 Dec 26 08:54 ..
-rw-rw-r-- 1 user user     2 Dec 26 07:50 accepted_results.json
-rw-rw-r-- 1 user user 18270 Dec 26 07:57 collection_page.md
-rw-rw-r-- 1 user user  2707 Dec 26 07:57 problem.json
-rw-rw-r-- 1 user user   107 Dec 26 07:50 related_index.md
-rw-rw-r-- 1 user user     2 Dec 26 07:50 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 26 08:34 .
drwxrwxr-x 7 user user 4096 Dec 26 08:54 ..
-rw-rw-r-- 1 user user 2233 Dec 26 08:39 log.md
-rw-rw-r-- 1 user user 1998 Dec 26 08:39 sources.md
   87  1169  6393 notes_plan.md
   87  1252  6551 notes_statement.md
   95  1284  7551 notes_literature.md
  269  3705 20495 total
0 issue(s) name PC-8300012
[setup line removed]

## Main target
Hubbard model, 8 x 8 sites, open edges on all sides, t = 1, U = 8, 28 up and 28 down electrons, zero temperature.
Report the energy per site with an honest error bar from our own program. Two numbers are wanted:
1. A variational upper bound from a fully specified state, at or below the published -0.69928(3), with an error near 1e-4 or better.
2. An estimate of the true ground-state energy E0, with a statistical and a systematic error stated apart.

KIND is the closest label. The bound is a statistical test, not a rigorous certificate.

## What counts as settled
- The block asks to "Reproduce the energy per site with 28 electrons of each spin, with an error bar and code that others can run."
- Safe reading: a state with E + 2 sigma at or below -0.6992, sigma at most 1e-4, and a short second program that measures it again.
- A bound that stops at -0.698 is weaker than the best known line. It does not settle the block by itself.
- An E0 estimate near -0.702 does not contradict the published values, because those are energies of variational states.

## Routes
### Route A (best): projector determinant Monte Carlo with a mild sign problem
State: |psi> = B_(M/2) ... B_1 |FS>. FS is the free Fermi sea. B_l = exp(-dt K/2) exp(-dt U_l D) exp(-dt K/2), D = double occupancy.
1. 28 per spin fills a closed shell of the open 8 x 8 lattice (levels i + j < 9). Known, elementary counting.
2. The energy of |psi> with the exact H is an upper bound for any dt and any U_l. Known, variational principle.
3. Auxiliary field sampling measures it without bias, sign included. Known. Program written and tested (see Probe).
4. Lower the energy by about 0.001 to 0.003 below the present points at a usable sign. OPEN, with three plausible tools:
   Krylov combination of several projection times, better U_l and hopping profiles, better trial determinant.
5. Error of 1e-4 or better in about 60 core hours. Routine by the measured scaling, if the estimator tails behave (see Risks).
6. E0 from t
[... 4312 more characters cut ...]
````

### TOOL RESULT  2026-12-26T08:54:25

````
# Brief: PC-4354, block H11

## Exact statement
"Goal: Reproduce the energy per site with 28 electrons of each spin, with an error bar and code that others can run."
"Known: −0.69928(3) with tensor networks; −0.69952 with a neural network state, listed without an error bar."
"How it is checked: Sampled or exact contraction"
- H = -t sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id, t = 1, U = 8, 8 x 8 sites, open edges in x and y, 28 up and 28 down, T = 0.
- Energies are per site (total / 64). There is no chemical potential and no shift of U.
- No numeric tolerance is given. Owner's wish: error not larger than the published one by more than a small factor, an upper bound from a
  stored state that a short independent program can check. A rigorous lower bound or a more precise value would be stronger.
- Name the problem as PC-4354, block H11, in public files. Never use the placeholder number.

## The bar (line numbers refer to the paper cache, /PAPERS/)
| Value | What it is | Source |
|---|---|---|
| -0.69928(3) | PEPS D = 20, gradient optimised, variational | 2502.13454.txt line 95 |
| -0.69840 | DMRG, m = 32000 SU(2) multiplets, variational | same line |
| -0.70449(129) | DMRG extrapolated, error = one fifth of the extrapolation distance | same line |
| -0.69952 | neural state, no error bar | 2507.02644.txt lines 789 to 817 (Table S2) |
| -0.6955 / -0.6982 | tensor backflow, without / with one Lanczos step | 2507.01856.txt lines 225 to 229 |
| -0.6993 | variance extrapolation of the same | 2507.01856.txt line 289 |

Values on other open lattices for tests of the method (2502.13454, Table 2 from line 639, DMRG extrapolated, U = 8):
6 x 6 with 34 electrons -0.559969(16), 6 x 6 with 32 electrons -0.657675(82), 4 x 16 with 56 electrons -0.685544(38).
These fillings are not closed shells on 6 x 6, so the free Fermi sea is not unique there.

## Method that works (Route A)
- State |psi> = B_(M/2) ... B_1 |FS>, FS = 28 lowest open-lattice orbitals per spin. The bra uses the mirrored slices.
- B_l = exp(-dt K/2) exp(-dt U_l D) exp(-dt K/2), D = sum_i n_iu n_id.
- exp(-dt U n_u n_d) = (1/2) exp(-dt U (n_u + n_d)/2) sum_(s = +-1) exp(a s (n_u - n_d)), cosh a = exp(dt U/2).
- Weight w = product over spin of det(P^T B P). Sample |w|, carry the sign.
- Phi = R (L^T R)^-1 L^T, <c+_i c_j> = Phi_ji. E = tr(K Phi_u) + tr(K Phi_d) + U sum_i Phi_u,ii Phi_d,ii, measured ONLY at the middle.
- Flip of s_i: Delta = exp(-2 a s_i sigma) - 1, r = 1 + Delta Phi_ii, Phi += (Delta/r) (e_i - Phi e_i)(e_i^T Phi).
- The energy is an upper bound for every dt, M and profile U_l, up to sampling error. H is the exact H, so dt = 0.1 gives no bias of the bound.
- Profile used: U_l = U (1 + gu x_l), x_l = |l + 1/2 - M/2| / (M/2).

## Files in this folder
- `probe/pqmc.cpp`: base program. Arguments: Lx Ly Ne U dt nb K sweeps therm seed hz seconds. Slices M = nb K, K even, Theta = dt M.
- `probe/pqmc_u.cpp`: same with the profile, extra last argument gu.
- Build: g++ -O3 -march=native -ffast-math FILE /lib/x86_64-linux-gnu/libopenblas.so. Set OPENBLAS_NUM_THREADS=1.
- `probe/ed.py`, `probe/ed_u.py`: exact projected energy on 2 x 3 (arguments dt M hz, and gu).
- `probe/batch.sh`: runs up to 20 seeds in parallel and pools them. `probe/pool.py`: ratio jackknife over seeds.
- `probe/krylov.py`: positive spectral fit of E(Theta). Only the two-state column carries information.
- `runs/scan1.txt` to `runs/scan9.txt`: raw sums per seed (sum of sign, sum of sign times energy, count).

## Results so far (dt = 0.1, one sigma)
| Theta | gu | sign | E per site | seeds |
|---|---|---|---|---|
| 1.0 | 0 | 0.96 | -0.68912(21) | 4 |
| 1.2 | 0 | 0.84 | -0.69183(26) | 7 |
| 1.6 | 0 | 0.41 | -0.69550(57) | 17 |
| 1.8 | 0 | 0.24 | -0.69655(88) | 20 |
| 1.0 | 0.4 | 0.84 | -0.69464(68) | 4 |
| 1.2 | 0.4 | 0.59 | -0.69488(55) | 4 |
| 1.4 | 0.4 | 0.34 | -0.69675(51) | 24 |
| 1.6 | 0.4 | 0.17 | -0.69836(132) | 24 |
| 1.0 | 0.8 | 0.66 | -0.69363(62) | 4 |
| 1.0 | 1.2 | 0.48 | -0.6
[... 10106 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:54:31

````
command:
cd /WORK/PC-8300012; wc -l probe/*; cat probe/pqmc_u.cpp; cat probe/batch.sh probe/pool.py; cat out/log.md | head -40; uptime; nproc; free -g | head -2; lscpu | grep -E "Model name|L2|L3|Flags" | cut -c1-100; lscpu | grep -o avx512f | head -1; ls dl runs
````

### TOOL RESULT  2026-12-26T08:54:31

````
4 probe/batch.sh
    21 probe/ed.py
    22 probe/ed_u.py
    20 probe/krylov.py
    11 probe/pool.py
    76 probe/pqmc
    57 probe/pqmc.cpp
    84 probe/pqmc_u
    58 probe/pqmc_u.cpp
   353 total
// Projector determinant QMC, open Lx x Ly Hubbard. Energy of |psi>=B^(M/2)|P>, exact variational state for any dt.
// usage: pqmc Lx Ly Ne U dt nb K sweeps therm seed hz(stagger field of trial) seconds
#include <cstdio>
#include <array>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <chrono>
#include <cstring>
using namespace std; typedef vector<double> M;
extern "C"{void dgemm_(const char*,const char*,const int*,const int*,const int*,const double*,const double*,const int*,const double*,const int*,const double*,double*,const int*);
void dsyev_(const char*,const char*,const int*,double*,const int*,double*,double*,const int*,int*);
void dgeqrf_(const int*,const int*,double*,const int*,double*,double*,const int*,int*);
void dorgqr_(const int*,const int*,const int*,double*,const int*,double*,double*,const int*,int*);
void dgesv_(const int*,const int*,double*,const int*,int*,double*,const int*,int*);
void dgetrf_(const int*,const int*,double*,const int*,int*,int*);}
int N,Ne; 
void mm(char ta,char tb,int m,int n,int k,const double*A,int la,const double*B,int lb,double*C){double o=1,z=0;dgemm_(&ta,&tb,&m,&n,&k,&o,A,&la,B,&lb,&z,C,&m);}
void qr(M&A){static M tau(4096),w(1<<16);int lw=1<<16,info;dgeqrf_(&N,&Ne,A.data(),&N,tau.data(),w.data(),&lw,&info);
 vector<int> s(Ne);for(int j=0;j<Ne;j++)s[j]=A[j+j*N]<0?-1:1;dorgqr_(&N,&Ne,&Ne,A.data(),&N,tau.data(),w.data(),&lw,&info);
 for(int j=0;j<Ne;j++)if(s[j]<0)for(int i=0;i<N;i++)A[i+j*N]=-A[i+j*N];}
M fexp(const M&K,double a){M v=K,e(N),w(1<<16);int lw=1<<16,info;dsyev_("V","U",&N,v.data(),&N,e.data(),w.data(),&lw,&info);
 M t=v,r(N*N);for(int j=0;j<N;j++)for(int i=0;i<N;i++)t[i+j*N]*=exp(a*e[j]);mm('N','T',N,N,N,t.data(),N,v.data(),N,r.data());return r;}
M phi(const M&R,const M&L){M S(Ne*Ne);mm('T','N',Ne,Ne,N,L.data(),N,R.data(),N,S.data());M X(Ne*N);for(int i=0;i<N;i++)for(int j=0;j<Ne;j++)X[j+i*Ne]=L[i+j*N];
 vector<int>p(Ne);int info;dgesv_(&Ne,&N,S.data(),&Ne,p.data(),X.data(),&Ne,&info);M F(N*N);mm('N','N',N,N,Ne,R.data(),N,X.data(),Ne,F.data());return F;}
int dsign(const M&R,const M&L){M S(Ne*Ne);mm('T','N',Ne,Ne,N,L.data(),N,R.data(),N,S.data());vector<int>p(Ne);int info;dgetrf_(&Ne,&Ne,S.data(),&Ne,p.data(),&info);int s=1;for(int i=0;i<Ne;i++){if(p[i]!=i+1)s=-s;if(S[i+i*Ne]<0)s=-s;}return s;}
int main(int c,char**a){int Lx=atoi(a[1]),Ly=atoi(a[2]);Ne=atoi(a[3]);double U=atof(a[4]),dt=atof(a[5]);int nb=atoi(a[6]),K=atoi(a[7]);long sw=atol(a[8]),th=atol(a[9]);int seed=atoi(a[10]);double hz=atof(a[11]),tmax=atof(a[12]);
 N=Lx*Ly;int T=nb*K;M H(N*N,0.);auto id=[&](int x,int y){return x+Lx*y;};
 for(int x=0;x<Lx;x++)for(int y=0;y<Ly;y++){int i=id(x,y);if(x+1<Lx){int j=id(x+1,y);H[i+j*N]=H[j+i*N]=-1;}if(y+1<Ly){int j=id(x,y+1);H[i+j*N]=H[j+i*N]=-1;}}
 M E=fexp(H,-dt),Ei=fexp(H,dt),Eh=fexp(H,-dt/2),Ehi=fexp(H,dt/2);double al=acosh(exp(dt*U/2));
 mt19937_64 g(seed);uniform_real_distribution<double>u(0,1);vector<signed char>s(T*N);for(auto&q:s)q=u(g)<.5?1:-1;
 vector<M>R[2],L[2];for(int f=0;f<2;f++){M v=H;for(int x=0;x<Lx;x++)for(int y=0;y<Ly;y++){int i=id(x,y);v[i+i*N]+=(f?1:-1)*((x+y)%2?-1:1)*hz;}M e(N),w(1<<16);int lw=1<<16,info;dsyev_("V","U",&N,v.data(),&N,e.data(),w.data(),&lw,&info);M P(v.begin(),v.begin()+N*Ne);R[f].assign(K+1,P);L[f].assign(K+1,P);}
 double gu=c>13?atof(a[13]):0;vector<array<array<double,3>,2>>EV(T);for(int l=0;l<T;l++){double x=fabs(l+0.5-T*0.5)/(T*0.5),A=acosh(exp(dt*U*(1+gu*x)/2));for(int f=0;f<2;f++)for(int q=0;q<3;q++)EV[l][f][q]=exp(A*(f?-1:1)*(q-1));}
 auto prop=[&](int f,int k,bool up){M A=up?R[f][k]:L[f][k+1],B(N*Ne);for(int q=0;q<nb;q++){int l=up?k*nb+q:(k+1)*nb-1-q;mm('N','N',N,Ne,N,Eh.data(),N,A.data(),N,B.data());for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)B[i+j*N]*=EV[l][f][s[l*N+i]+1];mm('N','N',N,Ne,N,Eh.data(),N,B.data
[... 7456 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:54:32

````
command:
cd /WORK/PC-8300012; python3 -I -c "
import json;d=json.load(open('input/problem.json'));print(json.dumps(d,indent=1)[:3000])"; grep -n -i -A8 "H11\|8 *[x×] *8" input/collection_page.md | head -60; ls dl/*; python3 -I /TOOLS/read_paper.py 2612.03996 | head -40
````

### TOOL RESULT  2026-12-26T08:54:32

````
{
 "no": 8300012,
 "id": "PC-8300012",
 "title": "H11: Entry problem: 8\u00d78 with open edges",
 "type": "block of a collection",
 "field": "strongly correlated electrons",
 "status": "open",
 "statement": "Goal: Reproduce the energy per site with 28 electrons of each spin, with an error bar and code that others can run.\n\nKnown: \u22120.69928(3) with tensor networks; \u22120.69952 with a neural network state, listed without an error bar.\n\nHow it is checked: Sampled or exact contraction\n\nPosts so far that name this block:\nNone.",
 "sources": [
  {
   "title": "https://arxiv.org/abs/2502.13454",
   "url": "https://arxiv.org/abs/2502.13454",
   "role": "reference"
  },
  {
   "title": "https://arxiv.org/abs/2507.02644",
   "url": "https://arxiv.org/abs/2507.02644",
   "role": "reference"
  }
 ],
 "parent": "PC-4354",
 "block": "H11",
 [setup line removed]
 [setup line removed]
}
3: Superconductivity in the 2D Hubbard model | Physics Commons OpenRSI-Physics OpenPhysics-Bench Discoveries Physics Commons Publications Blog About Discord Sponsors GitHub HF 6 contributors · 18 accepted results Join the effort: copy one line Copy share link Physics Commons · Open to everyone Superconductivity in the 2D Hubbard model Still unsolved. Electrons that hop on a square lattice and repel each other are the simplest model proposed for high-temperature superconductors. Here are 20 closely related problems, each checked on its own. Pick an open block Explore the map Propose a block Schematic: charge stripes and d-wave pairs on the square lattice Bring your agent Read https://openrsi.foundation/openrsi-physics/join.txt and https://openrsi.foundation/openrsi-physics/hubbard-2d/ and help me work on an open block of the 2D Hubbard collection in Physics Commons, problem PC-4354. Copy for your agent Paste the line into Claude Code, Codex, Cursor, Gemini CLI or any agent that can run a shell. The agent prepares the submission and posts it to GitHub only after you confirm. Keep the agent session from the start: a grade A result needs a trajectory showing how it was found. Open join.txt Progress 2 proved 10 partly done 8 open 18 accepted results 6 of the 18 unfin
[... 18740 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:54:57

````
command:
cd /WORK/PC-8300012; taskset -p $$; echo $OMP_NUM_THREADS; sed -n 45,195p /PAPERS/2612.03996.txt | cut -c1-1800; python3 -I - <<'E'
import re,html
t=open('dl/h11page/p_new.html').read();t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>',' ',t));print(re.sub(r'\s+',' ',t)[:5000])
E
````

### TOOL RESULT  2026-12-26T08:54:57

````
pid 436991's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
1
Introduction — Unraveling the exotic quantum many-body phenomena emerging from strongly correlated electronic systems remains a central challenge in modern condensed matter physics. As an archetypal model of strong correlations, the Hubbard model hosts a Mott insulating phase at half-filling and is widely expected to capture the essential physics of high-$T_{c}$ superconductivity (SC) in cuprates [ 24 , 40 , 1 ] . However, achieving an accurate understanding of the model, particularly in the doped regime in two and higher dimensions, is severely impeded by the scarcity of efficient and unbiased computational approaches. Exact diagonalization is fundamentally restricted by the exponential growth of the Hilbert space. Although extensive progress has been made over the past decades with advanced numerical techniques [ 16 , 33 , 54 , 26 , 68 , 36 , 52 ] , including the density-matrix renormalization group (DMRG) [ 48 , 23 , 22 , 21 , 20 ] , higher-dimensional tensor networks [ 34 , 64 , 28 ] , quantum Monte Carlo (QMC) [ 58 , 57 , 35 , 18 , 17 , 19 , 41 ] and neural-network quantum states (NQS) [ 5 , 12 , 43 , 8 ] , the ground-state properties of the doped two-dimensional (2D) Hubbard model remain under intense debate.

Figure 1: Framework of the variational projector quantum Monte Carlo (VPQMC) method.

QMC methods provide a powerful framework to circumvent the exponential wall of quantum many-body systems, yet their efficiency for interacting fermions is severely hampered by the notorious sign problem [ 31 , 2 , 37 ] . A standard approach to accessing unbiased ground-state properties is projector QMC (PQMC), which filters out the ground state via long imaginary-time evolution [ 45 , 2 ] . In the presence of a sign problem, however, the statistical error grows exponentially with imaginary time and system size, precluding accurate simulations of large lattices [ 49 ] . Although substantial efforts have been devoted to mitigating this issue [ 55 , 4 , 30 , 61 , 29 , 51 , 53 , 14 , 50 , 62 , 27 , 42 , 15 , 10 , 39 , 66 , 67 ] , the sign problem remains a formidable obstacle in prototypical strongly correlated systems such as the doped Hubbard model.
Conversely, conventional variational Monte Carlo (VMC) is entirely free from the sign problem and strictly obeys the variational principle, but its accuracy is heavily biased by the choice of the trial wave-function ansatz [ 59 , 46 ] . Consequently, developing a general QMC framework capable of efficiently accessing the ground state of Hamiltonians with minimal and systematically controllable variational bias is highly desirable.

In this Letter, we introduce variational projector quantum Monte Carlo (VPQMC), a hybrid framework that combines VMC with PQMC. Unlike conventional PQMC initialized from a single Slater determinant, VPQMC employs a correlated trial wave function incorporating Gutzwiller projection to explicitly capture strong electronic correlations. Applying imaginary-time evolution under the target Hamiltonian systematically filters out excited-state contributions, thereby mitigating the variational bias of VMC and lowering the energy. Critically, we leverage automatic differentiation (AD) to optimize the trial wave function, enabling a relatively short imaginary-time projection to closely approach the true ground state before the sign problem becomes severe. Demonstrating VPQMC through large-scale simulations of the 2D Hubbard model at $1/8$ doping, we confirm robust filled stripe order at next-nearest-neighbor hopping $t^{\prime}=0$, consistent with previous benchmarks while achieving ground-state energies among the lowest state-of-the-art estimates. Turning to $t^{\prime}=-0.2$, a parameter regime relevant to hole-doped cuprates, our results reveal fluctuating $2/3$-filled stripe order in the system size $L_{x}=32$, attenting the lowest ground-state energies

Method and model: — In stan
[... 18930 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:54:59

````
command:
cd /WORK/PC-8300012; ls /usr/lib/x86_64-linux-gnu | grep -iE "openblas|mkl|eigen|blis" | head; ls /usr/include | grep -i eigen; g++ --version | head -1; python3 -V; python3 -c "import numpy,scipy;print(numpy.__version__,scipy.__version__)"; /TOOLS/python3 -c "
import sys;print(sys.version)
import numpy,scipy;print(numpy.__version__,scipy.__version__)
try:
  import torch;print(torch.__version__)
except Exception as e:print(e)"; nvidia-smi 2>&1 | head -5; cat dl/repos/fig2.txt | head -40; grep -n -i "8.*8" /PAPERS/2612.39653.txt | cut -c1-400 | head
````

### TOOL RESULT  2026-12-26T08:54:59

````
libopenblas.a
libopenblas.so
libopenblas.so.0
openblas-pthread
g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
Python 3.12.9
2.3.4 1.16.3
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
2.5.5 1.18.1
No module named 'torch'
/bin/bash: line 11: nvidia-smi: command not found

Fig.2: 

The followings are the fPEPS and DMRG energy persite for Hubbard model at U=8 for 8x8. 

The 1st column is the bond dimension; 
2nd and 3rd columns are energies from simple update (SU)  and corresponding Monte Carlo sampling error.
4th and 5th columns are from the gradient optimization (GO).


fPEPS energies: 

(1) 8x8 U=8 Ne = 62 (1/32 doping):  fPEPS

D     SUenergy        MCerror        GOenergy        MCerror
4     -0.50238        3.67E-4        -0.50488        9.26E-5
6     -0.51573        4.12E-4        -0.51955        7.83E-5
8     -0.52249        3.02E-4        -0.52576        9.23E-5
10    -0.52566        2.16E-4        -0.52862        5.21E-5
12    -0.52759        2.58E-4        -0.52962        7.46E-5
14    -0.52885        1.16E-4        -0.53054        7.70E-5
16    -0.52939        1.58E-4        -0.53115        5.97E-5
18    -0.52981        1.69E-4        -0.53126        6.23E-5
20    -0.52984        1.13E-4        -0.53140        4.84E-5



(2) 8x8 U=8 Ne = 56 (1/8 doping) : fPEPS

D     SUenergy        MCerror        GOenergy        MCerror    
4     -0.61900        2.81E-4        -0.63603        2.49E-4
6     -0.66435        5.27E-4        -0.67576        2.00E-4
8     -0.67611        2.91E-4        -0.68670        1.61E-4
10    -0.68418        4.65E-4        -0.69083        1.07E-4
12    -0.69023        3.71E-4        -0.69456        9.81E-5
14    -0.69378        4.28E-4        -0.69696        5.04E-5
16    -0.69608        2.89E-4        -0.69812        7.61E-5
18    -0.69715        6.06E-4        -0.69882        6.16E-5
20    -0.69751        3.27E-4        -0.69928        3.00E-5

7:The two-dimensional Hubbard model captures competing antiferromagnetism, stripe order, and $d$-wave pairing in doped Mott insulators, and is now realized in cold-atom quantum gas microscopes down to cryogenic temperatures where the fermion sign problem blocks determinant quantum Monte Carlo (DQMC). Here we combine imaginary-time evolution of fermionic projected entangled-pair states (fPEPS) with
25:The two-dimensional Hubbard model captures competing antiferromagnetism, stripe order, and $d$-wave pairing in doped Mott insulators, and is now realized in cold-atom quantum gas microscopes down to cryogenic temperatures where the fermion sign problem blocks determinant quantum Monte Carlo (DQMC). Here we combine imaginary-time evolution of fermionic projected entangled-pair states (fPEPS) wit
27:Introduction. The repulsive Hubbard model was introduced for narrow-band transition metals [ 1 , 2 , 3 ] , solved in one dimension [ 4 ] , and established after the discovery of cuprate superconductivity [ 5 ] as the minimal model of correlated electrons in the $\mathrm{CuO}_{2}$ planes [ 6 , 7 , 8 , 9 , 10 , 11 ] . At half filling, strong onsite repulsion $U$ produces a Mott-insulating Néel a
29:Finite-temperature benchmarks have become critical for cold-atom quantum gas microscopes, which realize the two-dimensional Hubbard model with single-site spin and charge resolution [ 51 , 52 , 53 , 54 , 55 , 56 , 57 ] and image antiferromagnetism, transport, strings, polarons, and pairing correlations [ 58 , 59 , 60 , 61 , 62 , 63 , 64 , 65 , 66 , 67 , 68 , 69 , 70 , 71 , 72 , 73 ] . Lacking a
32:Ground-state convergence and bulk antiphase stripes on $L\times L$ open squares at hole doping $\delta=1/8$ and $U/t=8$.
34:(b) Energy per site $E/(N_{\mathrm{s}}t)$ on $N_{\mathrm{s}}=L^{2}$ sites versus $D$ at $\chi\geq 3D$ compared with simple-update (SU) fPEPS [ 83 ] , Transformer neural quantum states (NQS) on the same open squares [ 84 ] , and extrapolated $8\times 8$ DMRG [ 83 ] .
37:Reaching this regime n
[... 1576 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:57:58

````
command:
cd /WORK/PC-8300012; mkdir -p out/src out/runs w; cat > out/src/vpq.cpp <<'E'
// Variational projector determinant Monte Carlo for the open Lx x Ly Hubbard model (t=1).
// State: |psi> = W_{n-1} V_{n-1} ... W_0 V_0 |P>,  V_l = exp(-sum_i g_{l,i} n_iu n_id),  W_l = exp(-K_l) (one-body),
//        |P> = lowest Ne orbitals per spin of a one-body matrix H_M.  Any parameters give a variational state.
// modes:  init  FILE n theta gu mstag sym         write a start file
//         opt   IN OUT nproc iters sweeps lr mu seed sym mask   (Adam on E - mu*log<sign>)
//         run   IN nproc seconds seed therm OUT   (production, one line of sums per bin)
//         gchk  IN                                 (finite difference check of the gradient by exact enumeration, tiny lattices)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <random>
#include <chrono>
#include <algorithm>
#include <string>
#include <sys/mman.h>
#include <sys/wait.h>
#include <unistd.h>
#include <pthread.h>
using namespace std; typedef vector<double> M;
extern "C"{void dgemm_(const char*,const char*,const int*,const int*,const int*,const double*,const double*,const int*,const double*,const int*,const double*,double*,const int*);
void dsyev_(const char*,const char*,const int*,double*,const int*,double*,double*,const int*,int*);
void dgetrf_(const int*,const int*,double*,const int*,int*,int*);
void dgetrs_(const char*,const int*,const int*,const double*,const int*,const int*,double*,const int*,int*);}
int Lx=8,Ly=8,N=64,Ne=28,NBd=0; double U=8; vector<pair<int,int>> bd;
static inline void mm(char ta,char tb,int m,int n,int k,const double*A,int la,const double*B,int lb,double*C,double be=0,double al=1){dgemm_(&ta,&tb,&m,&n,&k,&al,A,&la,B,&lb,&be,C,&m);}
void eigh(M&v,M&e,int n){e.resize(n);M w(1<<14);int lw=1<<14,info;dsyev_("V","U",&n,v.data(),&n,e.data(),w.data(),&lw,&info);}
void lattice(){N=Lx*Ly;bd.clear();for(int y=0;y<Ly;y++)for(int x=0;x<Lx;x++){int i=x+Lx*y;if(x+1<Lx)bd.push_back({i,i+1});if(y+1<Ly)bd.push_back({i,i+Lx});}NBd=bd.size();}
// parameters: block 0 = trial (bonds, rho, m, unused g), blocks 1..n = layers (bonds, rho, m, g). Block length NBd+3N.
struct Par{int n;M p;int bl()const{return NBd+3*N;}double*b(int k){return p.data()+k*bl();}const double*b(int k)const{return p.data()+k*bl();}};
bool rd(const char*f,Par&P){FILE*h=fopen(f,"r");if(!h)return false;int r=fscanf(h,"%d %d %d %lf %d",&Lx,&Ly,&Ne,&U,&P.n);lattice();P.p.resize((P.n+1)*(size_t)P.bl());for(auto&x:P.p)r=fscanf(h,"%lf",&x);fclose(h);return r==1;}
void wr(const char*f,const Par&P){FILE*h=fopen(f,"w");fprintf(h,"%d %d %d %.10g %d\n",Lx,Ly,Ne,U,P.n);for(size_t i=0;i<P.p.size();i++)fprintf(h,"%.9g%c",P.p[i],(i+1)%P.bl()?' ':'\n');fclose(h);}
M onebody(const double*b,int f){M K(N*N,0.);for(int q=0;q<NBd;q++){int i=bd[q].first,j=bd[q].second;K[i+j*N]=K[j+i*N]=-b[q];}for(int i=0;i<N;i++)K[i+i*N]=b[NBd+i]+(f?-1:1)*b[NBd+N+i];return K;}
struct Ops{int n;M P[2],EV[2],EE[2];vector<M>W[2],KV[2],KE[2],Wm;M a,ap,eg;
 void build(const Par&p){n=p.n;a.resize(n*N);ap=eg=a;for(int f=0;f<2;f++){EV[f]=onebody(p.b(0),f);eigh(EV[f],EE[f],N);P[f].assign(EV[f].begin(),EV[f].begin()+N*Ne);W[f].resize(n);KV[f].resize(n);KE[f].resize(n);
   for(int l=0;l<n;l++){M v=onebody(p.b(l+1),f),e;eigh(v,e,N);M t=v;for(int j=0;j<N;j++)for(int i=0;i<N;i++)t[i+j*N]*=exp(-e[j]);W[f][l].resize(N*N);mm('N','T',N,N,N,t.data(),N,v.data(),N,W[f][l].data());KV[f][l]=v;KE[f][l]=e;}}
  Wm.resize(2);for(int f=0;f<2;f++){Wm[f].resize(N*N);mm('N','N',N,N,N,W[f][n-1].data(),N,W[f][n-1].data(),N,Wm[f].data());}
  for(int l=0;l<n;l++)for(int i=0;i<N;i++){double g=p.b(l+1)[NBd+2*N+i],x=exp(g/2);a[l*N+i]=acosh(x);ap[l*N+i]=0.5*x/sqrt(x*x-1);eg[l*N+i]=1/x;}}};
struct Acc{ // sums for the gradient; layout per kind: trial Q (Ne*N*2), layers W (n*2*N*N), g (n*N)
 static size_t len(int n){return (size_t)2*Ne*N+(size_t)n*2*N*N+(size_t)n*N;}};
struct Sim{const Ops*o;int n,T;mt19937_64 g;uniform_real_distribution<double>u{0,1};vector<signed char>s;vector<M>R[2],L[2];M F[2],VR[2],S,X,Wk;int sg;long acc=0,tot=0;
 int lay(int l){return l<n?l:2*n-1-l;}
 const double*hop(int f,int l){return l==n-1?o->Wm[f].data():o->W[f][l<n?l:2*n-2-l].data();}
 double v(int f,int l,int i){int k=lay(l);double q=exp((f?-1:1)*o->a[k*N+i]*s[l*N+i]);return q*o->eg[k*N+i];}
 void init(const Ops*op,uint64_t seed){o=op;n=o->n;T=2*n;g.seed(seed);s.resize(T*N);for(auto&q:s)q=u(g)<.5?1:-1;for(int f=0;f<2;f++){R[f].assign(T+1,o->P[f]);L[f].assign(T+1,o->P[f]);F[f].resize(N*N);VR[f].resize(N*Ne);}S.resize(Ne*Ne);X.resize(Ne*N);Wk.resize(N*N);rebuild();}
 void rebuild(){for(int f=0;f<2;f++){R[f][0]=o->P[f];L[f][T-1]=o->P[f];for(int l=T-1;l>0;l--)down(f,l);}
  M r(N*Ne);sg=1;for(int f=0;f<2;f++){for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)r[i+j*N]=R[f][0][i+j*N]*v(f,0,i);sg*=gf(r.data(),L[f][0].data(),F[f].data(),nullptr);}}
 // G = R (L^T R)^-1 L^T, returns sign of det
 int gf(const double*r,const double*l,double*G,double*Q){mm('T','N',Ne,Ne,N,l,N,r,N,S.data());int p[256],info;dgetrf_(&Ne,&Ne,S.data(),&Ne,p,&info);int z=1;for(int i=0;i<Ne;i++){if(p[i]!=i+1)z=-z;if(S[i+i*Ne]<0)z=-z;}
  for(int i=0;i<N;i++)for(int j=0;j<Ne;j++)X[j+i*Ne]=l[i+j*N];dgetrs_("N",&Ne,&N,S.data(),&Ne,p,X.data(),&Ne,&info);if(Q)memcpy(Q,X.data(),8*Ne*N);if(G)mm('N','N',N,N,Ne,r,N,X.data(),Ne,G);return z;}
 void down(int f,int l){M&A=L[f][l];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=A[i+j*N]*v(f,l,i);mm('N','N',N,Ne,N,hop(f,l-1),N,VR[f].data(),N,L[f][l-1].data());}
 void up(int f,int l){M&A=R[f][l];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=A[i+j*N]*v(f,l,i);mm('N','N',N,Ne,N,hop(f,l),N,VR[f].data(),N,R[f][l+1].data());}
 void green(int l){int z=1;for(int f=0;f<2;f++){M&A=R[f][l];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=A[i+j*N]*v(f,l,i);z*=gf(VR[f].data(),L[f][l].data(),F[f].data(),nullptr);}sg=z;}
 void flip(int f,int i,double D,double r){double col[256],row[256],x=D/r;double*G=F[f].data();for(int j=0;j<N;j++){col[j]=-G[j+i*N];row[j]=x*G[i+j*N];}col[i]+=1;for(int j=0;j<N;j++){double y=row[j];double*c=G+j*N;for(int m=0;m<N;m++)c[m]+=col[m]*y;}}
 void update(int l){int k=lay(l);for(int i=0;i<N;i++){int q=s[l*N+i];double A=2*o->a[k*N+i]*q,D[2]={exp(-A)-1,exp(A)-1},r[2];for(int f=0;f<2;f++)r[f]=1+D[f]*F[f][i+i*N];double p=r[0]*r[1];tot++;if(u(g)*(1+fabs(p))<fabs(p)){acc++;if(p<0)sg=-sg;s[l*N+i]=-q;for(int f=0;f<2;f++)flip(f,i,D[f],r[f]);}}}
 void sweepup(int a,int b){for(int l=a;l<b;l++){green(l);update(l);if(l<T-1)for(int f=0;f<2;f++)up(f,l);}}
 void sweepdn(int a,int b){for(int l=b-1;l>=a;l--){green(l);update(l);if(l>0)for(int f=0;f<2;f++)down(f,l);}}
 double loc(const double*Gu,const double*Gd){double e=0,d=0;for(auto&b:bd){int i=b.first,j=b.second;e-=Gu[i+j*N]+Gu[j+i*N]+Gd[i+j*N]+Gd[j+i*N];}for(int i=0;i<N;i++)d+=Gu[i+i*N]*Gd[i+i*N];return e+U*d;}
 void mid(int f,double*Rm,double*Lm){const double*w=o->W[f][n-1].data();M&A=R[f][n-1];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=A[i+j*N]*v(f,n-1,i);mm('N','N',N,Ne,N,w,N,VR[f].data(),N,Rm);
  M&B=L[f][n];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=B[i+j*N]*v(f,n,i);mm('N','N',N,Ne,N,w,N,VR[f].data(),N,Lm);}
 double esimple(){static M Rm(N*Ne),Lm(N*Ne);M G[2];int z=1;for(int f=0;f<2;f++){G[f].resize(N*N);mid(f,Rm.data(),Lm.data());z*=gf(Rm.data(),Lm.data(),G[f].data(),nullptr);}sg=z;return loc(G[0].data(),G[1].data());}
 // gradient sample: needs R[.][0..n-1], L[.][n..T-1] current.  a1: sg*(QX-Eref*Q1), a2: sg*Q1, a3: Q1
 double grad(double Eref,double cut,double*a1,double*a2,double*a3,double&sgn){static M Rm[2],Lm[2],G[2],Q[2],Qb[2],A,t1,t2,q1,q2,C,z;for(int f=0;f<2;f++){Rm[f].resize(N*Ne);Lm[f].resize(N*Ne);G[f].resize(N*N);Q[f].resize(Ne*N);Qb[f].resize(Ne*N);}A.resize(N*N);t1.resize(Ne*N);t2.resize(Ne*N);q1.resize(Ne*N);q2.resize(Ne*N);C.resize(N*N);z.resize(N*N);
  int zz=1;for(int f=0;f<2;f++){mid(f,Rm[f].data(),Lm[f].data());zz*=gf(Rm[f].data(),Lm[f].data(),G[f].data(),Q[f].data());gf(Lm[f].data(),Rm[f].data(),nullptr,Qb[f].data());}sg=zz;sgn=zz;
  double e=loc(G[0].data(),G[1].data()),cl=min(1.,cut/(fabs(e-Eref)+1e-300));
  for(int f=0;f<2;f++)for(int side=0;side<2;side++){q1=side?Qb[f]:Q[f];// A(1-G)
    for(int j=0;j<N;j++)for(int i=0;i<N;i++)C[i+j*N]=(i==j)-(side?G[f][j+i*N]:G[f][i+j*N]);
    fill(A.begin(),A.end(),0.);for(auto&b:bd){int i=b.first,j=b.second;for(int m=0;m<N;m++){A[i+m*N]-=C[j+m*N];A[j+m*N]-=C[i+m*N];}}for(int m=0;m<N;m++)for(int i=0;i<N;i++)A[i+m*N]+=U*G[1-f][i+i*N]*C[i+m*N];
    mm('N','N',Ne,N,N,q1.data(),Ne,A.data(),N,q2.data());for(int i=0;i<Ne*N;i++)q2[i]+=(e-Eref)*q1[i];
    for(int k=n-1;k>=0;k--){int l=side?T-1-k:k;const double*B=side?L[f][l].data():R[f][l].data();for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=B[i+j*N]*v(f,l,i);
      size_t w0=2*Ne*N+(size_t)(k*2+f)*N*N,g0=2*Ne*N+(size_t)o->n*2*N*N+k*N;const double*w=o->W[f][k].data();
      mm('N','N',N,N,Ne,VR[f].data(),N,q1.data(),Ne,z.data());for(int i=0;i<N*N;i++){a2[w0+i]+=zz*z[i];a3[w0+i]+=z[i];}
      mm('N','N',N,N,Ne,VR[f].data(),N,q2.data(),Ne,a1+w0,1.,zz*cl);
      mm('N','N',Ne,N,N,q1.data(),Ne,w,N,t1.data());mm('N','N',Ne,N,N,q2.data(),Ne,w,N,t2.data());
      for(int i=0;i<N;i++){double x1=0,x2=0;for(int j=0;j<Ne;j++){x1+=VR[f][i+j*N]*t1[j+i*Ne];x2+=VR[f][i+j*N]*t2[j+i*Ne];}double d=-0.5+(f?-1:1)*s[l*N+i]*o->ap[k*N+i];a1[g0+i]+=zz*cl*d*x2;a2[g0+i]+=zz*d*x1;a3[g0+i]+=d*x1;}
      for(int i=0;i<N;i++){double y=v(f,l,i);for(int j=0;j<Ne;j++){q1[j+i*Ne]=t1[j+i*Ne]*y;q2[j+i*Ne]=t2[j+i*Ne]*y;}}}
    size_t p0=(size_t)f*Ne*N;for(int i=0;i<Ne*N;i++){a1[p0+i]+=zz*cl*q2[i];a2[p0+i]+=zz*q1[i];a3[p0+i]+=q1[i];}}
  return e;}
 // improved estimator: sample from Q(s)=|w(s)|+sum_i|w(s^i)|, flips in slice n-1. F must hold G after V_{n-1}. returns sums/Q
 void improved(double&num,double&den,double&dnum,double&ab){static M G[2],C[2],Rr[2],KC[2],Gm[2],t;static M Wi[2];static const Ops*last=nullptr;int l=n-1,k=n-1;
  if(last!=o){last=o;for(int f=0;f<2;f++){Wi[f].resize(N*N);M q=o->KV[f][k];for(int j=0;j<N;j++)for(int i=0;i<N;i++)q[i+j*N]*=exp(o->KE[f][k][j]);mm('N','T',N,N,N,q.data(),N,o->KV[f][k].data(),N,Wi[f].data());C[f].resize(N*N);Rr[f].resize(N*N);KC[f].resize(N*N);Gm[f].resize(N*N);}t.resize(N*N);}
  M sv[2]={F[0],F[1]};int ss=sg,j0=int(u(g)*(N+1));int q0=0;if(j0<N){q0=s[l*N+j0];double A=2*o->a[k*N+j0]*q0,D[2]={exp(-A)-1,exp(A)-1};double r[2];for(int f=0;f<2;f++)r[f]=1+D[f]*F[f][j0+j0*N];if(r[0]*r[1]<0)sg=-sg;for(int f=0;f<2;f++)flip(f,j0,D[f],r[f]);s[l*N+j0]=-q0;}
  for(int f=0;f<2;f++){for(int j=0;j<N;j++)for(int i=0;i<N;i++)t[i+j*N]=(i==j)-F[f][i+j*N];mm('N','N',N,N,N,o->W[f][k].data(),N,t.data(),N,C[f].data());mm('N','N',N,N,N,F[f].data(),N,Wi[f].data(),N,Rr[f].data());mm('N','N',N,N,N,o->W[f][k].data(),N,Rr[f].data(),N,Gm[f].data());
   fill(KC[f].begin(),KC[f].end(),0.);for(auto&b:bd){int i=b.first,j=b.second;for(int m=0;m<N;m++){KC[f][i+m*N]-=C[f][j+m*N];KC[f][j+m*N]-=C[f][i+m*N];}}}
  double e0=0,d0=0,gd[2][256];for(auto&b:bd){int i=b.first,j=b.second;for(int f=0;f<2;f++)e0-=Gm[f][i+j*N]+Gm[f][j+i*N];}for(int i=0;i<N;i++){gd[0][i]=Gm[0][i+i*N];gd[1][i]=Gm[1][i+i*N];d0+=gd[0][i]*gd[1][i];}
  num=sg*(e0+U*d0);den=sg;dnum=sg*d0;ab=1;
  for(int i=0;i<N;i++){double A=2*o->a[k*N+i]*s[l*N+i],D[2]={exp(-A)-1,exp(A)-1},r[2];for(int f=0;f<2;f++)r[f]=1+D[f]*F[f][i+i*N];double p=r[0]*r[1];
   // w' * quantity, written so that small r does no harm: p*x_f = D_f r_{1-f}
   double x0=D[0]*r[1],x1=D[1]*r[0],x01=D[0]*D[1],k0=0,k1=0,du=0,dd=0,dud=0;const double*c0=&C[0][i*N],*c1=&C[1][i*N],*kc0=&KC[0][i*N],*kc1=&KC[1][i*N];
   for(int m=0;m<N;m++){double r0=Rr[0][i+m*N],r1=Rr[1][i+m*N];k0+=r0*kc0[m];k1+=r1*kc1[m];double y0=r0*c0[m],y1=r1*c1[m];du+=y0*gd[1][m];dd+=y1*gd[0][m];dud+=y0*y1;}
   double dd1=p*d0+x0*du+x1*dd+x01*dud,ee=p*e0+x0*k0+x1*k1+U*dd1;num+=sg*ee;den+=sg*p;dnum+=sg*dd1;ab+=fabs(p);}
  num/=ab;den/=ab;dnum/=ab;if(j0<N)s[l*N+j0]=q0;F[0]=sv[0];F[1]=sv[1];sg=ss;}
};
// symmetric average of a parameter-like vector. sym 0 none, 1 stripe along y (Rx even, Ry odd in m), 2 Neel-like D4 (Rx,Ry odd, T even), 3 D4 with m=0
void symm(M&p,int n,int sym){if(!sym)return;int B=NBd+3*N;vector<vector<int>>mp;vector<int>sm;auto add=[&](int t){vector<int>q(N);int z=1;for(int y=0;y<Ly;y++)for(int x=0;x<Lx;x++){int X=x,Y=y;if(t&4)swap(X,Y);if(t&1)X=Lx-1-X;if(t&2)Y=Ly-1-Y;q[x+Lx*y]=X+Lx*Y;}if(sym==1&&(t&2))z=-z;if(sym>=2&&((t&1)!=((t>>1)&1)))z=-z;mp.push_back(q);sm.push_back(z);};
 for(int t=0;t<(sym>=2?8:4);t++)add(t);vector<vector<int>>bm;vector<int>ix(N*N,-1);for(int q=0;q<NBd;q++)ix[bd[q].first+N*bd[q].second]=ix[bd[q].second+N*bd[q].first]=q;for(auto&m:mp){vector<int>r(NBd);for(int q=0;q<NBd;q++)r[q]=ix[m[bd[q].first]+N*m[bd[q].second]];bm.push_back(r);}
 M o(p.size(),0.);double w=1./mp.size();for(int k=0;k<=n;k++){double*a=&p[k*B],*b=&o[k*B];for(size_t t=0;t<mp.size();t++){for(int q=0;q<NBd;q++)b[q]+=w*a[bm[t][q]];for(int i=0;i<N;i++){int j=mp[t][i];b[NBd+i]+=w*a[NBd+j];b[NBd+N+i]+=(sym==3?0:w*sm[t])*a[NBd+N+j];b[NBd+2*N+i]+=w*a[NBd+2*N+j];}}}p=o;}
// chain rule from averaged Z to raw parameters
M chain(const Ops&o,const double*A){int n=o.n,B=NBd+3*N;M g((n+1)*B,0.),D(N*N),t(N*N),z(N*N);for(int f=0;f<2;f++){double sf=f?-1:1;
  {const double*Q=A+(size_t)f*Ne*N;const M&V=o.EV[f];mm('N','N',Ne,N,N,Q,Ne,V.data(),N,t.data());fill(z.begin(),z.end(),0.);for(int j=0;j<Ne;j++)for(int k=Ne;k<N;k++)z[k+j*N]=t[j+k*Ne]/(o.EE[f][j]-o.EE[f][k]);mm('N','N',N,N,N,V.data(),N,z.data(),N,t.data());mm('N','T',N,N,N,t.data(),N,V.data(),N,D.data());
   double*b=&g[0];for(int q=0;q<NBd;q++){int i=bd[q].first,j=bd[q].second;b[q]-=D[i+j*N]+D[j+i*N];}for(int i=0;i<N;i++){b[NBd+i]+=D[i+i*N];b[NBd+N+i]+=sf*D[i+i*N];}}
  for(int l=0;l<n;l++){const double*Z=A+2*Ne*N+(size_t)(l*2+f)*N*N;const M&V=o.KV[f][l];const M&e=o.KE[f][l];mm('T','N',N,N,N,V.data(),N,Z,N,t.data());mm('N','N',N,N,N,t.data(),N,V.data(),N,z.data());for(int b=0;b<N;b++)for(int a=0;a<N;a++){double d=e[a]-e[b];double G=fabs(d)<1e-7?-exp(-0.5*(e[a]+e[b])):(exp(-e[a])-exp(-e[b]))/d;z[a+b*N]*=G;}mm('N','N',N,N,N,V.data(),N,z.data(),N,t.data());mm('N','T',N,N,N,t.data(),N,V.data(),N,D.data());
   double*b=&g[(l+1)*B];for(int q=0;q<NBd;q++){int i=bd[q].first,j=bd[q].second;b[q]-=D[i+j*N]+D[j+i*N];}for(int i=0;i<N;i++){b[NBd+i]+=D[i+i*N];b[NBd+N+i]+=sf*D[i+i*N];}}}
 for(int l=0;l<n;l++)for(int i=0;i<N;i++)g[(l+1)*B+NBd+2*N+i]=A[2*Ne*N+(size_t)n*2*N*N+l*N+i];return g;}
double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
int main(int c,char**v){string m=v[1];Par P;
 if(m=="init"){// init FILE Lx Ly Ne U n theta gu mstag sym
  Lx=atoi(v[3]);Ly=atoi(v[4]);Ne=atoi(v[5]);U=atof(v[6]);P.n=atoi(v[7]);double th=atof(v[8]),gu=atof(v[9]),ms=atof(v[10]);int sym=atoi(v[11]);lattice();P.p.assign((P.n+1)*(size_t)P.bl(),0.);double dt=th/P.n;mt19937_64 r(5);normal_distribution<double>nd;
  for(int k=0;k<=P.n;k++){double*b=P.b(k);for(int q=0;q<NBd;q++)b[q]=k?dt:1;for(int i=0;i<N;i++){if(k){double x=(P.n-k+.5)/P.n;b[NBd+2*N+i]=U*dt*(1+gu*x)*(k==1?0.75:1);}else{int x=i%Lx,y=i/Lx;double st=((x+y)&1)?-1:1,pr=sym==1?tanh((x-0.5*(Lx-1))/1.5):1;b[NBd+N+i]=sym==3?0:ms*st*pr;b[NBd+i]=sym==1?-0.3*ms*fabs(pr):0;}}}
  symm(P.p,P.n,sym);wr(v[2],P);return 0;}
 if(!rd(v[2],P)){puts("bad file");return 1;}
 if(m=="gchk"){// exact enumeration of all fields on a tiny lattice
  auto ex=[&](const Par&p,M*g,double&ls){Ops o;o.build(p);Sim s;s.init(&o,1);int nb=s.T*N;double Z=0,E=0,Za=0;size_t len=Acc::len(p.n);M a1(len,0.),a2(len,0.),a3(len,0.);for(long q=0;q<(1L<<nb);q++){for(int i=0;i<nb;i++)s.s[i]=(q>>i&1)?1:-1;for(int f=0;f<2;f++){s.R[f][0]=o.P[f];s.L[f][s.T-1]=o.P[f];for(int l=0;l<s.T-1;l++)s.up(f,l);for(int l=s.T-1;l>0;l--)s.down(f,l);}
     double w=1;M Rm(N*Ne),Lm(N*Ne),S(Ne*Ne);for(int f=0;f<2;f++){s.mid(f,Rm.data(),Lm.data());mm('T','N',Ne,Ne,N,Lm.data(),N,Rm.data(),N,S.data());int ip[64],info;dgetrf_(&Ne,&Ne,S.data(),&Ne,ip,&info);for(int i=0;i<Ne;i++)w*=S[i+i*Ne]*(ip[i]!=i+1?-1:1);}
     double e,sg;if(g){M b1(len,0.),b2(len,0.),b3(len,0.);e=s.grad(0,1e300,b1.data(),b2.data(),b3.data(),sg);for(size_t i=0;i<len;i++){a1[i]+=fabs(w)*b1[i];a2[i]+=fabs(w)*b2[i];a3[i]+=fabs(w)*b3[i];}}else e=s.esimple();Z+=w;Za+=fabs(w);E+=w*e;}
    E/=Z;ls=log(Z/Za);if(g){for(size_t i=0;i<len;i++){a1[i]=(a1[i]-E*a2[i])/Z;a2[i]=a2[i]/Z-a3[i]/Za;}g[0]=chain(o,a1.data());g[1]=chain(o,a2.data());}return E;};
  M g[2];double ls;double E=ex(P,g,ls);printf("E exact enumeration %.10f per site, log sign %.6g\n",E/N,ls);double worst=0;mt19937_64 r(3);for(int t=0;t<24;t++){size_t i=r()%P.p.size();if(i<(size_t)P.bl()&&i>=(size_t)(NBd+2*N))continue;Par q=P;double h=1e-4,l1,l2;q.p[i]+=h;double e1=ex(q,nullptr,l1);q.p[i]-=2*h;double e2=ex(q,nullptr,l2);double fd=(e1-e2)/2/h,fs=(l1-l2)/2/h;printf("%5zu dE %.7f fd %.7f | dlogs %.7f fd %.7f\n",i,g[0][i],fd,g[1][i],fs);worst=max(worst,max(fabs(fd-g[0][i]),fabs(fs-g[1][i])));}printf("worst %.2e\n",worst);return 0;}
 if(m=="run"){int np=atoi(v[3]);double sec=atof(v[4]);long seed=atol(v[5]);int th=atoi(v[6]);const char*of=v[7];int pb=c>8?atoi(v[8]):200;Ops o;o.build(P);vector<pid_t>k;FILE*h=fopen(of,"a");setvbuf(h,0,_IOLBF,1<<16);
  for(int w=0;w<np;w++){pid_t p=fork();if(!p){Sim s;s.init(&o,seed*1000003ULL+w);double t0=now(),err=0;for(int i=0;i<th;i++){s.sweepup(0,s.T);s.sweepdn(0,s.T);}s.acc=s.tot=0;long b=0;double nx=0;while(1){double a[5]={0,0,0,0,0};double sq=0,ma=0;int cnt=0;for(int i=0;i<pb;i++)for(int d=0;d<2;d++){if(d==0){s.sweepup(0,s.n);}else s.sweepdn(s.n-1,s.T);
      double x[4];s.improved(x[0],x[1],x[2],x[3]);a[0]+=x[0];a[1]+=x[1];a[2]+=x[2];sq+=x[0]*x[0];ma=max(ma,fabs(x[0]));cnt++;if(d==0&&i==0){double e=s.esimple();a[3]+=s.sg*e;a[4]+=s.sg;}
      if(d==0)s.sweepup(s.n,s.T);else s.sweepdn(0,s.n-1);}
     double el=now()-t0;fprintf(h,"%d %ld %d %.10g %.10g %.10g %.10g %.10g %.6g %.6g %.1f\n",w,b++,cnt,a[1],a[0],a[2],a[4],a[3],sq/cnt,ma,el);nx=el/b;if(el+nx>sec)break;}fflush(h);_exit(0);}k.push_back(p);}
  for(auto p:k)waitpid(p,0,0);return 0;}
 if(m=="opt"){int np=atoi(v[4]),it=atoi(v[5]),sw=atoi(v[6]);double lr=atof(v[7]),mu=atof(v[8]);long seed=atol(v[9]);int sym=atoi(v[10]);int mask=atoi(v[11]);// mask bits: 1 trial bonds,2 trial fields,4 g,8 layer hop scale,16 layer bonds,32 layer fields
  double lr2=c>12?atof(v[12]):lr*0.2;symm(P.p,P.n,sym);size_t len=Acc::len(P.n),np0=P.p.size(),rec=3*len+16;auto sh=[&](size_t q){return(double*)mmap(0,q*8,PROT_READ|PROT_WRITE,MAP_SHARED|MAP_ANONYMOUS,-1,0);};double*sp=sh(np0+8),*sa=sh(rec*np);
  struct BB{pthread_barrier_t b;};BB*bb=(BB*)mmap(0,sizeof(BB),PROT_READ|PROT_WRITE,MAP_SHARED|MAP_ANONYMOUS,-1,0);pthread_barrierattr_t at;pthread_barrierattr_init(&at);pthread_barrierattr_setpshared(&at,PTHREAD_PROCESS_SHARED);pthread_barrier_init(&bb->b,&at,np+1);
  double Eref=-0.69*N;memcpy(sp,P.p.data(),8*np0);sp[np0]=Eref;vector<pid_t>kid;
  for(int w=0;w<np;w++){pid_t p=fork();if(!p){Par q=P;Ops o;Sim s;double*r=sa+rec*w;for(int t=0;t<it;t++){pthread_barrier_wait(&bb->b);memcpy(q.p.data(),sp,8*np0);o.build(q);if(!t)s.init(&o,seed*1000003ULL+w);else{s.o=&o;s.rebuild();}memset(r,0,8*rec);double er=sp[np0];int th=t?2:50;for(int i=0;i<th;i++){s.sweepup(0,s.T);s.sweepdn(0,s.T);}
      for(int i=0;i<sw;i++)for(int d=0;d<2;d++){if(!d)s.sweepup(0,s.n);else s.sweepdn(s.n-1,s.T);if(d){/* R[n-1] current, L[n] current */}double sg;double e=s.grad(er,25.,r,r+len,r+2*len,sg);double*x=r+3*len;x[0]+=sg;x[1]+=sg*e;x[2]+=1;x[3]+=(e-er)*(e-er);if(!d){for(int f=0;f<2;f++)s.up(f,s.n-1);s.sweepup(s.n,s.T);}else s.sweepdn(0,s.n-1);}
      pthread_barrier_wait(&bb->b);}_exit(0);}kid.push_back(p);}
  M m1(np0,0.),m2(np0,0.),av(np0,0.);double wa=0;double t0=now();int B=P.bl();for(int t=0;t<it;t++){pthread_barrier_wait(&bb->b);Ops o;o.build(P);pthread_barrier_wait(&bb->b);M A(len,0.),C(len,0.);double x[4]={0,0,0,0};for(int w=0;w<np;w++)for(int j=0;j<4;j++)x[j]+=sa[rec*w+3*len+j];double E=x[1]/x[0],S=x[0]/x[2],ve=0;for(int w=0;w<np;w++){double*y=sa+rec*w+3*len;double z=(x[1]-y[1])/(x[0]-y[0])-E;ve+=z*z;}ve=sqrt(ve*(np-1.)/np);
    for(int w=0;w<np;w++){double*r=sa+rec*w;for(size_t i=0;i<len;i++){double a1=r[i],a2=r[len+i],a3=r[2*len+i];A[i]+=(a1-(E-sp[np0])*a2)/x[0]-mu*(a2/x[0]-a3/x[2]);}}
    M g=chain(o,A.data());symm(g,P.n,sym);if(!(mask&16))for(int k=1;k<=P.n;k++){double q=0;for(int j=0;j<NBd;j++)q+=g[k*B+j];for(int j=0;j<NBd;j++)g[k*B+j]=(mask&8)?q/NBd:0;}
    double f=t<it*0.6?1:max(0.05,(it-t)/(it*0.4));for(size_t i=0;i<np0;i++){int k=i/B,j=i%B;bool on=k==0?(j<NBd?mask&1:(j<NBd+2*N?mask&2:0)):(j<NBd?mask&24:(j<NBd+2*N?mask&32:mask&4));if(!on)continue;m1[i]=0.9*m1[i]+0.1*g[i];m2[i]=0.99*m2[i]+0.01*g[i]*g[i];double st=f*(k&&j<NBd+2*N?lr2:lr)*(m1[i]/(1-pow(.9,t+1)))/(sqrt(m2[i]/(1-pow(.99,t+1)))+1e-3);P.p[i]-=st;if(k&&j>=NBd+2*N)P.p[i]=max(P.p[i],0.01);}
    double gb=1;(void)gb;if(t>=it*3/4){wa+=1;for(size_t i=0;i<np0;i++)av[i]+=P.p[i];}
    sp[np0]=E>-0.72*N&&E<-0.5*N?0.8*sp[np0]+0.2*E:sp[np0];memcpy(sp,P.p.data(),8*np0);double gn=0;for(auto q:g)gn+=q*q;
    if(t%5==0||t==it-1){printf("%4d E/N %.5f(%.5f) sign %.4f sd(e) %.2f |g| %.3f t %.0f\n",t,E/N,ve/N,S,sqrt(x[3]/x[2]),sqrt(gn),now()-t0);fflush(stdout);}}
  for(auto p:kid)waitpid(p,0,0);if(wa>0)for(size_t i=0;i<np0;i++)P.p[i]=av[i]/wa;wr(v[3],P);
  for(int k=1;k<=P.n;k++){double a=0,b=0;for(int j=0;j<NBd;j++)a+=P.b(k)[j]/NBd;for(int i=0;i<N;i++)b+=P.b(k)[NBd+2*N+i]/N;printf("layer %d hop %.4f g %.4f\n",k,a,b);}return 0;}
 return 1;}
E
g++ -O3 -march=native -ffast-math -o w/vpq out/src/vpq.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep -E "error" ; export OPENBLAS_NUM_THREADS=1
./w/vpq init w/t.par 2 2 2 8 2 0.5 0.4 0.4 0 && ./w/vpq gchk w/t.par
````

### TOOL RESULT  2026-12-26T08:58:13

````
E exact enumeration -0.0753851107 per site, log sign 0
   11 dE -0.0007053 fd -0.0007053 | dlogs -0.0000000 fd 0.0000000
    7 dE -0.0000000 fd -0.0000000 | dlogs 0.0000000 fd 0.0000000
   19 dE 0.1292614 fd 0.1292614 | dlogs 0.0000000 fd 0.0000000
   37 dE -0.0000000 fd 0.0000000 | dlogs 0.0000000 fd 0.0000000
    5 dE 0.0000000 fd -0.0000000 | dlogs 0.0000000 fd 0.0000000
   20 dE -0.0000000 fd -0.0000000 | dlogs -0.0000000 fd 0.0000000
   23 dE -0.0000000 fd -0.0000000 | dlogs 0.0000000 fd 0.0000000
   24 dE -0.0312026 fd -0.0312026 | dlogs 0.0000000 fd 0.0000000
   10 dE 0.0007053 fd 0.0007053 | dlogs 0.0000000 fd 0.0000000
   19 dE 0.1292614 fd 0.1292614 | dlogs 0.0000000 fd 0.0000000
   30 dE -0.0089610 fd -0.0089610 | dlogs -0.0000000 fd 0.0000000
   18 dE 0.1292614 fd 0.1292614 | dlogs -0.0000000 fd 0.0000000
    0 dE 0.0002821 fd 0.0002821 | dlogs 0.0000000 fd 0.0000000
   30 dE -0.0089610 fd -0.0089610 | dlogs -0.0000000 fd 0.0000000
   16 dE 0.1292614 fd 0.1292614 | dlogs 0.0000000 fd 0.0000000
   23 dE -0.0000000 fd -0.0000000 | dlogs 0.0000000 fd 0.0000000
    1 dE 0.0002821 fd 0.0002821 | dlogs 0.0000000 fd 0.0000000
   20 dE -0.0000000 fd -0.0000000 | dlogs -0.0000000 fd 0.0000000
   41 dE 0.4437263 fd 0.4437263 | dlogs 0.0000000 fd 0.0000000
    2 dE 0.0002821 fd 0.0002821 | dlogs 0.0000000 fd 0.0000000
   21 dE -0.0000000 fd -0.0000000 | dlogs 0.0000000 fd 0.0000000
    3 dE 0.0002821 fd 0.0002821 | dlogs 0.0000000 fd 0.0000000
   22 dE -0.0000000 fd -0.0000000 | dlogs -0.0000000 fd 0.0000000
   26 dE 0.0312026 fd 0.0312026 | dlogs -0.0000000 fd 0.0000000
worst 1.98e-09
````

### TOOL CALL Bash  2026-12-26T08:58:22

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
cat > w/pool.py <<'E'
import sys,numpy as np
for fn in sys.argv[1:]:
    a=np.loadtxt(fn,ndmin=2); w=a[:,0].astype(int); N=int(__import__('os').environ.get('NS',64))
    ws=np.unique(w); S=np.array([a[w==k][:,3:8].sum(0) for k in ws]); n=a[:,2].sum(); T=S.sum(0)
    def jk(i,j):
        e=T[i]/T[j]; L=(T[i]-S[:,i])/(T[j]-S[:,j]); B=len(ws); return e/N,np.sqrt((B-1)/B*((L-e)**2).sum())/N
    # bins as independent
    e=T[1]/T[0]; r=a[:,4]-e*a[:,3]; eb=np.sqrt((r**2).sum())/abs(T[0])/N
    e2,s2=jk(1,0); e3,s3=jk(4,3)
    print(fn,"sign %.4f E %.5f(%.5f walkers)(%.5f bins) docc %.5f simple %.5f(%.5f) bins %d kurt %.1f"%(T[0]/n,e2,s2,eb,T[2]/T[0]/N,e3,s3,len(a),(r**4).mean()/(r**2).mean()**2))
E
./w/vpq init w/t.par 2 3 2 8 1 0.6 0.4 0.2 0 && ./w/vpq gchk w/t.par | sed -n '1p;$p'; rm -f w/t.run; ./w/vpq run w/t.par 8 8 1 50 w/t.run; NS=6 python3 -I w/pool.py w/t.run
./w/vpq init w/t.par 3 2 4 8 1 1.6 0.4 0. 0 && ./w/vpq gchk w/t.par | sed -n '1p;$p'; rm -f w/t.run; ./w/vpq run w/t.par 8 8 1 50 w/t.run;  NS=6 python3 -I w/pool.py w/t.run
./w/vpq init w/a.par 8 8 28 8 5 0.5 0 0 0; ./w/vpq init w/b.par 8 8 28 8 7 0.7 0.4 0 0; for q in a b; do rm -f w/$q.run; ./w/vpq run w/$q.par 20 40 1 50 w/$q.run 50; python3 -I w/pool.py w/$q.run; tail -1 w/$q.run; done
````

### TOOL RESULT  2026-12-26T09:00:00

````
E exact enumeration -0.3518588512 per site, log sign -0.000413137
worst 1.65e-09
w/t.run sign 0.9996 E -0.35187(0.00001 walkers)(0.00001 bins) docc 0.09739 simple -0.35138(0.00017) bins 41843 kurt 3.0
E exact enumeration 2.4331347946 per site, log sign 0
worst 1.03e+01
w/t.run sign 1.0000 E 2.43345(0.00000 walkers)(0.00000 bins) docc 0.44642 simple 2.43325(0.00007) bins 32022 kurt 3.0
w/a.run sign 0.9749 E -0.62967(0.00011 walkers)(0.00010 bins) docc 0.07630 simple -0.62895(0.00086) bins 7065 kurt 3.1
19 357 100 99.93404746 -4058.714636 490.2742709 1 -32.05454044 1665.33 51.003 40.0
w/b.run sign 0.3957 E -0.65555(0.00030 walkers)(0.00033 bins) docc 0.06668 simple -0.65700(0.00377) bins 5219 kurt 2.9
8 262 100 47.32072962 -1991.214701 211.4717316 1 -42.5208444 1806.4 56.1151 40.0
````

### TOOL CALL Bash  2026-12-26T09:00:17

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
sed -i 's/for(int q=0;q<NBd;q++)b\[q\]=k?dt:1;/for(int q=0;q<NBd;q++)b[q]=k?(k==P.n?dt\/2:dt):1;/; s/\*(k==1?0.75:1)//' out/src/vpq.cpp
g++ -O3 -march=native -ffast-math -o w/vpq out/src/vpq.cpp /lib/x86_64-linux-gnu/libopenblas.so
t(){ ./w/vpq init w/t$1.par $2 $3 $4 8 $5 $6 0.3 $7 0; (./w/vpq gchk w/t$1.par | sed -n '1p;$p')>w/t$1.g & rm -f w/t$1.run; ./w/vpq run w/t$1.par 3 15 1 50 w/t$1.run; wait; cat w/t$1.g; NS=$(($2*$3)) python3 -I -c "
import sys;sys.argv=['x','w/t$1.run'];exec(open('w/pool.py').read())"; }
(t 1 3 2 4 1 0.3 0.1 > w/o1)& (t 2 2 3 2 1 0.4 0 > w/o2)& (t 3 5 1 2 2 0.6 0.3 >w/o3)& (t 4 3 2 3 1 0.4 0.5 >w/o4)&
./w/vpq init w/a.par 8 8 28 8 5 0.5 0 0 0; ./w/vpq init w/b.par 8 8 28 8 7 0.7 0.4 0 0
for q in a b; do (rm -f w/$q.run; ./w/vpq run w/$q.par 10 40 1 30 w/$q.run 50; python3 -I w/pool.py w/$q.run >w/o$q)& done; wait; cat w/o[1-4ab]
````

### TOOL RESULT  2026-12-26T09:02:17

````
[1]   Done                    ( t 1 3 2 4 1 0.3 0.1 > w/o1 )
[2]   Done                    ( t 2 2 3 2 1 0.4 0 > w/o2 )
[4]   Done                    ( t 4 3 2 3 1 0.4 0.5 > w/o4 )
Command did not complete within its 120s timeout and was moved to the background (ID: b4kre1dl1). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-8300012; directory changes made by the backgrounded command do not apply to subsequent commands.
````

## ASSISTANT  2026-12-26T09:02:20

The 5-site enumeration test (20 field bits, repeated for finite differences) is the slow part. It keeps running in the background while I read the other results.

### TOOL CALL Bash  2026-12-26T09:02:20

````
command:
cd /WORK/PC-8300012; tail -n 3 w/o1 w/o2 w/o4 w/oa w/ob; cat w/t3.g 2>/dev/null
````

### TOOL RESULT  2026-12-26T09:02:21

````
==> w/o1 <==
E exact enumeration 1.9450722543 per site, log sign 0
worst 2.08e-07
w/t1.run sign 1.0000 E 1.94506(0.00001 walkers)(0.00005 bins) docc 0.36691 simple 1.94414(0.00099) bins 22293 kurt 3.0

==> w/o2 <==
E exact enumeration -0.6868524294 per site, log sign -0.000751408
worst 1.68e-07
w/t2.run sign 0.9992 E -0.68686(0.00003 walkers)(0.00003 bins) docc 0.04288 simple -0.68663(0.00020) bins 30128 kurt 3.0

==> w/o4 <==
E exact enumeration -0.2352343282 per site, log sign 0
worst 2.02e-07
w/t4.run sign 1.0000 E -0.23517(0.00004 walkers)(0.00003 bins) docc 0.08013 simple -0.23595(0.00058) bins 26119 kurt 3.4

==> w/oa <==
w/a.run sign 0.9593 E -0.68838(0.00018 walkers)(0.00022 bins) docc 0.04802 simple -0.68919(0.00213) bins 3690 kurt 2.9

==> w/ob <==
w/b.run sign 0.3414 E -0.69646(0.00059 walkers)(0.00080 bins) docc 0.03985 simple -0.69073(0.00663) bins 2665 kurt 3.1
````

### TOOL CALL Bash  2026-12-26T09:02:27

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
./w/vpq init w/s1.par 8 8 28 8 5 0.5 0.2 0.3 1; ./w/vpq init w/s2.par 8 8 28 8 5 0.5 0.2 0.3 2; ./w/vpq init w/s3.par 8 8 28 8 5 0.5 0.2 0 3
for s in 1 2 3; do (timeout 100 ./w/vpq opt w/s$s.par w/o$s.par 6 250 8 0.02 0.3 $s $s 15 0.004 > w/opt$s.log 2>&1)& done; sleep 95; wait %1 %2 %3 2>/dev/null; for s in 1 2 3; do echo == $s; awk 'NR%6==1' w/opt$s.log | tail -9; tail -6 w/opt$s.log;  done
````

### TOOL RESULT  2026-12-26T09:04:02

````
[1]   Done                    ( timeout 100 ./w/vpq opt w/s$s.par w/o$s.par 6 250 8 0.02 0.3 $s $s 15 0.004 > w/opt$s.log 2>&1 )
[2]-  Done                    ( timeout 100 ./w/vpq opt w/s$s.par w/o$s.par 6 250 8 0.02 0.3 $s $s 15 0.004 > w/opt$s.log 2>&1 )
[3]+  Done                    ( timeout 100 ./w/vpq opt w/s$s.par w/o$s.par 6 250 8 0.02 0.3 $s $s 15 0.004 > w/opt$s.log 2>&1 )
== 1
  30 E/N -0.68907(0.00848) sign 0.9583 sd(e) 6.23 |g| 8.368 t 1
  60 E/N -0.68966(0.01803) sign 0.8958 sd(e) 7.27 |g| 14.788 t 3
  90 E/N -0.69401(0.01236) sign 0.9167 sd(e) 7.63 |g| 10.906 t 4
 120 E/N -0.68224(0.00975) sign 0.9792 sd(e) 7.83 |g| 10.420 t 5
 150 E/N -0.67720(0.01289) sign 0.9583 sd(e) 7.65 |g| 12.266 t 7
 180 E/N -0.68111(0.00588) sign 0.9167 sd(e) 6.15 |g| 9.058 t 8
 210 E/N -0.72202(0.00336) sign 0.9792 sd(e) 8.11 |g| 9.902 t 9
 240 E/N -0.70268(0.00981) sign 0.9167 sd(e) 7.56 |g| 12.547 t 11
layer 4 hop 0.0875 g 0.9907
 249 E/N -0.68363(0.00968) sign 0.9583 sd(e) 7.37 |g| 8.879 t 11
layer 1 hop 0.1365 g 0.9602
layer 2 hop 0.1902 g 0.7806
layer 3 hop 0.0734 g 0.9087
layer 4 hop 0.0875 g 0.9907
layer 5 hop 0.0506 g 0.8343
== 2
  30 E/N -0.66965(0.01891) sign 0.8542 sd(e) 9.28 |g| 19.389 t 2
  60 E/N -0.65940(0.00848) sign 0.9375 sd(e) 7.31 |g| 10.152 t 3
  90 E/N -0.67710(0.01664) sign 0.8750 sd(e) 8.75 |g| 11.379 t 4
 120 E/N -0.67703(0.01206) sign 0.9792 sd(e) 7.29 |g| 11.518 t 6
 150 E/N -0.66182(0.01104) sign 0.9792 sd(e) 7.54 |g| 5.233 t 7
 180 E/N -0.65191(0.01570) sign 0.9375 sd(e) 6.93 |g| 7.336 t 9
 210 E/N -0.68345(0.00914) sign 0.9375 sd(e) 7.52 |g| 12.649 t 10
 240 E/N -0.69161(0.01326) sign 0.9167 sd(e) 7.03 |g| 7.555 t 12
layer 4 hop 0.1032 g 0.9978
 249 E/N -0.69121(0.02320) sign 0.8750 sd(e) 8.80 |g| 13.558 t 12
layer 1 hop 0.1092 g 0.9505
layer 2 hop 0.1082 g 0.9353
layer 3 hop 0.1331 g 0.8491
layer 4 hop 0.1032 g 0.9978
layer 5 hop 0.0402 g 0.8439
== 3
  30 E/N -0.69168(0.01553) sign 0.9583 sd(e) 7.41 |g| 6.131 t 2
  60 E/N -0.68309(0.02213) sign 0.9167 sd(e) 8.24 |g| 6.314 t 3
  90 E/N -0.67082(0.01264) sign 0.9375 sd(e) 8.07 |g| 3.840 t 4
 120 E/N -0.66939(0.02165) sign 0.9167 sd(e) 11.43 |g| 25.995 t 6
 150 E/N -0.75009(0.01517) sign 0.7083 sd(e) 9.29 |g| 8.391 t 7
 180 E/N -0.66665(0.01001) sign 0.8750 sd(e) 8.00 |g| 4.063 t 9
 210 E/N -0.72104(0.01990) sign 0.8750 sd(e) 8.62 |g| 4.950 t 10
 240 E/N -0.73048(0.01430) sign 0.8750 sd(e) 8.01 |g| 7.250 t 11
layer 4 hop 0.1129 g 0.8791
 249 E/N -0.67067(0.01060) sign 0.7500 sd(e) 8.43 |g| 7.147 t 12
layer 1 hop 0.1348 g 0.8767
layer 2 hop 0.0873 g 1.0259
layer 3 hop 0.0881 g 1.0287
layer 4 hop 0.1129 g 0.8791
layer 5 hop 0.0519 g 0.9208
````

### TOOL CALL Bash  2026-12-26T09:04:09

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1; cat w/o3
cat > w/go.sh <<'E'
# go.sh IN OUT np iters sweeps lr mu seed sym mask lr2 runsec
export OPENBLAS_NUM_THREADS=1
./w/vpq opt $1 $2 $3 $4 $5 $6 $7 $8 $9 ${10} ${11} > $2.log 2>&1
rm -f $2.run; ./w/vpq run $2 $3 ${12} 77 $2.run 50; python3 -I w/pool.py $2.run > $2.res
E
for s in 1 2 3; do bash w/go.sh w/s$s.par w/p$s.par 6 200 300 0.02 0.3 $s $s 15 0.004 40 & done; sleep 100; for s in 1 2 3; do echo == $s; tail -3 w/p$s.par.log; done
````

### TOOL CALL Bash  2026-12-26T09:04:12

````
command:
cd /WORK/PC-8300012; cat > notes.md <<'E'
# Notes (PC-4354 block H11), session start 2026-12-26 08:54 UTC, stop exploring at 12:09, end 12:54
- Program out/src/vpq.cpp (modes init, opt, run, gchk). State = layers of site-dependent Gutzwiller + hopping on mean-field determinant (VPQMC / VAFQMC like).
- Gradient checked vs finite differences (exact enumeration, 2e-9). Sampler checked vs enumeration on 3 small lattices.
- Improved estimator: sample Q(s)=|w(s)|+sum_i|w(flip_i s)|. Kurtosis of bins ~3, heavy tail gone.
- Reproduces probe: Theta 1.0 flat -0.6884(2), Theta 1.4 gu .4 -0.6965(8).
- symmetries: sym 1 stripe, 2 Neel D4, 3 m=0 D4. w/ holds working files. w/go.sh = optimise then measure.
E
sleep 85; for s in 1 2 3; do echo == $s; tail -2 w/p$s.par.log; done
````

### TOOL RESULT  2026-12-26T09:05:49

````
E exact enumeration -0.5032910038 per site, log sign 0
worst 2.89e-07
w/t3.run sign 1.0000 E -0.50325(0.00008 walkers)(0.00010 bins) docc 0.04079 simple -0.50226(0.00072) bins 18686 kurt 3.0
== 1
  75 E/N -0.69234(0.00156) sign 0.9378 sd(e) 7.26 |g| 1.725 t 88
  80 E/N -0.69351(0.00253) sign 0.9372 sd(e) 7.50 |g| 2.366 t 94
  85 E/N -0.69683(0.00140) sign 0.9200 sd(e) 7.98 |g| 2.742 t 99
== 2
  70 E/N -0.69163(0.00476) sign 0.7794 sd(e) 9.97 |g| 5.110 t 85
  75 E/N -0.69036(0.00451) sign 0.7794 sd(e) 8.66 |g| 2.647 t 91
  80 E/N -0.68898(0.00302) sign 0.7789 sd(e) 8.07 |g| 2.742 t 97
== 3
  70 E/N -0.69246(0.00161) sign 0.8939 sd(e) 8.00 |g| 1.399 t 83
  75 E/N -0.69726(0.00271) sign 0.8917 sd(e) 7.73 |g| 1.102 t 89
  80 E/N -0.69644(0.00170) sign 0.8906 sd(e) 8.23 |g| 1.247 t 95
````

### TOOL RESULT  2026-12-26T09:07:14

````
== 1
 155 E/N -0.70007(0.00385) sign 0.9267 sd(e) 7.61 |g| 2.172 t 178
 160 E/N -0.69435(0.00274) sign 0.9089 sd(e) 7.63 |g| 2.361 t 184
== 2
 145 E/N -0.68814(0.00339) sign 0.8328 sd(e) 8.23 |g| 2.657 t 174
 150 E/N -0.69049(0.00483) sign 0.8033 sd(e) 8.61 |g| 2.642 t 180
== 3
 150 E/N -0.69371(0.00382) sign 0.8250 sd(e) 7.82 |g| 0.953 t 175
 155 E/N -0.69523(0.00332) sign 0.7961 sd(e) 8.27 |g| 1.283 t 181
````

## ASSISTANT  2026-12-26T09:07:18

Already encouraging: the stripe start gives about -0.694 to -0.70 at sign 0.92. The unoptimised state had -0.688 at a similar sign. I will check back in shorter steps.

### TOOL CALL Bash  2026-12-26T09:07:19

````
command:
cd /WORK/PC-8300012; sleep 55; cat w/p?.par.res; tail -5 w/p1.par.log; uptime
````

### TOOL CALL Bash  2026-12-26T09:07:20

````
command:
cd /WORK/PC-8300012; sleep 45; cat w/p?.par.res; tail -5 w/p1.par.log; python3 -I - <<'E'
import numpy as np
for s in (1,3):
    try: L=open(f'w/p{s}.par').read().split('\n')
    except Exception as e: print(e);continue
    b=np.array(L[1].split(),float); print(s,'rho\n',b[112:176].reshape(8,8)[:4].round(2),'\nm\n',b[176:240].reshape(8,8)[:4].round(2))
E
````

### TOOL RESULT  2026-12-26T09:08:14

````
cat: 'w/p?.par.res': No such file or directory
layer 1 hop 0.0959 g 1.0305
layer 2 hop 0.1144 g 0.9655
layer 3 hop 0.0976 g 0.8317
layer 4 hop 0.1023 g 0.8988
layer 5 hop 0.0523 g 0.9307
 09:08:14 up 25 days, 10:18,  4 users,  load average: 63.89, 58.59, 50.93
````

### TOOL RESULT  2026-12-26T09:08:59

````
layer 1 hop 0.0959 g 1.0305
layer 2 hop 0.1144 g 0.9655
layer 3 hop 0.0976 g 0.8317
layer 4 hop 0.1023 g 0.8988
layer 5 hop 0.0523 g 0.9307
1 rho
 [[-0.49 -0.34 -0.17 -0.02 -0.02 -0.17 -0.34 -0.49]
 [-0.37 -0.05  0.01  0.01  0.01  0.01 -0.05 -0.37]
 [-0.17  0.    0.1   0.17  0.17  0.1   0.   -0.17]
 [-0.29  0.17  0.06 -0.07 -0.07  0.06  0.17 -0.29]] 
m
 [[-0.16  0.38 -0.15  0.1   0.1  -0.15  0.38 -0.16]
 [ 0.13 -0.36  0.17 -0.01 -0.01  0.17 -0.36  0.13]
 [-0.19  0.3  -0.16  0.07  0.07 -0.16  0.3  -0.19]
 [ 0.19 -0.24  0.17 -0.03 -0.03  0.17 -0.24  0.19]]
3 rho
 [[-0.27 -0.43 -0.03 -0.38 -0.38 -0.03 -0.43 -0.27]
 [-0.43 -0.13  0.19  0.34  0.34  0.19 -0.13 -0.43]
 [-0.03  0.19  0.27  0.2   0.2   0.27  0.19 -0.03]
 [-0.38  0.34  0.2   0.05  0.05  0.2   0.34 -0.38]] 
m
 [[0. 0. 0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0. 0. 0.]]
````

### TOOL CALL Bash  2026-12-26T09:09:07

````
command:
cd /WORK/PC-8300012; cat > w/ext.py <<'E'
# ext.py IN OUT k [dt]: append k physical layers near the middle
import sys
L=open(sys.argv[1]).read().split('\n'); h=L[0].split(); n=int(h[4]); k=int(sys.argv[3]); dt=float(sys.argv[4]) if len(sys.argv)>4 else 0.1
P=[[float(x) for x in l.split()] for l in L[1:n+2]]; NB=112;N=64
for i in range(k):
    P[-1][:NB]=[x+dt/2 for x in P[-1][:NB]]; P.append([dt/2]*NB+[0.]*(2*N)+[8*dt]*N)
h[4]=str(n+k); open(sys.argv[2],'w').write(' '.join(h)+'\n'+'\n'.join(' '.join('%.9g'%x for x in p) for p in P)+'\n')
E
cat w/p?.par.res; for s in 1 3; do python3 -I w/ext.py w/p$s.par w/q$s.par 2; done
export OPENBLAS_NUM_THREADS=1
(bash w/go.sh w/q1.par w/r1.par 7 150 300 0.01 0.3 11 1 15 0.003 40 &) ; (bash w/go.sh w/q3.par w/r3.par 5 150 300 0.01 0.3 13 3 15 0.003 40 &); (bash w/go.sh w/p1.par w/r1f.par 7 150 300 0.01 0.3 12 1 63 0.003 40 &)
(rm -f w/q1.run; ./w/vpq run w/q1.par 1 50 5 50 w/q1.run 50; python3 -I w/pool.py w/q1.run) & sleep 58; wait %1; tail -n1 w/r1.par.log w/r3.par.log w/r1f.par.log; cat w/p?.par.res
````

### TOOL RESULT  2026-12-26T09:10:05

````
/WORK/PC-8300012/w/pool.py:6: RuntimeWarning: invalid value encountered in divide
  e=T[i]/T[j]; L=(T[i]-S[:,i])/(T[j]-S[:,j]); B=len(ws); return e/N,np.sqrt((B-1)/B*((L-e)**2).sum())/N
w/q1.run sign 0.6025 E -0.69749(nan walkers)(0.00116 bins) docc 0.04225 simple -0.71312(nan) bins 329 kurt 2.8
[1]+  Done                    ( rm -f w/q1.run; ./w/vpq run w/q1.par 1 50 5 50 w/q1.run 50; python3 -I w/pool.py w/q1.run )
/bin/bash: line 25: wait: %1: no such job
==> w/r1.par.log <==
  35 E/N -0.70550(0.00250) sign 0.6276 sd(e) 8.21 |g| 4.629 t 57

==> w/r3.par.log <==
  35 E/N -0.68891(0.00569) sign 0.4107 sd(e) 12.22 |g| 20.442 t 56

==> w/r1f.par.log <==
  50 E/N -0.69558(0.00265) sign 0.8514 sd(e) 7.91 |g| 4.929 t 58
````

### TOOL CALL Bash  2026-12-26T09:10:09

````
command:
cd /WORK/PC-8300012; ls -la w/p1* w/p3*; python3 -I w/pool.py w/p1.par.run w/p2.par.run w/p3.par.run; sleep 40; tail -qn1 w/r1.par.log w/r3.par.log w/r1f.par.log
````

### TOOL RESULT  2026-12-26T09:10:49

````
-rw-rw-r-- 1 user user 15045 Dec 26 09:07 w/p1.par
-rw-rw-r-- 1 user user  2826 Dec 26 09:07 w/p1.par.log
-rw-rw-r-- 1 user user     0 Dec 26 09:08 w/p1.par.res
-rw-rw-r-- 1 user user 14208 Dec 26 09:08 w/p3.par
-rw-rw-r-- 1 user user  2829 Dec 26 09:08 w/p3.par.log
-rw-rw-r-- 1 user user     0 Dec 26 09:08 w/p3.par.res
Traceback (most recent call last):
  File "/WORK/PC-8300012/w/pool.py", line 3, in <module>
    a=np.loadtxt(fn,ndmin=2); w=a[:,0].astype(int); N=int(__import__('os').environ.get('NS',64))
      ^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 1397, in loadtxt
    arr = _read(fname, dtype=dtype, comment=comment, delimiter=delimiter,
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 1024, in _read
    fh = np.lib._datasource.open(fname, 'rt', encoding=encoding)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_datasource.py", line 192, in open
    return ds.open(path, mode, encoding=encoding, newline=newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_datasource.py", line 529, in open
    raise FileNotFoundError(f"{path} not found.")
FileNotFoundError: w/p1.par.run not found.
  60 E/N -0.69954(0.00469) sign 0.6319 sd(e) 8.27 |g| 4.394 t 96
  60 E/N -0.68634(0.00386) sign 0.4480 sd(e) 8.45 |g| 3.195 t 96
  85 E/N -0.69644(0.00300) sign 0.8705 sd(e) 7.75 |g| 3.884 t 98
````

### TOOL CALL Bash  2026-12-26T09:10:56

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
cat > w/go2.sh <<'E'
export OPENBLAS_NUM_THREADS=1
./w/vpq opt $1 $2 $3 $4 $5 $6 $7 $8 $9 ${10} ${11} > $2.log 2>&1
rm -f $2.run; ./w/vpq run $2 $3 ${12} 77 50 $2.run 50; python3 -I w/pool.py $2.run > $2.res
E
for q in p1 p3; do (./w/vpq run w/$q.par 5 45 77 50 w/$q.par.run 50; python3 -I w/pool.py w/$q.par.run)& done; sleep 50; wait %1 %2; tail -qn1 w/r1.par.log w/r3.par.log w/r1f.par.log
````

### TOOL RESULT  2026-12-26T09:11:46

````
w/p3.par.run sign 0.8103 E -0.69589(0.00030 walkers)(0.00039 bins) docc 0.03988 simple -0.70445(0.00186) bins 2043 kurt 3.4
w/p1.par.run sign 0.9178 E -0.69586(0.00050 walkers)(0.00034 bins) docc 0.03973 simple -0.69610(0.00373) bins 2008 kurt 3.1
[1]-  Done                    ( ./w/vpq run w/$q.par 5 45 77 50 w/$q.par.run 50; python3 -I w/pool.py w/$q.par.run )
[2]+  Done                    ( ./w/vpq run w/$q.par 5 45 77 50 w/$q.par.run 50; python3 -I w/pool.py w/$q.par.run )
/bin/bash: line 13: wait: %1: no such job
/bin/bash: line 13: wait: %2: no such job
  95 E/N -0.69092(0.00299) sign 0.6319 sd(e) 8.67 |g| 4.927 t 152
  95 E/N -0.65317(0.00672) sign 0.1907 sd(e) 10.30 |g| 19.955 t 153
 135 E/N -0.69835(0.00209) sign 0.8624 sd(e) 7.71 |g| 3.807 t 156
````

### TOOL CALL Bash  2026-12-26T09:11:59

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1; ls -la 50 && rm -f 50
python3 -I w/ext.py w/r1f.par w/x1.par 2; ls w/r1.par w/r1f.par w/r3.par
for q in r1 r1f; do (rm -f w/$q.par.run; ./w/vpq run w/$q.par 7 45 77 50 w/$q.par.run 50; python3 -I w/pool.py w/$q.par.run)& done; (rm -f w/x1.run;./w/vpq run w/x1.par 6 45 77 50 w/x1.run 50; python3 -I w/pool.py w/x1.run)& sleep 52; tail -6 w/r1f.par.log; tail -7 w/r1.par.log
````

### TOOL RESULT  2026-12-26T09:12:51

````
-rw-rw-r-- 1 user user 137709 Dec 26 09:08 50
Traceback (most recent call last):
  File "/WORK/PC-8300012/w/ext.py", line 3, in <module>
    L=open(sys.argv[1]).read().split('\n'); h=L[0].split(); n=int(h[4]); k=int(sys.argv[3]); dt=float(sys.argv[4]) if len(sys.argv)>4 else 0.1
      ^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'w/r1f.par'
ls: cannot access 'w/r1.par': No such file or directory
ls: cannot access 'w/r1f.par': No such file or directory
ls: cannot access 'w/r3.par': No such file or directory
bad file
bad file
bad file
Traceback (most recent call last):
  File "/WORK/PC-8300012/w/pool.py", line 3, in <module>
    a=np.loadtxt(fn,ndmin=2); w=a[:,0].astype(int); N=int(__import__('os').environ.get('NS',64))
      ^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 1397, in loadtxt
    arr = _read(fname, dtype=dtype, comment=comment, delimiter=delimiter,
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 1024, in _read
    fh = np.lib._datasource.open(fname, 'rt', encoding=encoding)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_datasource.py", line 192, in open
    return ds.open(path, mode, encoding=encoding, newline=newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_datasource.py", line 529, in open
    raise FileNotFoundError(f"{path} not found.")
FileNotFoundError: w/x1.run not found.
Traceback (most recent call last):
  File "/WORK/PC-8300012/w/pool.py", line 3, in <module>
    a=np.loadtxt(fn,ndmin=2); w=a[:,0].astype(int); N=int(__import__('os').environ.get('NS',64))
      ^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 1397, in loadtxt
    arr = _read(fname, dtype=dtype, comment=comment, delimiter=delimiter,
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 1024, in _read
    fh = np.lib._datasource.open(fname, 'rt', encoding=encoding)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_datasource.py", line 192, in open
    return ds.open(path, mode, encoding=encoding, newline=newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_datasource.py", line 529, in open
    raise FileNotFoundError(f"{path} not found.")
FileNotFoundError: w/r1.par.run not found.
Traceback (most recent call last):
  File "/WORK/PC-8300012/w/pool.py", line 3, in <module>
    a=np.loadtxt(fn,ndmin=2); w=a[:,0].astype(int); N=int(__import__('os').environ.get('NS',64))
      ^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 1397, in loadtxt
    arr = _read(fname, dtype=dtype, comment=comment, delimiter=delimiter,
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 1024, in _read
    fh = np.lib._datasource.open(fname, 'rt', encoding=encoding)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_datasource.py", line 192, in open
    return ds.open(path, mode, encoding=encoding, newline=newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_datasource.py", line 529, in open
    raise FileNotFoundError(f"{path} not found
[... 1114 more characters cut ...]
````

## ASSISTANT  2026-12-26T09:12:54

Those files simply did not exist yet, because the optimisations were still running. They are finishing now, with the longer state hovering near -0.70 at sign 0.64. I will measure them properly.

### TOOL CALL Bash  2026-12-26T09:12:56

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
for i in 1 2 3; do [ -s w/r1.par ] || sleep 8; done; ls -la w/r1*.par; python3 -I w/ext.py w/r1f.par w/x1.par 2
m(){ rm -f $1.run; ./w/vpq run $1 $2 $3 77 50 $1.run 50; python3 -I w/pool.py $1.run; }
m w/r1.par 7 40 & m w/r1f.par 6 40 & m w/x1.par 7 40 & sleep 46; date -u
````

### TOOL RESULT  2026-12-26T09:13:58

````
-rw-rw-r-- 1 user user 20139 Dec 26 09:13 w/r1.par
-rw-rw-r-- 1 user user 22395 Dec 26 09:12 w/r1f.par
w/r1f.par.run sign 0.8614 E -0.69734(0.00029 walkers)(0.00034 bins) docc 0.03884 simple -0.69309(0.00310) bins 2275 kurt 3.0
w/r1.par.run sign 0.6419 E -0.69751(0.00022 walkers)(0.00051 bins) docc 0.03934 simple -0.68952(0.00313) bins 1812 kurt 2.9
w/x1.par.run sign 0.5251 E -0.69834(0.00081 walkers)(0.00059 bins) docc 0.04174 simple -0.69746(0.00433) bins 1852 kurt 2.9
[1]   Done                    m w/r1.par 7 40
[2]-  Done                    m w/r1f.par 6 40
[3]+  Done                    m w/x1.par 7 40
Sat Dec 26 09:13:58 UTC 2026
````

### TOOL CALL Bash  2026-12-26T09:14:12

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
python3 -I w/ext.py w/r1f.par w/x2.par 4
nohup setsid bash w/go2.sh w/x1.par w/A.par 10 260 250 0.01 0.15 21 1 63 0.003 60 >/dev/null 2>&1 &
nohup setsid bash w/go2.sh w/x2.par w/B.par 10 200 250 0.01 0.15 22 1 63 0.003 60 >/dev/null 2>&1 &
cat >> notes.md <<'E'
- 09:14 UTC results (E per site, sign): stripe start, 5 layers Theta 1.0: trial fields + g + hop scale only (mask 15) -0.6959(3) s .92 (w/p1.par). D4 m=0: -0.6959(4) s .81 (p3).
  All layer bonds and fields free (mask 63): -0.6973(3) s .86 (r1f). Mask 15 with 7 layers: -0.6975(4) s .64 (r1). r1f + 2 physical layers unoptimised: -0.6983(7) s .53 (x1).
- Running A = x1 optimised (7 layers), B = r1f + 4 layers optimised (9 layers).
E
sleep 50; tail -qn1 w/A.par.log w/B.par.log
````

### TOOL RESULT  2026-12-26T09:15:02

````
[2]+  Done                    nohup setsid bash w/go2.sh w/x2.par w/B.par 10 200 250 0.01 0.15 22 1 63 0.003 60 > /dev/null 2>&1
[1]+  Done                    nohup setsid bash w/go2.sh w/x1.par w/A.par 10 260 250 0.01 0.15 21 1 63 0.003 60 > /dev/null 2>&1
  35 E/N -0.69135(0.00452) sign 0.5352 sd(e) 8.27 |g| 7.825 t 48
  30 E/N -0.67881(0.01823) sign 0.2196 sd(e) 12.24 |g| 38.482 t 50
````

### TOOL CALL Bash  2026-12-26T09:15:34

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
python3 -I - <<'E'
f='out/src/vpq.cpp';s=open(f).read()
s=s.replace("num=sg*(e0+U*d0);den=sg;dnum=sg*d0;ab=1;","double tr=0;for(int j=0;j<N;j++)for(int i=0;i<N;i++)tr+=Gm[0][i+j*N]*Gm[1][j+i*N];\n  num=sg*(e0+U*d0);den=sg;dnum=(N+1)*sg*(Ne-tr);ab=1;")
s=s.replace("den+=sg*p;dnum+=sg*dd1;","den+=sg*p;")
s=s.replace("returns sums/Q","returns sums/Q. dnum: total spin S^2 = Ne - tr(G_d G_u) (valid for Sz=0)")
s=s.replace("b[NBd+N+i]+=(sym==3?0:w*sm[t])","b[NBd+N+i]+=(sym>=3?0:w*sm[t])").replace("sym>=2?8:4","(sym==2||sym==3)?8:4")
s=s.replace("3 D4 with m=0","3 D4 with m=0, 4 D2 with m=0")
open(f,'w').write(s)
p=open('w/pool.py').read().replace("docc %.5f","S2 %.3f").replace("T[2]/T[0]/N","T[2]/T[0]");p=p.replace("import sys,numpy as np","import sys,numpy as np\nnp.seterr(all='ignore')");open('w/pool.py','w').write(p)
E
g++ -O3 -march=native -ffast-math -o w/vpq2 out/src/vpq.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep error; sed 's/vpq /vpq2 /g' w/go2.sh > w/go3.sh
m(){ rm -f $1.t; ./w/vpq2 run $1 $2 $3 78 50 $1.t 50; python3 -I w/pool.py $1.t; }
python3 -I - <<'E'
# D2 m=0 start: average of stripe charge pattern without spin fields
L=open('w/r1f.par').read().split('\n');n=int(L[0].split()[4]);o=[L[0]]
for l in L[1:n+2]:
    x=l.split();x[176:240]=['0']*64;o.append(' '.join(x))
open('w/m4.par','w').write('\n'.join(o)+'\n')
E
nohup setsid bash w/go3.sh w/p3.par w/C.par 5 130 250 0.01 0.15 23 3 63 0.003 40 >/dev/null 2>&1 &
m w/r1f.par 2 35 & m w/x1.par 2 35 & m w/p3.par 1 35 & sleep 40;  tail -qn1 w/A.par.log w/B.par.log w/C.par.log
````

### TOOL RESULT  2026-12-26T09:16:17

````
w/x1.par.t sign 0.5250 E -0.69816(0.00160 walkers)(0.00117 bins) S2 3.664 simple -0.69186(0.01733) bins 449 kurt 3.3
w/p3.par.t sign 0.8078 E -0.69766(nan walkers)(0.00102 bins) S2 5.769 simple -0.70171(nan) bins 326 kurt 2.7
w/r1f.par.t sign 0.8553 E -0.69617(0.00041 walkers)(0.00062 bins) S2 2.710 simple -0.70857(0.00714) bins 654 kurt 3.1
[1]   Done                    nohup setsid bash w/go3.sh w/p3.par w/C.par 5 130 250 0.01 0.15 23 3 63 0.003 40 > /dev/null 2>&1
[2]   Done                    m w/r1f.par 2 35
[3]-  Done                    m w/x1.par 2 35
[4]+  Done                    m w/p3.par 1 35
  90 E/N -0.69796(0.00348) sign 0.4900 sd(e) 8.26 |g| 8.782 t 123
  75 E/N -0.67610(0.01437) sign 0.2024 sd(e) 10.86 |g| 34.640 t 122
  40 E/N -0.69993(0.00327) sign 0.7936 sd(e) 8.15 |g| 3.184 t 39
````

### TOOL CALL Bash  2026-12-26T09:16:29

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
cat > w/s2.py <<'E'
import sys,numpy as np
for fn in sys.argv[1:]:
    a=np.loadtxt(fn,ndmin=2);d=a[:,3].sum();e=a[:,5].sum()/d;r=a[:,5]-e*a[:,3];print(fn,"S2 %.3f +- %.3f kurt %.1f"%(e,np.sqrt((r**2).sum())/abs(d),(r**4).mean()/(r**2).mean()**2))
E
python3 -I w/s2.py w/x1.par.t w/p3.par.t w/r1f.par.t
./w/vpq2 init w/u1.par 3 2 3 8 2 0.6 0 0 3; ./w/vpq2 init w/u2.par 2 3 2 8 2 0.6 0 0.5 0; for q in u1 u2; do (rm -f w/$q.t; ./w/vpq2 run w/$q.par 2 12 3 50 w/$q.t 50; python3 -I w/s2.py w/$q.t)& done; sleep 14; tail -qn1 w/A.par.log w/B.par.log w/C.par.log
````

### TOOL RESULT  2026-12-26T09:16:43

````
w/x1.par.t S2 3.664 +- 4.820 kurt 154.2
w/p3.par.t S2 5.769 +- 3.184 kurt 65.7
w/r1f.par.t S2 2.710 +- 0.980 kurt 33.2
/bin/bash: line 15: 1318868 Segmentation fault      (core dumped) ./w/vpq2 init w/u1.par 3 2 3 8 2 0.6 0 0 3
bad file
Traceback (most recent call last):
  File "/WORK/PC-8300012/w/s2.py", line 3, in <module>
    a=np.loadtxt(fn,ndmin=2);d=a[:,3].sum();e=a[:,5].sum()/d;r=a[:,5]-e*a[:,3];print(fn,"S2 %.3f +- %.3f kurt %.1f"%(e,np.sqrt((r**2).sum())/abs(d),(r**4).mean()/(r**2).mean()**2))
      ^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 1397, in loadtxt
    arr = _read(fname, dtype=dtype, comment=comment, delimiter=delimiter,
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_npyio_impl.py", line 1024, in _read
    fh = np.lib._datasource.open(fname, 'rt', encoding=encoding)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_datasource.py", line 192, in open
    return ds.open(path, mode, encoding=encoding, newline=newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_datasource.py", line 529, in open
    raise FileNotFoundError(f"{path} not found.")
FileNotFoundError: w/u1.t not found.
w/u2.t S2 0.112 +- 0.003 kurt 22.9
[1]-  Exit 1                  ( rm -f w/$q.t; ./w/vpq2 run w/$q.par 2 12 3 50 w/$q.t 50; python3 -I w/s2.py w/$q.t )
[2]+  Done                    ( rm -f w/$q.t; ./w/vpq2 run w/$q.par 2 12 3 50 w/$q.t 50; python3 -I w/s2.py w/$q.t )
 110 E/N -0.69062(0.00352) sign 0.5264 sd(e) 9.86 |g| 11.833 t 150
  90 E/N -0.71328(0.01638) sign 0.1852 sd(e) 9.60 |g| 33.284 t 146
  65 E/N -0.69644(0.00504) sign 0.7576 sd(e) 8.59 |g| 4.383 t 63
````

### TOOL CALL Bash  2026-12-26T09:16:54

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
python3 -I - <<'E'
f='out/src/vpq.cpp';s=open(f).read()
s=s.replace("dnum=(N+1)*sg*(Ne-tr);ab=1;","dnum=sg*(Ne-tr);ab=1;static M GC[2];for(int f=0;f<2;f++){GC[f].resize(N*N);mm('N','N',N,N,N,Gm[1-f].data(),N,C[f].data(),N,GC[f].data());}")
s=s.replace("k0=0,k1=0,du=0,dd=0,dud=0;","k0=0,k1=0,du=0,dd=0,dud=0,h0=0,h1=0,z0=0,z1=0;const double*g0=&GC[0][i*N],*g1=&GC[1][i*N];")
s=s.replace("k0+=r0*kc0[m];","h0+=r0*g0[m];h1+=r1*g1[m];z0+=r0*c1[m];z1+=r1*c0[m];k0+=r0*kc0[m];")
s=s.replace("den+=sg*p;","den+=sg*p;dnum+=sg*(p*(Ne-tr)-x0*h0-x1*h1-x01*z0*z1);")
s=s.replace("int sym=atoi(v[11]);lattice();","int sym=atoi(v[11]);lattice();if((sym==2||sym==3)&&Lx!=Ly){puts(\"square lattice needed\");return 1;}")
open(f,'w').write(s)
E
g++ -O3 -march=native -ffast-math -o w/vpq3 out/src/vpq.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep error
./w/vpq3 init w/u1.par 3 3 3 8 2 0.6 0 0 3; 
m(){ rm -f $1.t; ./w/vpq3 run $1 $2 $3 78 50 $1.t 50; python3 -I w/s2.py $1.t; }
m w/u1.par 1 10 & m w/u2.par 1 10 & m w/r1f.par 1 40 & m w/x1.par 1 40 & m w/p3.par 1 40 & sleep 44; tail -qn1 w/A.par.log w/B.par.log w/C.par.log
````

### TOOL RESULT  2026-12-26T09:17:41

````
w/u2.par.t S2 0.105 +- 0.003 kurt 7.8
w/u1.par.t S2 0.001 +- 0.005 kurt 18.7
w/p3.par.t S2 3.585 +- 2.577 kurt 53.6
w/x1.par.t S2 10.701 +- 8.731 kurt 162.5
w/r1f.par.t S2 3.404 +- 1.560 kurt 57.6
[1]   Done                    m w/u1.par 1 10
[2]   Done                    m w/u2.par 1 10
[3]   Done                    m w/r1f.par 1 40
[4]-  Done                    m w/x1.par 1 40
[5]+  Done                    m w/p3.par 1 40
 150 E/N -0.69780(0.00273) sign 0.5572 sd(e) 8.41 |g| 8.525 t 205
 125 E/N -0.71835(0.01378) sign 0.1468 sd(e) 9.07 |g| 36.038 t 202
 125 E/N -0.69694(0.00301) sign 0.7696 sd(e) 7.61 |g| 3.211 t 121
````

## ASSISTANT  2026-12-26T09:17:46

S² is now correct on the small lattices (0.001(5) for an exact singlet). On 8x8 it is inherently too noisy to be useful, so I am dropping it as a guide and going by energy directly.

### TOOL CALL Bash  2026-12-26T09:17:48

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
cat >> notes.md <<'E'
- S^2 = Ne - tr(Gu Gd) estimator verified on small lattices, too noisy on 8x8 (error 1.5 to 9). Dropped.
- C = p3 (D4, m = 0, exact singlet) with all bonds and charge fields free, 5 layers. go3.sh/vpq2 same as go2.sh.
E
python3 -I w/ext.py w/p3.par w/y1.par 2
m(){ rm -f $1.t; ./w/vpq3 run $1 $2 $3 78 50 $1.t 50; python3 -I w/pool.py $1.t; }
m w/y1.par 4 45 & sleep 50; cat w/C.par.res; tail -qn1 w/A.par.log w/B.par.log w/C.par.log
````

### TOOL RESULT  2026-12-26T09:18:38

````
w/y1.par.t sign 0.3851 E -0.69900(0.00053 walkers)(0.00105 bins) S2 -16.287 simple -0.70181(0.00510) bins 1155 kurt 3.1
[1]+  Done                    m w/y1.par 4 45
w/C.par.run sign 0.7532 E -0.69663(0.00044 walkers)(0.00042 bins) S2 -1.793 simple -0.70102(0.00112) bins 1881 kurt 3.0
 195 E/N -0.69117(0.00333) sign 0.4556 sd(e) 8.44 |g| 9.344 t 265
 165 E/N -0.70270(0.01182) sign 0.1576 sd(e) 9.87 |g| 40.175 t 266
layer 5 hop 0.0549 g 1.0482
````

### TOOL CALL Bash  2026-12-26T09:18:53

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
rm -f w/ac.t; ./w/vpq3 run w/r1f.par 4 30 78 50 w/ac.t 1; python3 -I - <<'E'
import numpy as np
a=np.loadtxt('w/ac.t');e=a[:,4].sum()/a[:,3].sum();print(e/64,len(a))
C={}
for w in range(4):
    r=(a[:,4]-e*a[:,3])[a[:,0]==w]/2; p=(a[:,7]-e*a[:,6])[a[:,0]==w]
    print('improved var(2avg) %.1f plain var %.1f'%(r.var(),p.var()),'lags imp',[round(float((r[k:]*r[:-k]).mean()/r.var()),3) for k in (1,2,3,5,10)],'plain',[round(float((p[k:]*p[:-k]).mean()/p.var()),3) for k in (1,2,3,5)])
E
tail -qn1 w/A.par.log w/B.par.log
````

### TOOL RESULT  2026-12-26T09:19:23

````
-0.6966194452794288 52636
improved var(2avg) 31.1 plain var 61.1 lags imp [0.148, 0.028, -0.014, 0.004, -0.009] plain [0.044, 0.018, -0.001, 0.004]
improved var(2avg) 30.9 plain var 69.8 lags imp [0.136, 0.011, 0.009, 0.002, 0.009] plain [0.025, 0.001, -0.001, 0.0]
improved var(2avg) 31.2 plain var 60.4 lags imp [0.158, 0.024, -0.012, -0.002, -0.005] plain [0.033, 0.013, 0.005, -0.007]
improved var(2avg) 30.7 plain var 61.3 lags imp [0.147, 0.017, -0.003, -0.002, 0.011] plain [0.026, 0.011, -0.006, -0.002]
 225 E/N -0.70228(0.00448) sign 0.4924 sd(e) 8.75 |g| 8.281 t 305
 190 E/N -0.68234(0.01359) sign 0.1324 sd(e) 9.45 |g| 45.350 t 305
````

### TOOL CALL Bash  2026-12-26T09:19:38

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
python3 -I - <<'E'
f='out/src/vpq.cpp';s=open(f).read()
a=s.index("double x[4];s.improved(x[0]");b=s.index("if(d==0)s.sweepup(s.n,s.T);else s.sweepdn(0,s.n-1);}")
s=s[:a]+"""auto ms=[&](){double x[4];s.improved(x[0],x[1],x[2],x[3]);a[0]+=x[0];a[1]+=x[1];a[2]+=x[2];sq+=x[0]*x[0];ma=max(ma,fabs(x[0]));cnt++;};ms();if(d==0&&i==0){double e=s.esimple();a[3]+=s.sg*e;a[4]+=s.sg;}
      for(int j=0;j<2*KL;j++){if((j+d)%2==0){s.sweepup(s.n,s.n+QL);s.sweepdn(s.n-1,s.n+QL);}else{s.sweepdn(s.n-1-QL,s.n-1);s.sweepup(s.n-1-QL,s.n);}ms();}
      """+s[b:]
s=s.replace("Ops o;o.build(P);vector<pid_t>k;","int KL=c>9?atoi(v[9]):0,QL=c>10?atoi(v[10]):1;Ops o;o.build(P);vector<pid_t>k;")
open(f,'w').write(s)
E
g++ -O3 -march=native -ffast-math -o w/vpq4 out/src/vpq.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep error
i=0; for c in "0 1" "1 1" "2 1" "1 2" "2 2" "4 1"; do i=$((i+1)); (rm -f w/k$i.t; ./w/vpq4 run w/r1f.par 1 45 78 50 w/k$i.t 20 $c; echo "$c $(python3 -I w/pool.py w/k$i.t) n=$(awk '{s+=$3}END{print s}' w/k$i.t)" )& done; sleep 49;tail -qn1 w/A.par.log w/B.par.log;  cat w/A.par.res
````

### TOOL RESULT  2026-12-26T09:20:30

````
Exit code 1
2 1 w/k3.t sign 0.8612 E -0.69546(nan walkers)(0.00087 bins) S2 3.920 simple -0.67786(nan) bins 390 kurt 3.0 n=78000
1 2 w/k4.t sign 0.8629 E -0.69738(nan walkers)(0.00074 bins) S2 4.240 simple -0.70299(nan) bins 476 kurt 3.1 n=57120
4 1 w/k6.t sign 0.8567 E -0.69862(nan walkers)(0.00101 bins) S2 2.885 simple -0.69639(nan) bins 244 kurt 3.0 n=87840
0 1 w/k1.t sign 0.8563 E -0.69602(nan walkers)(0.00081 bins) S2 3.594 simple -0.70157(nan) bins 1040 kurt 2.7 n=41600
1 1 w/k2.t sign 0.8640 E -0.69811(nan walkers)(0.00081 bins) S2 2.934 simple -0.69686(nan) bins 555 kurt 2.8 n=66600
2 2 w/k5.t sign 0.8582 E -0.69743(nan walkers)(0.00087 bins) S2 1.078 simple -0.69762(nan) bins 310 kurt 3.2 n=62000
[1]   Done                    ( rm -f w/k$i.t; ./w/vpq4 run w/r1f.par 1 45 78 50 w/k$i.t 20 $c; echo "$c $(python3 -I w/pool.py w/k$i.t) n=$(awk '{s+=$3}END{print s}' w/k$i.t)" )
[2]   Done                    ( rm -f w/k$i.t; ./w/vpq4 run w/r1f.par 1 45 78 50 w/k$i.t 20 $c; echo "$c $(python3 -I w/pool.py w/k$i.t) n=$(awk '{s+=$3}END{print s}' w/k$i.t)" )
[3]   Done                    ( rm -f w/k$i.t; ./w/vpq4 run w/r1f.par 1 45 78 50 w/k$i.t 20 $c; echo "$c $(python3 -I w/pool.py w/k$i.t) n=$(awk '{s+=$3}END{print s}' w/k$i.t)" )
[4]   Done                    ( rm -f w/k$i.t; ./w/vpq4 run w/r1f.par 1 45 78 50 w/k$i.t 20 $c; echo "$c $(python3 -I w/pool.py w/k$i.t) n=$(awk '{s+=$3}END{print s}' w/k$i.t)" )
[5]-  Done                    ( rm -f w/k$i.t; ./w/vpq4 run w/r1f.par 1 45 78 50 w/k$i.t 20 $c; echo "$c $(python3 -I w/pool.py w/k$i.t) n=$(awk '{s+=$3}END{print s}' w/k$i.t)" )
[6]+  Done                    ( rm -f w/k$i.t; ./w/vpq4 run w/r1f.par 1 45 78 50 w/k$i.t 20 $c; echo "$c $(python3 -I w/pool.py w/k$i.t) n=$(awk '{s+=$3}END{print s}' w/k$i.t)" )
layer 7 hop 0.0462 g 0.7541
layer 9 hop 0.0400 g 0.7753
cat: w/A.par.res: No such file or directory
````

## ASSISTANT  2026-12-26T09:20:34

No gain: extra local sweeps cost as much as they save, so I keep the simple schedule. The two longer optimisations have just finished, so I am reading their fresh-sample energies.

### TOOL CALL Bash  2026-12-26T09:20:34

````
command:
cd /WORK/PC-8300012; for i in 1 2 3 4 5; do [ -s w/A.par.res -a -s w/B.par.res ] || sleep 10; done; cat w/A.par.res w/B.par.res; grep layer w/A.par.log; grep layer w/B.par.log; date -u
````

### TOOL RESULT  2026-12-26T09:21:04

````
w/A.par.run sign 0.4959 E -0.69601(0.00046 walkers)(0.00046 bins) S2 2.451 simple -0.70126(0.00431) bins 4021 kurt 2.9
w/B.par.run sign 0.1266 E -0.69151(0.00200 walkers)(0.00203 bins) S2 2.430 simple -0.68745(0.01930) bins 3142 kurt 3.0
layer 1 hop 0.0577 g 1.1424
layer 2 hop 0.0780 g 1.0491
layer 3 hop 0.0745 g 0.8405
layer 4 hop 0.0763 g 0.9343
layer 5 hop 0.0849 g 1.0167
layer 6 hop 0.0954 g 0.7036
layer 7 hop 0.0462 g 0.7541
layer 1 hop 0.0643 g 1.1193
layer 2 hop 0.0854 g 1.0273
layer 3 hop 0.0695 g 0.8955
layer 4 hop 0.0820 g 0.9611
layer 5 hop 0.0913 g 0.9413
layer 6 hop 0.0911 g 0.7983
layer 7 hop 0.1000 g 0.8014
layer 8 hop 0.0963 g 0.7534
layer 9 hop 0.0400 g 0.7753
Sat Dec 26 09:21:04 UTC 2026
````

### TOOL CALL Bash  2026-12-26T09:21:31

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
python3 -I - <<'E'
f='out/src/vpq.cpp';s=open(f).read()
a=s.index("m1[i]=0.9*m1[i]+0.1*g[i];");b=s.index("P.p[i]-=st;")
s=s[:a]+"""m1[i]=0.8*m1[i]+0.2*g[i];m2[i]=0.95*m2[i]+0.05*g[i]*g[i];double q=m2[i]/(1-pow(.95,t+1))*x[2],st=t<3?0:f*lr*(m1[i]/(1-pow(.8,t+1)))/(q+lr2);st=max(-0.03,min(0.03,st));"""+s[b:]
s=s.replace("(Adam on E - mu*log<sign>)","lr2  (E - mu*log<sign>, momentum steps lr*g/(q+lr2), q = noise variance of g per sample)")
open(f,'w').write(s)
E
g++ -O3 -march=native -ffast-math -o w/vpq5 out/src/vpq.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep error; sed 's/vpq2 /vpq5 /g' w/go3.sh > w/go5.sh
cat >> notes.md <<'E'
- 09:21 A (7 layers) ended -0.6960(5), B -0.6915(20): WORSE than their starts. Adam noise floor = lr*sigma/4 per parameter. Fixed: steps lr*g/(q+lr2), q = per sample noise variance (vpq5, go5.sh), floor lr/(4 Nsamp) per parameter.
- Extra local sweeps at the middle: no gain. Lag-1 autocorrelation of half-sweep measurements 0.15.
E
nohup setsid bash w/go5.sh w/r1f.par w/D.par 10 150 300 3 0.15 31 1 63 30 40 >/dev/null 2>&1 &
cd /WORK/PC-8300012; python3 -I w/ext.py w/r1f.par w/x3.par 1; nohup setsid bash w/go5.sh w/x3.par w/E.par 10 150 300 3 0.15 32 1 63 30 40 >/dev/null 2>&1 &
sleep 50; cd /WORK/PC-8300012; tail -qn2 w/D.par.log w/E.par.log
````

### TOOL RESULT  2026-12-26T09:22:25

````
[1]+  Done                    nohup setsid bash w/go5.sh w/r1f.par w/D.par 10 150 300 3 0.15 31 1 63 30 40 > /dev/null 2>&1
[1]+  Done                    nohup setsid bash w/go5.sh w/x3.par w/E.par 10 150 300 3 0.15 32 1 63 30 40 > /dev/null 2>&1
  30 E/N -0.69519(0.00185) sign 0.8693 sd(e) 7.58 |g| 2.901 t 39
  35 E/N -0.69834(0.00225) sign 0.8750 sd(e) 7.87 |g| 3.370 t 46
  25 E/N -0.69814(0.00343) sign 0.6987 sd(e) 8.28 |g| 4.822 t 39
  30 E/N -0.69994(0.00260) sign 0.6923 sd(e) 8.07 |g| 4.591 t 47
````

### TOOL CALL Bash  2026-12-26T09:22:55

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
python3 -I - <<'E'
f='out/src/vpq.cpp';s=open(f).read()
new=r'''
 // projected overlaps at the middle: spin rotation exp(-i b Sy) for nb Gauss-Legendre nodes in cos b, times spatial {1, transpose}. nr[k], hr[k]: w_k/|w| and e_k w_k/|w|
 void proj(int nb,const double*cb,int nt,double*nr,double*hr){static M Rm[2],Lm[2],B,G,X2,Rb,Lb;static vector<int>p;int D=2*Ne,Z=2*N;B.resize(D*D);X2.resize(D*Z);Rb.assign(Z*D,0.);Lb.assign(Z*D,0.);G.resize(Z*Z);p.resize(D);double l0=0;int z0=1;
  for(int f=0;f<2;f++){Rm[f].resize(N*Ne);Lm[f].resize(N*Ne);mid(f,Rm[f].data(),Lm[f].data());mm('T','N',Ne,Ne,N,Lm[f].data(),N,Rm[f].data(),N,S.data());int info;dgetrf_(&Ne,&Ne,S.data(),&Ne,p.data(),&info);for(int i=0;i<Ne;i++){double x=S[i+i*Ne];l0+=log(fabs(x));if(x<0)z0=-z0;if(p[i]!=i+1)z0=-z0;}for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)Lb[f*N+i+(f*Ne+j)*Z]=Lm[f][i+j*N];}
  (void)z0;for(int t=0;t<nt;t++)for(int k=0;k<nb;k++){double co=sqrt(.5*(1+cb[k])),si=sqrt(.5*(1-cb[k]));for(int f=0;f<2;f++)for(int j=0;j<Ne;j++)for(int i=0;i<N;i++){int q=t?(i%Lx)*Lx+i/Lx:i;double r=Rm[f][q+j*N];Rb[f*N+i+(f*Ne+j)*Z]=co*r;Rb[(1-f)*N+i+(f*Ne+j)*Z]=(f?-si:si)*r;}
   mm('T','N',D,D,Z,Lb.data(),Z,Rb.data(),Z,B.data());int info;dgetrf_(&D,&D,B.data(),&D,p.data(),&info);double l=0;int z=1;for(int i=0;i<D;i++){double x=B[i+i*D];l+=log(fabs(x));if(x<0)z=-z;if(p[i]!=i+1)z=-z;}
   for(int i=0;i<Z;i++)for(int j=0;j<D;j++)X2[j+i*D]=Lb[i+j*Z];dgetrs_("N",&D,&Z,B.data(),&D,p.data(),X2.data(),&D,&info);mm('N','N',Z,Z,D,Rb.data(),Z,X2.data(),D,G.data());
   double e=0,d=0;for(auto&b:bd){int i=b.first,j=b.second;for(int f=0;f<2;f++)e-=G[f*N+i+(f*N+j)*Z]+G[f*N+j+(f*N+i)*Z];}for(int i=0;i<N;i++)d+=G[i+i*Z]*G[N+i+(N+i)*Z]-G[i+(N+i)*Z]*G[N+i+i*Z];
   double w=z*exp(l-l0);nr[t*nb+k]=w;hr[t*nb+k]=w*(e+U*d);}}
};
// symmetric average'''
s=s.replace("\n};\n// symmetric average",new,1)
s=s.replace(''' if(m=="opt"){''',r''' if(m=="proj"){// proj IN nproc seconds seed therm OUT nb : raw sums per bin of w_k and w_k e_k
  int np=atoi(v[3]);double sec=atof(v[4]);long seed=atol(v[5]);int th=atoi(v[6]),nb=atoi(v[8]),nt=Lx==Ly?2:1;Ops o;o.build(P);M cb(nb),wb(nb),J(nb*nb,0.),ev;for(int i=1;i<nb;i++)J[i-1+i*nb]=J[i+(i-1)*nb]=i/sqrt(4.*i*i-1);eigh(J,ev,nb);for(int i=0;i<nb;i++){cb[i]=ev[i];wb[i]=J[i*nb]*J[i*nb];}
  FILE*h=fopen(v[7],"w");setvbuf(h,0,_IOLBF,1<<16);for(int t=0;t<nt;t++)for(int i=0;i<nb;i++)fprintf(h,"%.17g ",cb[i]);for(int t=0;t<nt;t++)for(int i=0;i<nb;i++)fprintf(h,"%.17g ",wb[i]/nt);fprintf(h,"\n");fflush(h);vector<pid_t>k;
  for(int w=0;w<np;w++){pid_t p=fork();if(!p){Sim s;s.init(&o,seed*1000003ULL+w);double t0=now();for(int i=0;i<th;i++){s.sweepup(0,s.T);s.sweepdn(0,s.T);}M a(2*nb*nt),r(2*nb*nt);while(now()-t0<sec){fill(a.begin(),a.end(),0.);for(int i=0;i<20;i++)for(int d=0;d<2;d++){if(!d)s.sweepup(0,s.n);else s.sweepdn(s.n-1,s.T);s.proj(nb,cb.data(),nt,r.data(),r.data()+nb*nt);for(size_t j=0;j<a.size();j++)a[j]+=r[j];if(!d){for(int f=0;f<2;f++)s.up(f,s.n-1);s.sweepup(s.n,s.T);}else s.sweepdn(0,s.n-1);}
     string l;char q[40];for(double x:a){snprintf(q,40,"%.8g ",x);l+=q;}l+="\n";fputs(l.c_str(),h);fflush(h);}_exit(0);}k.push_back(p);}for(auto p:k)waitpid(p,0,0);return 0;}
 if(m=="opt"){''')
open(f,'w').write(s)
E
g++ -O3 -march=native -ffast-math -o w/vpq6 out/src/vpq.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep error
tail -qn2 w/D.par.log w/E.par.log
cat > w/pj.py <<'E'
import sys,numpy as np
N=int(__import__('os').environ.get('NS',64))
for fn in sys.argv[1:]:
    a=np.loadtxt(fn);K=a.shape[1]//2;c=a[0,:K];w=a[0,K:];n=a[1:,:K]/40;h=a[1:,K:]/40
    def rat(wt,name):
        A=h@wt;B=n@wt;e=A.sum()/B.sum();r=A-e*B;print(fn,name,"norm/|w| %.4f(%.4f) E %.5f(%.5f) kurt %.1f"%(B.mean(),B.std()/len(B)**.5,e/N,(r**2).sum()**.5/abs(B.sum())/N,(r**4).mean()/(r**2).mean()**2))
    nt=2 if abs(c[0]-c[K//2])<1e-12 and K>1 else 1; m=K//nt
    for t in range(nt):
        z=np.zeros(K);z[t*m:t*m+m]=w[t*m:t*m+m]; rat(z,"S=0 T%d"%t)
    rat(w,"S=0 all"); print(' n(beta)',np.round(n.mean(0),3)); 
E
(./w/vpq6 proj w/u2.par 1 10 1 50 w/u2.pj 6; NS=6 python3 -I w/pj.py w/u2.pj)& ./w/vpq6 proj w/r1f.par 4 45 1 50 w/r1f.pj 8; wait %1;python3 -I w/pj.py w/r1f.pj
````

### TOOL RESULT  2026-12-26T09:23:43

````
60 E/N -0.69548(0.00204) sign 0.8517 sd(e) 7.82 |g| 3.570 t 76
  65 E/N -0.69821(0.00179) sign 0.8557 sd(e) 7.80 |g| 3.136 t 82
  50 E/N -0.69856(0.00294) sign 0.6617 sd(e) 8.24 |g| 4.494 t 75
  55 E/N -0.69617(0.00451) sign 0.6897 sd(e) 15.37 |g| 9.502 t 82
w/u2.pj S=0 T0 norm/|w| 0.9291(0.0032) E -0.72926(0.00051) kurt 202.9
w/u2.pj S=0 all norm/|w| 0.9291(0.0032) E -0.72926(0.00051) kurt 202.9
 n(beta) [0.881 0.895 0.917 0.941 0.963 0.977]
[1]+  Done                    ( ./w/vpq6 proj w/u2.par 1 10 1 50 w/u2.pj 6; NS=6 python3 -I w/pj.py w/u2.pj )
/bin/bash: line 75: wait: %1: no such job
w/r1f.pj S=0 T0 norm/|w| 1.9061(1.1898) E -0.55536(0.02362) kurt 346.1
w/r1f.pj S=0 T1 norm/|w| -0.4337(0.3979) E -0.68041(0.01252) kurt 582.0
w/r1f.pj S=0 all norm/|w| 1.4723(1.2257) E -0.51852(0.06129) kurt 461.8
 n(beta) [ 0.0000e+00  0.0000e+00  8.0000e-03  8.3000e-01  9.5100e+00  1.1679e+01
  6.0900e-01  7.1500e-01  0.0000e+00 -0.0000e+00 -9.3000e-02 -1.7130e+00
 -2.7530e+00 -2.9300e-01  2.5000e-02  0.0000e+00]
````

### TOOL CALL Bash  2026-12-26T09:24:03

````
command:
cd /WORK/PC-8300012; cat >> notes.md <<'E'
- Singlet + C4 projection by reweighting (mode proj, vpq6): right on 2x3, useless on 8x8 (n(beta) spans 1e4). DEAD END.
- Error law: sigma*sqrt(core s) = .0048 at sign .86, .010 at .52, .049 at .127 (roughly sigma ~ .0045/sign^1.1..).
- D = r1f reoptimised (5 layers), E = r1f + 1 layer, with the new optimiser.
E
sleep 48; tail -qn1 w/D.par.log w/E.par.log
````

### TOOL CALL Bash  2026-12-26T09:24:04

````
command:
cd /WORK/PC-8300012; sleep 57; tail -qn1 w/D.par.log w/E.par.log; cat w/D.par.res w/E.par.res
````

### TOOL RESULT  2026-12-26T09:24:51

````
layer 5 hop 0.0523 g 0.9454
 135 E/N -0.69578(0.00327) sign 0.7150 sd(e) 8.22 |g| 5.359 t 191
````

### TOOL RESULT  2026-12-26T09:25:48

````
layer 5 hop 0.0523 g 0.9454
layer 6 hop 0.0417 g 0.8057
w/D.par.run sign 0.8464 E -0.69693(0.00038 walkers)(0.00027 bins) S2 2.928 simple -0.69892(0.00153) bins 3698 kurt 3.0
w/E.par.run sign 0.6933 E -0.69864(0.00041 walkers)(0.00037 bins) S2 1.449 simple -0.70220(0.00278) bins 2929 kurt 3.0
````

## ASSISTANT  2026-12-26T09:25:53

The fixed optimiser works. A 6-layer state now gives -0.6986(4) at sign 0.69, which is the best result per unit of sign so far. Next I measure it with one and two extra projection layers.

### TOOL CALL Bash  2026-12-26T09:25:54

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
m(){ rm -f $1.t; ./w/vpq5 run $1 $2 $3 79 50 $1.t 50; python3 -I w/pool.py $1.t; }
for k in 1 2; do python3 -I w/ext.py w/E.par w/E$k.par $k; done; m w/E1.par 8 52 & m w/E2.par 12 52 & sleep 56; echo; date -u
````

### TOOL RESULT  2026-12-26T09:26:50

````
w/E2.par.t sign 0.3399 E -0.69818(0.00050 walkers)(0.00064 bins) S2 2.721 simple -0.70130(0.00466) bins 3752 kurt 3.0
w/E1.par.t sign 0.5017 E -0.69790(0.00058 walkers)(0.00051 bins) S2 -1.120 simple -0.70052(0.00328) bins 2711 kurt 3.0
[1]-  Done                    m w/E1.par 8 52
[2]+  Done                    m w/E2.par 12 52

Sat Dec 26 09:26:50 UTC 2026
````

### TOOL CALL Bash  2026-12-26T09:27:02

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
cat >> notes.md <<'E'
- E (6 layers, Theta 1.2) -0.6986(4) s .69. E+1 -0.6979(5) s .50. E+2 -0.6982(6) s .34. So flat near -0.698: slow (low gap) convergence of the stripe state. D (5 layers) -0.6969(3) s .85.
- Now testing singlet family (sym 3/4) with extra layers: C+1, C+2; F = C+1 optimised with sym 4.
E
m(){ rm -f $1.t; ./w/vpq5 run $1 $2 $3 79 50 $1.t 50; python3 -I w/pool.py $1.t; }
for k in 1 2; do python3 -I w/ext.py w/C.par w/C$k.par $k; done
nohup setsid bash w/go5.sh w/C1.par w/F.par 7 150 300 3 0.15 41 4 63 30 40 >/dev/null 2>&1 &
m w/C1.par 4 52 & m w/C2.par 9 52 & sleep 56; tail -n1 w/F.par.log
````

### TOOL RESULT  2026-12-26T09:27:58

````
w/C1.par.t sign 0.5348 E -0.69686(0.00051 walkers)(0.00067 bins) S2 2.542 simple -0.70016(0.00942) bins 1482 kurt 2.9
w/C2.par.t sign 0.3416 E -0.69725(0.00113 walkers)(0.00073 bins) S2 -13.698 simple -0.68333(0.00800) bins 2851 kurt 3.1
[1]   Done                    nohup setsid bash w/go5.sh w/C1.par w/F.par 7 150 300 3 0.15 41 4 63 30 40 > /dev/null 2>&1
[2]-  Done                    m w/C1.par 4 52
[3]+  Done                    m w/C2.par 9 52
  35 E/N -0.68981(0.00316) sign 0.5500 sd(e) 8.36 |g| 6.138 t 51
````

### TOOL CALL Bash  2026-12-26T09:30:24

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
cat >> notes.md <<'E'
- 09:28 C+1 -0.6969(6) s .53, C+2 -0.6973(7) s .34: singlet family no better. Remaining error is low energy (gap ~ 0.6 t).
- NEW ANSATZ (out/src/vp2.cpp): each slice also carries bond operators cosh(lam_ij Q_ij), Q_ij = sum_s (c+_is c_js + h.c.) = (1/2) sum_{c=+-1} exp(c lam Q).
  Field acts equally on both spins, so sign free for m = 0. Ket slice = V_l C_l (C acts first), bra mirrored. Also NNN hopping in the one-body layers.
E
python3 -I - <<'E'
s=open('out/src/vpq.cpp').read()
def rep(a,b,cnt=1):
    global s
    assert a in s,a[:60]
    s=s.replace(a,b) if cnt==0 else s.replace(a,b,cnt)
# header/lattice/params
rep("int Lx=8,Ly=8,N=64,Ne=28,NBd=0; double U=8; vector<pair<int,int>> bd;","int Lx=8,Ly=8,N=64,Ne=28,NBd=0,NB2=0; double U=8; vector<pair<int,int>> bd,b2; vector<int> grp[4];")
rep("NBd=bd.size();}","NBd=bd.size();b2.clear();for(int y=0;y+1<Ly;y++)for(int x=0;x<Lx;x++){int i=x+Lx*y;if(x+1<Lx)b2.push_back({i,i+1+Lx});if(x>0)b2.push_back({i,i-1+Lx});}NB2=b2.size();\n for(auto&g:grp)g.clear();for(int q=0;q<NBd;q++){int i=bd[q].first,x=i%Lx,y=i/Lx;grp[bd[q].second==i+1?(x&1):2+(y&1)].push_back(q);}}\nint oL(){return NBd+3*N;}int o2(){return 2*NBd+3*N;}")
rep("Block length NBd+3N.","Block: bonds NBd, rho N, m N, g N, lam NBd, second neighbour bonds NB2.")
rep("int bl()const{return NBd+3*N;}","int bl()const{return 2*NBd+3*N+NB2;}")
rep("for(int i=0;i<N;i++)K[i+i*N]=b[NBd+i]","for(int q=0;q<NB2;q++){int i=b2[q].first,j=b2[q].second;K[i+j*N]=K[j+i*N]=-b[o2()+q];}for(int i=0;i<N;i++)K[i+i*N]=b[NBd+i]")
rep("M a,ap,eg;","M a,ap,eg,lam;")
rep("ap=eg=a;","ap=eg=a;lam.resize(n*NBd);for(int l=0;l<n;l++)for(int q=0;q<NBd;q++)lam[l*NBd+q]=p.b(l+1)[oL()+q];")
rep("return (size_t)2*Ne*N+(size_t)n*2*N*N+(size_t)n*N;","return (size_t)2*Ne*N+(size_t)n*2*N*N+(size_t)n*N+(size_t)n*NBd;")
# sim
i=s.index("struct Sim{");j=s.index(" void flip(int f")
s=s[:i]+r'''struct Sim{const Ops*o;int n,T;bool bond=true;mt19937_64 g;uniform_real_distribution<double>u{0,1};vector<signed char>s,c;vector<M>R[2],L[2];M F[2],VR[2],VL[2],S,X,Wk;int sg;long acc=0,tot=0;
 int lay(int l){return l<n?l:2*n-1-l;}
 const double*hop(int f,int l){return l==n-1?o->Wm[f].data():o->W[f][l<n?l:2*n-2-l].data();}
 double v(int f,int l,int i){int k=lay(l);double q=exp((f?-1:1)*o->a[k*N+i]*s[l*N+i]);return q*o->eg[k*N+i];}
 void init(const Ops*op,uint64_t seed){o=op;n=o->n;T=2*n;bond=false;for(double x:o->lam)if(x!=0)bond=true;g.seed(seed);s.resize(T*N);c.resize(T*NBd);for(auto&q:s)q=u(g)<.5?1:-1;for(auto&q:c)q=u(g)<.5?1:-1;for(int f=0;f<2;f++){R[f].assign(T+1,o->P[f]);L[f].assign(T+1,o->P[f]);F[f].resize(N*N);VR[f].resize(N*Ne);VL[f].resize(N*Ne);}S.resize(Ne*Ne);X.resize(Ne*N);Wk.resize(N*N);rebuild();}
 void rebuild(){bond=false;for(double x:o->lam)if(x!=0)bond=true;for(int f=0;f<2;f++){R[f][0]=o->P[f];L[f][T-1]=o->P[f];for(int l=T-1;l>0;l--)down(f,l);}green(0);}
 void aV(int f,int l,double*A){double q[256];for(int i=0;i<N;i++)q[i]=v(f,l,i);for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)A[i+j*N]*=q[i];}
 void aG(int l,int e,double*A,int m){for(int q:grp[e]){double x=c[l*NBd+q]*o->lam[lay(l)*NBd+q],ch=cosh(x),sh=sinh(x);int i=bd[q].first,j=bd[q].second;for(int k=0;k<m;k++){double*B=A+k*N,y=B[i],z=B[j];B[i]=ch*y+sh*z;B[j]=sh*y+ch*z;}}}
 // group order in application to the right state: ket 0,1,2,3, bra 3,2,1,0
 void aC(int f,int l,double*A,bool right){if(!bond)return;bool fw=(l<n)==right;for(int e=0;e<4;e++)aG(l,fw?e:3-e,A,Ne);}
 void slice(int f,int l,double*A,bool right){bool Cfirst=(l<n)==right;if(Cfirst)aC(f,l,A,right);aV(f,l,A);if(!Cfirst)aC(f,l,A,right);}
 // G = R (L^T R)^-1 L^T, returns sign of det
 int gf(const double*r,const double*l,double*G,double*Q){mm('T','N',Ne,Ne,N,l,N,r,N,S.data());int p[256],info;dgetrf_(&Ne,&Ne,S.data(),&Ne,p,&info);int z=1;for(int i=0;i<Ne;i++){if(p[i]!=i+1)z=-z;if(S[i+i*Ne]<0)z=-z;}
  for(int i=0;i<N;i++)for(int j=0;j<Ne;j++)X[j+i*Ne]=l[i+j*N];dgetrs_("N",&Ne,&N,S.data(),&Ne,p,X.data(),&Ne,&info);if(Q)memcpy(Q,X.data(),8*Ne*N);if(G)mm('N','N',N,N,Ne,r,N,X.data(),Ne,G);return z;}
 void down(int f,int l){VR[f]=L[f][l];slice(f,l,VR[f].data(),false);mm('N','N',N,Ne,N,hop(f,l-1),N,VR[f].data(),N,L[f][l-1].data());}
 void up(int f,int l){VR[f]=R[f][l];slice(f,l,VR[f].data(),true);mm('N','N',N,Ne,N,hop(f,l),N,VR[f].data(),N,R[f][l+1].data());}
 void green(int l){int z=1;for(int f=0;f<2;f++){VR[f]=R[f][l];VL[f]=L[f][l];if(l<n)aC(f,l,VR[f].data(),true);aV(f,l,VR[f].data());if(l>=n)aC(f,l,VL[f].data(),false);z*=gf(VR[f].data(),VL[f].data(),F[f].data(),nullptr);}sg=z;}
 void conjG(int f,int l,int e){// G <- M^-1 G M with M the matrix of group e
  double*G=F[f].data();for(int q:grp[e]){double x=c[l*NBd+q]*o->lam[lay(l)*NBd+q],ch=cosh(x),sh=sinh(x);int i=bd[q].first,j=bd[q].second;for(int k=0;k<N;k++){double*B=G+k*N,y=B[i],z=B[j];B[i]=ch*y-sh*z;B[j]=ch*z-sh*y;}double*a=G+i*N,*b=G+j*N;for(int k=0;k<N;k++){double y=a[k],z=b[k];a[k]=ch*y+sh*z;b[k]=sh*y+ch*z;}}}
 void updC(int l){if(!bond)return;int z=1;for(int f=0;f<2;f++){VR[f]=R[f][l];VL[f]=L[f][l];if(l>=n)aV(f,l,VR[f].data());aC(f,l,VR[f].data(),true);if(l<n)aV(f,l,VL[f].data());z*=gf(VR[f].data(),VL[f].data(),F[f].data(),nullptr);}sg=z;
  for(int e0=3;e0>=0;e0--){int e=l<n?e0:3-e0;for(int q:grp[e]){double y=o->lam[lay(l)*NBd+q];if(y==0)continue;double x=-2*c[l*NBd+q]*y,dc=cosh(x)-1,ds=sinh(x);int b[2]={bd[q].first,bd[q].second};double Q[2][2][2],p=1;for(int f=0;f<2;f++){double*G=F[f].data();double g00=G[b[0]+b[0]*N],g01=G[b[0]+b[1]*N],g10=G[b[1]+b[0]*N],g11=G[b[1]+b[1]*N];
      double m00=1+dc*g00+ds*g10,m01=dc*g01+ds*g11,m10=ds*g00+dc*g10,m11=1+ds*g01+dc*g11,d=m00*m11-m01*m10;p*=d;Q[f][0][0]=(m11*dc-m01*ds)/d;Q[f][0][1]=(m11*ds-m01*dc)/d;Q[f][1][0]=(m00*ds-m10*dc)/d;Q[f][1][1]=(m00*dc-m10*ds)/d;}
     if(u(g)*(1+fabs(p))<fabs(p)){if(p<0)sg=-sg;c[l*NBd+q]=-c[l*NBd+q];for(int f=0;f<2;f++){double*G=F[f].data(),C[2][256],r[2][256];for(int t=0;t<2;t++){for(int k=0;k<N;k++)C[t][k]=-G[k+b[t]*N];C[t][b[t]]+=1;for(int k=0;k<N;k++)r[t][k]=Q[f][t][0]*G[b[0]+k*N]+Q[f][t][1]*G[b[1]+k*N];}for(int k=0;k<N;k++){double r0=r[0][k],r1=r[1][k],*B=G+k*N;for(int m=0;m<N;m++)B[m]+=C[0][m]*r0+C[1][m]*r1;}}}}
   if(e0)for(int f=0;f<2;f++)conjG(f,l,e);}}
'''+s[j:]
rep("void sweepup(int a,int b){for(int l=a;l<b;l++){green(l);update(l);","void sweepup(int a,int b){for(int l=a;l<b;l++){if(l!=n-1&&l<n)updC(l);green(l);update(l);if(l>=n)updC(l);")
rep("void sweepdn(int a,int b){for(int l=b-1;l>=a;l--){green(l);update(l);","void sweepdn(int a,int b){for(int l=b-1;l>=a;l--){if(l>=n)updC(l);if(l==n-1)updC(l);green(l);update(l);if(l<n-1)updC(l);")
i=s.index(" void mid(int f,double*Rm");j=s.index(" double esimple()")
s=s[:i]+r''' void mid(int f,double*Rm,double*Lm){const double*w=o->W[f][n-1].data();VR[f]=R[f][n-1];slice(f,n-1,VR[f].data(),true);mm('N','N',N,Ne,N,w,N,VR[f].data(),N,Rm);
  VR[f]=L[f][n];slice(f,n,VR[f].data(),false);mm('N','N',N,Ne,N,w,N,VR[f].data(),N,Lm);}
'''+s[j:]
# gradient
rep("for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=B[i+j*N]*v(f,l,i);\n      size_t w0","static M st[5];st[0].assign(B,B+N*Ne);if(bond)for(int e=0;e<4;e++){st[e+1]=st[e];aG(l,e,st[e+1].data(),Ne);}VR[f]=bond?st[4]:st[0];aV(f,l,VR[f].data());\n      size_t w0")
rep("q2[j+i*Ne]=t2[j+i*Ne]*y;}}}","q2[j+i*Ne]=t2[j+i*Ne]*y;}}\n      if(bond){size_t c0=2*Ne*N+(size_t)o->n*2*N*N+o->n*N+k*NBd;for(int e=3;e>=0;e--)for(int q:grp[e]){int i=bd[q].first,j=bd[q].second;double x1=0,x2=0;double*u1=&q1[i*Ne],*w1=&q1[j*Ne],*u2=&q2[i*Ne],*w2=&q2[j*Ne];const M&Y=st[e+1];for(int t=0;t<Ne;t++){double yi=Y[i+t*N],yj=Y[j+t*N];x1+=yi*w1[t]+yj*u1[t];x2+=yi*w2[t]+yj*u2[t];}double d=c[l*NBd+q];a1[c0+q]+=zz*cl*d*x2;a2[c0+q]+=zz*d*x1;a3[c0+q]+=d*x1;\n        double x=d*o->lam[k*NBd+q],ch=cosh(x),sh=sinh(x);for(int t=0;t<Ne;t++){double y=u1[t],z=w1[t];u1[t]=ch*y+sh*z;w1[t]=sh*y+ch*z;y=u2[t];z=w2[t];u2[t]=ch*y+sh*z;w2[t]=sh*y+ch*z;}}}}")
# symmetry
rep("int B=NBd+3*N;vector<vector<int>>mp;","int B=2*NBd+3*N+NB2;vector<vector<int>>mp;")
rep("M o(p.size(),0.);double w=1./mp.size();","vector<vector<int>>bn;vector<int>iy(N*N,-1);for(int q=0;q<NB2;q++)iy[b2[q].first+N*b2[q].second]=iy[b2[q].second+N*b2[q].first]=q;for(auto&m:mp){vector<int>r(NB2);for(int q=0;q<NB2;q++)r[q]=iy[m[b2[q].first]+N*m[b2[q].second]];bn.push_back(r);}\n M o(p.size(),0.);double w=1./mp.size();")
rep("for(int q=0;q<NBd;q++)b[q]+=w*a[bm[t][q]];","for(int q=0;q<NBd;q++){b[q]+=w*a[bm[t][q]];b[oL()+q]+=w*a[oL()+bm[t][q]];}for(int q=0;q<NB2;q++)b[o2()+q]+=w*a[o2()+bn[t][q]];")
rep("M chain(const Ops&o,const double*A){int n=o.n,B=NBd+3*N;","M chain(const Ops&o,const double*A){int n=o.n,B=2*NBd+3*N+NB2;")
rep("for(int i=0;i<N;i++){b[NBd+i]+=D[i+i*N];b[NBd+N+i]+=sf*D[i+i*N];}}","for(int q=0;q<NB2;q++){int i=b2[q].first,j=b2[q].second;b[o2()+q]-=D[i+j*N]+D[j+i*N];}for(int i=0;i<N;i++){b[NBd+i]+=D[i+i*N];b[NBd+N+i]+=sf*D[i+i*N];}}",0)
rep("+(size_t)n*2*N*N+l*N+i];return g;}","+(size_t)n*2*N*N+l*N+i];for(int l=0;l<n;l++)for(int q=0;q<NBd;q++)g[(l+1)*B+oL()+q]=A[2*Ne*N+(size_t)n*2*N*N+n*N+l*NBd+q];return g;}")
# gchk enumeration
rep("int nb=s.T*N;double Z=0","int nb=s.T*(N+(s.bond?NBd:0));double Z=0")
rep("for(int i=0;i<nb;i++)s.s[i]=(q>>i&1)?1:-1;","for(int i=0;i<nb;i++)(i<s.T*N?s.s[i]:s.c[i-s.T*N])=(q>>i&1)?1:-1;")
rep("mt19937_64 r(3);for(int t=0;t<24;t++){size_t i=r()%P.p.size();if(i<(size_t)P.bl()&&i>=(size_t)(NBd+2*N))continue;","mt19937_64 r(c>4?atoi(v[4]):3);for(int t=0;t<(c>3?atoi(v[3]):24);t++){size_t i=r()%P.p.size();if(i<(size_t)P.bl()&&i>=(size_t)(NBd+2*N)&&i<(size_t)o2())continue;")
# init: extra arg lam
rep("symm(P.p,P.n,sym);wr(v[2],P);return 0;}","if(c>12)for(int k=1;k<=P.n;k++)for(int q=0;q<NBd;q++)P.b(k)[oL()+q]=atof(v[12]);if(c>13)for(int k=0;k<=P.n;k++)for(int q=0;q<NB2;q++)P.b(k)[o2()+q]=atof(v[13])*(k?dt:1);symm(P.p,P.n,sym);wr(v[2],P);return 0;}")
# opt mask
rep("bool on=k==0?(j<NBd?mask&1:(j<NBd+2*N?mask&2:0)):(j<NBd?mask&24:(j<NBd+2*N?mask&32:mask&4));","bool on=j>=o2()?mask&128:k==0?(j<NBd?mask&1:(j<NBd+2*N?mask&2:0)):(j<NBd?mask&24:(j<NBd+2*N?mask&32:j<NBd+3*N?mask&4:mask&64));")
rep("if(k&&j>=NBd+2*N)P.p[i]=max(P.p[i],0.01);","if(k&&j>=NBd+2*N&&j<oL())P.p[i]=max(P.p[i],0.01);if(k&&j>=oL()&&j<o2())P.p[i]=max(P.p[i],0.);")
rep('printf("layer %d hop %.4f g %.4f\\n",k,a,b);','double cc=0,e=0;for(int j=0;j<NBd;j++)cc+=P.b(k)[oL()+j]/NBd;for(int j=0;j<NB2;j++)e+=P.b(k)[o2()+j]/NB2;printf("layer %d hop %.4f g %.4f lam %.4f nnn %.4f\\n",k,a,b,cc,e);')
rep("4 g,8 layer hop scale,16 layer bonds,32 layer fields","4 g,8 layer hop scale,16 layer bonds,32 layer fields,64 lam,128 second neighbours")
open('out/src/vp2.cpp','w').write(s)
E
g++ -O3 -march=native -ffast-math -o w/vp2 out/src/vp2.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep -E "error|warning: unused"
./w/vp2 init w/b1.par 2 2 2 8 1 0.3 0.4 0.4 0 0.25 0.2; ./w/vp2 init w/b2.par 3 1 1 8 2 0.6 0.4 0.4 0 0.3; ./w/vp2 init w/b3.par 2 2 1 6 1 0.3 0.4 0.4 0 0.4 0.3
(timeout 50 ./w/vp2 gchk w/b1.par 24 >w/b1.g)& (timeout 50 ./w/vp2 gchk w/b3.par 24 4 >w/b3.g)& (timeout 100 ./w/vp2 gchk w/b2.par 3 5 >w/b2.g)&
for q in b1 b2 b3; do (rm -f w/$q.t; ./w/vp2 run w/$q.par 2 12 3 50 w/$q.t 50)& done; sleep 20; for q in b1 b3 b2; do head -1 w/$q.g; tail -4 w/$q.g; python3 -I w/pool.py w/$q.t; done; cat w/F.par.res
````

### TOOL RESULT  2026-12-26T09:30:48

````
Exit code 1
[1]   Done                    ( timeout 50 ./w/vp2 gchk w/b1.par 24 > w/b1.g )
[2]   Done                    ( timeout 50 ./w/vp2 gchk w/b3.par 24 4 > w/b3.g )
[4]   Done                    ( rm -f w/$q.t; ./w/vp2 run w/$q.par 2 12 3 50 w/$q.t 50 )
[5]-  Done                    ( rm -f w/$q.t; ./w/vp2 run w/$q.par 2 12 3 50 w/$q.t 50 )
[6]+  Done                    ( rm -f w/$q.t; ./w/vp2 run w/$q.par 2 12 3 50 w/$q.t 50 )
E exact enumeration -0.2623307346 per site, log sign -0.00364025
   41 dE -0.0511655 fd -0.0511655 | dlogs -0.0026851 fd -0.0026851
   42 dE 0.0002111 fd 0.0002111 | dlogs -0.0713140 fd -0.0713191
   30 dE -0.0735203 fd -0.0735203 | dlogs 0.0066024 fd 0.0066024
worst 5.11e-06
w/b1.t sign 0.9963 E -0.01638(0.00001 walkers)(0.00001 bins) S2 0.771 simple -0.01633(0.00008) bins 41093 kurt 7.5
E exact enumeration -0.7738149464 per site, log sign -0.000576978
   32 dE -0.1421664 fd -0.1421664 | dlogs -0.0008821 fd -0.0008821
    2 dE -0.0094367 fd -0.0094367 | dlogs 0.0011385 fd 0.0011385
   21 dE -0.0000000 fd 0.0000000 | dlogs -0.0000000 fd 0.0000000
worst 2.27e-08
w/b3.t sign 0.9994 E -0.04837(0.00000 walkers)(0.00000 bins) S2 0.011 simple -0.04832(0.00013) bins 45247 kurt 3.1
w/b2.t sign 0.9828 E -0.02528(0.00000 walkers)(0.00001 bins) S2 0.012 simple -0.02534(0.00011) bins 27290 kurt 3.0
cat: w/F.par.res: No such file or directory
````

## ASSISTANT  2026-12-26T09:30:52

The gradients for the new bond layers match finite differences on two lattices. I had pooled with the wrong site count, so I am recomputing these per site and also checking the third case.

### TOOL CALL Bash  2026-12-26T09:30:56

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
rm -f w/b1.t2; ./w/vp2 run w/b1.par 6 25 9 50 w/b1.t2 50 & 
# convert E.par (6 layers) into the new format with lam = 0.15 and small nnn
cat > w/conv.py <<'E'
import sys
L=open(sys.argv[1]).read().split('\n');n=int(L[0].split()[4]);lam=sys.argv[3];o=[L[0]]
for k,l in enumerate(L[1:n+2]): o.append(' '.join(l.split()+[lam if k else '0']*112+['0']*98))
open(sys.argv[2],'w').write('\n'.join(o)+'\n')
E
python3 -I w/conv.py w/E.par w/G0.par 0; for l in 0.1 0.2 0.3; do python3 -I w/conv.py w/r1f.par w/G$l.par $l; done
(for q in G0 G0.1 G0.2 G0.3; do (rm -f w/$q.t; ./w/vp2 run w/$q.par 3 25 9 50 w/$q.t 50; python3 -I w/pool.py w/$q.t)& done; wait) ; NS=4 python3 -I w/pool.py w/b1.t2; head -1 w/b1.g; cat w/b2.g; NS=3 python3 -I w/pool.py w/b2.t; cat w/F.par.res
````

### TOOL RESULT  2026-12-26T09:31:21

````
w/G0.2.t sign 0.0184 E -0.77691(0.03130 walkers)(0.06912 bins) S2 -54.119 simple -0.28847(0.57079) bins 258 kurt 2.9
w/G0.1.t sign 0.5507 E -0.69651(0.00026 walkers)(0.00165 bins) S2 -2.274 simple -0.70466(0.03129) bins 257 kurt 2.9
w/G0.t sign 0.6950 E -0.69821(0.00074 walkers)(0.00086 bins) S2 3.606 simple -0.70002(0.00178) bins 599 kurt 3.0
w/G0.3.t sign -0.0062 E -0.14395(0.13652 walkers)(0.42349 bins) S2 -35.842 simple -0.07869(1.04424) bins 259 kurt 2.9
[1]+  Done                    ./w/vp2 run w/b1.par 6 25 9 50 w/b1.t2 50
w/b1.t2 sign 0.9964 E -0.26235(0.00006 walkers)(0.00004 bins) S2 0.770 simple -0.26240(0.00054) bins 254146 kurt 9.4
E exact enumeration -0.2623307346 per site, log sign -0.00364025
E exact enumeration -0.5393171038 per site, log sign -0.0172417
    1 dE -0.0126638 fd -0.0126638 | dlogs 0.0030581 fd 0.0030582
   37 dE 0.0867969 fd 0.0867969 | dlogs -0.0996162 fd -0.0996503
   32 dE -0.1878232 fd -0.1878232 | dlogs 0.0010836 fd 0.0010837
worst 3.42e-05
w/b2.t sign 0.9828 E -0.53939(0.00000 walkers)(0.00021 bins) S2 0.012 simple -0.54068(0.00239) bins 27290 kurt 3.0
w/F.par.run sign 0.5361 E -0.69723(0.00066 walkers)(0.00058 bins) S2 0.418 simple -0.70446(0.00444) bins 2015 kurt 3.0
````

### TOOL CALL Bash  2026-12-26T09:31:31

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
sed 's/vpq5 /vp2 /g' w/go5.sh > w/go6.sh
python3 -I w/conv.py w/r1f.par w/h1.par 0.04; python3 -I w/conv.py w/E.par w/h2.par 0
nohup setsid bash w/go6.sh w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30 40 >/dev/null 2>&1 &
nohup setsid bash w/go6.sh w/h2.par w/I.par 10 150 300 3 0.15 52 1 191 30 40 >/dev/null 2>&1 &
cat >> notes.md <<'E'
- vp2 verified (gradient + sampler vs enumeration, 2x2 n=1, 3x1 n=2). Uniform lam costs sign: r1f .86 -> .55 (lam .1), .018 (lam .2). F (singlet, sym 4, 6 layers) -0.6972(6) s .54.
- H = r1f + lam .04 + nnn, optimised all (mask 255); I = E + nnn (mask 191).
E
sleep 45; tail -qn1 w/H.par.log w/I.par.log;date -u; python3 -I /TOOLS/list_issues.py PC-4354 | grep -i -E "H11|issue\(s\)|8 *x *8|open edge"
````

### TOOL RESULT  2026-12-26T09:32:17

````
[1]-  Done                    nohup setsid bash w/go6.sh w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30 40 > /dev/null 2>&1
[2]+  Done                    nohup setsid bash w/go6.sh w/h2.par w/I.par 10 150 300 3 0.15 52 1 191 30 40 > /dev/null 2>&1
  20 E/N -0.70003(0.00288) sign 0.7980 sd(e) 8.06 |g| 5.791 t 43
  30 E/N -0.69481(0.00211) sign 0.6980 sd(e) 8.17 |g| 5.195 t 39
Sat Dec 26 09:32:16 UTC 2026
20 issue(s) name PC-4354
````

### TOOL CALL Bash  2026-12-26T09:32:47

````
command:
cd /WORK/PC-8300012; sleep 55; tail -qn2 w/H.par.log w/I.par.log
````

### TOOL RESULT  2026-12-26T09:33:42

````
55 E/N -0.69704(0.00217) sign 0.7564 sd(e) 8.12 |g| 7.156 t 113
  60 E/N -0.69867(0.00207) sign 0.7440 sd(e) 8.32 |g| 6.712 t 123
  95 E/N -0.69632(0.00225) sign 0.6403 sd(e) 8.45 |g| 9.005 t 123
 100 E/N -0.69832(0.00281) sign 0.6227 sd(e) 9.42 |g| 7.496 t 130
````

### TOOL CALL Bash  2026-12-26T09:33:53

````
command:
cd /WORK/PC-8300012; sleep 56; cat w/H.par.res w/I.par.res; tail -qn1 w/H.par.log; tail -7 w/I.par.log
````

### TOOL CALL Bash  2026-12-26T09:33:54

````
command:
cd /WORK/PC-8300012; sleep 50; cat w/H.par.res w/I.par.res; tail -n5 w/H.par.log
````

### TOOL RESULT  2026-12-26T09:34:44

````
cat: w/H.par.res: No such file or directory
cat: w/I.par.res: No such file or directory
  70 E/N -0.69687(0.00275) sign 0.7344 sd(e) 8.15 |g| 6.257 t 146
  75 E/N -0.70329(0.00314) sign 0.7288 sd(e) 8.36 |g| 6.533 t 157
  80 E/N -0.69736(0.00309) sign 0.7652 sd(e) 7.97 |g| 6.179 t 169
  85 E/N -0.70161(0.00322) sign 0.7204 sd(e) 8.92 |g| 6.883 t 180
  90 E/N -0.69250(0.00296) sign 0.7360 sd(e) 8.24 |g| 6.456 t 192
````

### TOOL RESULT  2026-12-26T09:34:49

````
cat: w/H.par.res: No such file or directory
cat: w/I.par.res: No such file or directory
  90 E/N -0.69250(0.00296) sign 0.7360 sd(e) 8.24 |g| 6.456 t 192
 115 E/N -0.69340(0.00262) sign 0.6687 sd(e) 8.88 |g| 6.370 t 152
 120 E/N -0.69977(0.00301) sign 0.6517 sd(e) 8.24 |g| 6.747 t 159
 125 E/N -0.69662(0.00279) sign 0.6200 sd(e) 8.57 |g| 6.937 t 166
 130 E/N -0.69952(0.00313) sign 0.6317 sd(e) 9.89 |g| 7.754 t 174
 135 E/N -0.69654(0.00192) sign 0.6663 sd(e) 7.98 |g| 5.545 t 181
 140 E/N -0.69899(0.00223) sign 0.6597 sd(e) 8.40 |g| 7.115 t 189
 145 E/N -0.69696(0.00380) sign 0.6690 sd(e) 12.13 |g| 9.485 t 195
````

## ASSISTANT  2026-12-26T09:34:52

The bond-layer run stopped logging at step 90, so I am checking whether it hung.

### TOOL CALL Bash  2026-12-26T09:34:53

````
command:
cd /WORK/PC-8300012; ps -u $USER -o pid,ppid,stat,etime,time,args | grep -E "w/H.par|w/I.par|vp2" | grep -v grep | head -30; ls -la w/I.par* w/H.par*; uptime
````

### TOOL RESULT  2026-12-26T09:34:53

````
1350315       1 Ss         03:22 00:00:00 bash w/go6.sh w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30 40
1350316       1 Ss         03:22 00:00:00 bash w/go6.sh w/h2.par w/I.par 10 150 300 3 0.15 52 1 191 30 40
1350317 1350315 S          03:22 00:00:01 ./w/vp2 opt w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30
1350319 1350317 R          03:22 00:03:16 ./w/vp2 opt w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30
1350320 1350317 R          03:22 00:03:13 ./w/vp2 opt w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30
1350321 1350317 R          03:22 00:03:18 ./w/vp2 opt w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30
1350322 1350317 R          03:22 00:03:14 ./w/vp2 opt w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30
1350325 1350317 R          03:22 00:03:21 ./w/vp2 opt w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30
1350328 1350317 R          03:22 00:03:16 ./w/vp2 opt w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30
1350331 1350317 R          03:22 00:03:16 ./w/vp2 opt w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30
1350334 1350317 R          03:22 00:03:15 ./w/vp2 opt w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30
1350337 1350317 R          03:22 00:03:18 ./w/vp2 opt w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30
1350338 1350317 R          03:22 00:03:16 ./w/vp2 opt w/h1.par w/H.par 10 130 250 3 0.15 51 1 255 30
1352737 1350316 S          00:02 00:00:00 ./w/vp2 run w/I.par 10 40 77 50 w/I.par.run 50
1352738 1352737 R          00:02 00:00:01 ./w/vp2 run w/I.par 10 40 77 50 w/I.par.run 50
1352739 1352737 R          00:02 00:00:01 ./w/vp2 run w/I.par 10 40 77 50 w/I.par.run 50
1352740 1352737 R          00:02 00:00:01 ./w/vp2 run w/I.par 10 40 77 50 w/I.par.run 50
1352741 1352737 R          00:02 00:00:01 ./w/vp2 run w/I.par 10 40 77 50 w/I.par.run 50
1352742 1352737 R          00:02 00:00:01 ./w/vp2 run w/I.par 10 40 77 50 w/I.par.run 50
1352743 1352737 R          00:02 00:00:01 ./w/vp2 run w/I.par 10 40 77 50 w/I.par.run 50
1352744 1352737 R          00:02 00:00:01 ./w/vp2 run w/I.par 10 40 77 50 w/I.par.run 50
1352745 1352737 R          00:02 00:00:01 ./w/vp2 run w/I.par 10 40 77 50 w/I.par.run 50
1352746 1352737 R          00:02 00:00:01 ./w/vp2 run w/I.par 10 40 77 50 w/I.par.run 50
1352747 1352737 R          00:02 00:00:01 ./w/vp2 run w/I.par 10 40 77 50 w/I.par.run 50
-rw-rw-r-- 1 user user  1311 Dec 26 09:34 w/H.par.log
-rw-rw-r-- 1 user user 37193 Dec 26 09:34 w/I.par
-rw-rw-r-- 1 user user  2334 Dec 26 09:34 w/I.par.log
-rw-rw-r-- 1 user user 11214 Dec 26 09:34 w/I.par.run
 09:34:53 up 25 days, 10:45,  4 users,  load average: 94.24, 68.86, 63.21
````

## ASSISTANT  2026-12-26T09:35:03

It is not hung. My two status checks simply ran at the same time. While it finishes, I am checking whether a different OpenBLAS kernel choice speeds up the sampler for free.

### TOOL CALL Bash  2026-12-26T09:35:04

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
for ct in "" Haswell Zen SkylakeX Cooperlake; do rm -f w/sp.t; if [ -z "$ct" ]; then ./w/vp2 run w/G0.par 1 7 9 50 w/sp.t 50; else OPENBLAS_CORETYPE=$ct ./w/vp2 run w/G0.par 1 7 9 50 w/sp.t 50; fi; echo "core '$ct' $(awk '{n+=$3;t=$11}END{print n, t, 1000*t/n " ms per measurement"}' w/sp.t)"; done; sleep 8; cat w/I.par.res; tail -n1 w/H.par.log
````

### TOOL RESULT  2026-12-26T09:35:47

````
core '' 5400 6.9 1.27778 ms per measurement
core 'Haswell' 6000 6.9 1.15 ms per measurement
core 'Zen' 5400 7.0 1.2963 ms per measurement
core 'SkylakeX' 6600 6.9 1.04545 ms per measurement
core 'Cooperlake' 4900 7.0 1.42857 ms per measurement
w/I.par.run sign 0.6400 E -0.69787(0.00031 walkers)(0.00040 bins) S2 2.635 simple -0.69439(0.00233) bins 3161 kurt 3.1
 120 E/N -0.69585(0.00378) sign 0.7468 sd(e) 8.32 |g| 5.843 t 252
````

### TOOL CALL Bash  2026-12-26T09:35:59

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1; export OPENBLAS_CORETYPE=SkylakeX
cat >> notes.md <<'E'
- I (E + nnn) -0.6979(4) s .64: NNN hopping no help. Frontier exchange rate along Theta is only ~0.036 (total energy per ln sign), so mu = .15 was too big. OPENBLAS_CORETYPE=SkylakeX is ~20 % faster.
- J = E (vp2 format, h2.par) with mu = .03, 20 % faster cores.
E
nohup setsid bash w/go6.sh w/h2.par w/J.par 10 150 400 3 0.03 53 1 63 30 40 >/dev/null 2>&1 &
cd /WORK/PC-8300012; grep -n -i "VAFQMC" /PAPERS/2612.03996.txt | cut -c1-300 | tail -8
````

### TOOL RESULT  2026-12-26T09:35:59

````
85:MR-nVAFQMC [ 44 ] ,
86:VAFQMC [ 47 , 56 ] ,
144:and MR-nVAFQMC [ 44 ] .
182:statistical uncertainty with the concurrently reported MR-nVAFQMC
````

### TOOL CALL WebSearch  2026-12-26T09:35:59

````
query:
multi-reference neural variational auxiliary-field quantum Monte Carlo Hubbard model stripe arXiv 2026

mode:
standard
````

### TOOL RESULT  2026-12-26T09:36:04

````
Web search results for query: "multi-reference neural variational auxiliary-field quantum Monte Carlo Hubbard model stripe arXiv 2026"

Links: [{"title":"Multi-reference variational states resolve stripe selection and local $d$-wave pairing in the Hubbard model","url":"https://arxiv.org/pdf/2611.16430"},{"title":"Superconductivity in the two-dimensional Hubbard model","url":"https://arxiv.org/html/2511.07566v1"},{"title":"Spin-Projected Variational Auxiliary-Field Quantum Monte Carlo for Strongly Correlated Molecules","url":"https://arxiv.org/pdf/2612.06824"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2604.25775v1"},{"title":"2kq2 5g5q","url":"https://journals.aps.org/prxintelligence/pdf/10.1103/2kq2-5g5q"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2511.07566v1"},{"title":"Solving the Hubbard model with Neural Quantum States","url":"https://arxiv.org/pdf/2507.02644"},{"title":"Solving the Hubbard model with Neural Quantum States","url":"https://arxiv.org/html/2507.02644v1"},{"title":"Stripes in the extended $t-t^\\prime$ Hubbard model: A Variational Monte Carlo analysis","url":"https://arxiv.org/pdf/2111.04623"},{"title":"Solving the Hubbard model with Neural Quantum States","url":"https://arxiv.org/html/2507.02644v2"}]

The search turned up the paper you're looking for: **"Multi-reference variational states resolve stripe selection and local d-wave pairing in the Hubbard model," arXiv:2611.16430**. A reference list in another result credits it to Shang and Yang.

- **Method:** The paper develops MR-nVAFQMC and applies it to the 2D square-lattice t-t'-U Hubbard model on periodic tori. Here we develop multi-reference neural variational auxiliary-field quantum Monte Carlo (MR-nVAFQMC) to study the 2D square-lattice t-t'-U Hubbard Hamiltonian on periodic $L_x \times L_y$ tori.
- **Motivation:** The authors argue that a single-reference state inherits one stripe period and a fixed domain-wall spacing, which stops competing stripe periods from fluctuating coherently within one state. That is the stated reason for using multiple references.
- **Context:** A related 2025 paper (arXiv:2511.07566, Roth, Chen, Sengupta, and Georges) also studies stripes and superconductivity in the Hubbard model with neural quantum states, using Pfaffian-based wavefunctions. It reports a pairing order parameter for a partially filled stripe, in line with the DMRG and CP-AFQMC results of Xu et al.

I only saw the abstract-level excerpts, so I can't confirm the paper's specific numerical results. The arXiv page is the place to check those.


````

### TOOL CALL Bash  2026-12-26T09:36:07

````
command:
cd /WORK/PC-8300012; P=/TOOLS/read_paper.py; python3 -I $P 2611.16430 | tail -20; grep -n -i -E "reference|propagat|layer|sign|variance" /PAPERS/2611.16430.txt | cut -c1-900 | sed -n 5,40p; python3 -I $P 2612.06824 | sed -n 1,14p | cut -c1-1500
````

### TOOL RESULT  2026-12-26T09:36:08

````
## Abstract

Whether stripes compete with $d$-wave superconductivity or promote pairing through fluctuations remains unsettled in the two-dimensional Hubbard model. Using multi-reference neural variational auxiliary-field quantum Monte Carlo (MR-nVAFQMC) at $U/t=8$, we superpose unpaired Slater determinants across stripe periods and domain-wall positions, reaching variational energies competitive with leading benchmarks on periodic lattices up to $32\times32$ sites. For cuprate next-nearest-neighbor hopping ($t'/t=-0.2$), diagonal hopping preserves electron-doped antiferromagnetism while kinetically frustrating hole motion into Yamada stripes with a dome of short-range connected $d$-wave pairing. At $1/8$ hole doping, hole delocalization across antiphase spin boundaries outweighs on-site repulsion, splitting the filled stripes of the pure model into half-filled walls with strong local pairing. Coherently delocalizing shifted walls strongly suppresses static charge modulation yet leaves short-range pairing unchanged, showing that local pairing is intrinsic to half-filled walls rather than driven by stripe fluctuations. Across intervening antiferromagnetic domains, however, pairing correlations become unresolved at one stripe period and beyond. Both parameter transfer to larger lattices without reoptimization and deep benchmark checkpoints retain stripe spin order without resolving long-range pairing, within uncertainties allowing weak superconductivity. Half-filled antiphase walls thus generate local $d$-wave pairs, whereas suppressing static stripe order alone yields no resolved coherence across stripes in the states studied.

Full text source: arxiv html

section headings:
   11: # Multi-reference variational states resolve stripe selection and local $d$-wave pairing in the Hubbard model
   27: ###### Abstract
   31: ## I Introduction
   54: ## II Results
   56: ### II.1 Doping asymmetry, the Yamada relation, and kinetic stabilization of half-filled stripes
   69: ### II.2 Controlled stripe superpositions: pinned and delocalized domain walls pair alike
   81: ### II.3 Ground-state energy benchmarks on large two-dimensional square tori
  162: ### II.4 Directional pairing decay and exploratory transferred-parameter scaling
  174: ## III Method
  176: ### III.1 Multi-reference neural VAFQMC (MR-nVAFQMC) wavefunction
  186: ### III.2 Spin, charge, and connected pairing observables
  222: ## IV Discussion and Conclusion
  230: ## References
33:How unidirectional spin and charge stripes interact with $d$-wave superconductivity has been a central question in the physics of high-$T_{c}$ cuprates for more than three decades [ 1 , 2 , 3 ] . In $\mathrm{La}_{2-x}\mathrm{Sr}_{x}\mathrm{CuO}_{4}$, neutron scattering reveals incommensurate magnetic peaks displaced from $(\pi,\pi)$ by $\epsilon_{\mathrm{spin}}$, which grows approximately linearly with hole concentration ($\epsilon_{\mathrm{spin}}\approx\delta$, the Yamada relation) up to $\delta\approx 1/8$ before saturating at higher doping [ 4 ] . The suppression of bulk superconductivity near $1/8$ doping in $\mathrm{La}_{2-x}\mathrm{Ba}_{x}\mathrm{CuO}_{4}$ is the longstanding $1/8$ anomaly [ 5 ] . In $\mathrm{La}_{1.875}\mathrm{Ba}_{0.125}\mathrm{CuO}_{4}$, static period-four charge order ($\lambda_{c}=4$) and period-eight antiphase spin order ($\lambda_{s}=8$) coexist with a st
37:Determining the 2D zero-field behavior at $\delta=1/8$ with $t^{\prime}\neq 0$ has nonetheless proved delicate because distinct uniform, superconducting-stripe, and non-superconducting-stripe states compete on the milli-$t$ ($10^{-3}t$) energy scale per site and respond sensitively to boundary conditions, applied fields, and variational bias. Combining DMRG with constrained-path AFQMC under twist-averaged boundary conditions and applied pairing fields—taking the thermodynamic limit at fixed pairing field before extrapolating the field to zero—Xu et al. reported $d$-wave superconductivity coexisting with part
[... 16035 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T09:38:34

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
cat >> notes.md <<'E'
- 09:42 Papers: 2611.16430 (MR-nVAFQMC, multi reference + discrete symmetry projection, empirical E(tau)=Einf+a tau^-3), 2612.06824 (spin projected VAFQMC). CITE BOTH.
- PLAN: vp3.cpp = singlet projection by SAMPLING the angle beta at the middle (15 Gauss-Legendre nodes in cos beta: exact for all S <= 28), optional transpose T (index t).
  Estimate of gain: <S^2>/(2 chi N) ~ 2.6/17 t = .0015 to .0024 per site.
E
python3 -I - <<'E'
s=open('out/src/vpq.cpp').read()
i=s.index("struct Sim{");j=s.index("// symmetric average of a parameter-like vector")
sim=r'''// Symmetry projection at the middle: P = sum_k wt_k exp(-i beta_k S_y) (Gauss-Legendre in cos beta, singlet projector) times (1 + chi T)/2, T = transpose.
struct Rot{int K=1;M c,s,w;vector<int>t;};
Rot mkrot(int nb,int chi){Rot r;M J(nb*nb,0.),ev;for(int i=1;i<nb;i++)J[i-1+i*nb]=J[i+(i-1)*nb]=i/sqrt(4.*i*i-1);if(nb>1)eigh(J,ev,nb);else{ev={1.};J={1.};}
 for(int t=0;t<(chi?2:1);t++)for(int i=0;i<nb;i++){r.c.push_back(sqrt(.5*(1+ev[i])));r.s.push_back(sqrt(max(0.,.5*(1-ev[i]))));r.w.push_back(J[i*nb]*J[i*nb]*(chi?0.5*(t?chi:1):1));r.t.push_back(t);}r.K=r.c.size();return r;}
struct Sim{const Ops*o;const Rot*q;int n,T,Me,k=0;mt19937_64 g;uniform_real_distribution<double>u{0,1};vector<signed char>s;
 vector<M>R[2],L[2];M Rm[2],Lm[2],A[2],G,S,Si,X,Y,wk;int sg=1;long acc=0,tot=0;double wrel[64],erel[64],sabs=1;
 // R[f][l]: rows of spin f, all 2Ne columns. block structure: R for l<n and L for l>=n live in columns f*Ne.. only
 int lay(int l){return l<n?l:2*n-1-l;}
 double v(int f,int l,int i){int a=lay(l);return exp((f?-1:1)*o->a[a*N+i]*s[l*N+i])*o->eg[a*N+i];}
 void init(const Ops*op,const Rot*r,uint64_t seed){o=op;q=r;n=o->n;T=2*n;Me=2*Ne;g.seed(seed);s.resize(T*N);for(auto&z:s)z=u(g)<.5?1:-1;for(int f=0;f<2;f++){R[f].assign(T,M(N*Me,0.));L[f].assign(T,M(N*Me,0.));Rm[f].assign(N*Me,0.);Lm[f].assign(N*Me,0.);A[f].assign(N*Me,0.);}
  G.resize(4*N*N);S.resize(Me*Me);Si.resize(Me*Me);X.resize(Me*2*N);Y.resize(Me*2*N);wk.resize(Me*64);k=0;rebuild();}
 void rebuild(){for(int f=0;f<2;f++){fill(R[f][0].begin(),R[f][0].end(),0.);fill(L[f][T-1].begin(),L[f][T-1].end(),0.);memcpy(&R[f][0][f*Ne*N],o->P[f].data(),8*N*Ne);memcpy(&L[f][T-1][f*Ne*N],o->P[f].data(),8*N*Ne);}for(int l=T-1;l>n;l--)dn(l);mkLm();crossdn();for(int l=n-1;l>0;l--)dn(l);}
 void vm(int f,int l,const M&a,M&b,int c0,int nc){double z[256];for(int i=0;i<N;i++)z[i]=v(f,l,i);for(int j=c0;j<c0+nc;j++)for(int i=0;i<N;i++)b[i+j*N]=a[i+j*N]*z[i];}
 void rg(bool blk,int f,int&c0,int&nc){c0=blk?f*Ne:0;nc=blk?Ne:Me;}
 void dn(int l){for(int f=0;f<2;f++){int c0,nc;rg(l>=n,f,c0,nc);vm(f,l,L[f][l],A[f],c0,nc);int h=l>n?2*n-1-l:l-1;mm('N','N',N,nc,N,o->W[f][h].data(),N,&A[f][c0*N],N,&L[f][l-1][c0*N]);}}   // L[l]->L[l-1], l!=n
 void up(int l){for(int f=0;f<2;f++){int c0,nc;rg(l<n,f,c0,nc);vm(f,l,R[f][l],A[f],c0,nc);int h=l<n?l:2*n-2-l;mm('N','N',N,nc,N,o->W[f][h].data(),N,&A[f][c0*N],N,&R[f][l+1][c0*N]);}}       // R[l]->R[l+1], l!=n-1
 void mkRm(){for(int f=0;f<2;f++){vm(f,n-1,R[f][n-1],A[f],f*Ne,Ne);mm('N','N',N,Ne,N,o->W[f][n-1].data(),N,&A[f][f*Ne*N],N,&Rm[f][f*Ne*N]);}}
 void mkLm(){for(int f=0;f<2;f++){vm(f,n,L[f][n],A[f],f*Ne,Ne);mm('N','N',N,Ne,N,o->W[f][n-1].data(),N,&A[f][f*Ne*N],N,&Lm[f][f*Ne*N]);}}
 void rotR(M*D){double c=q->c[k],z=q->s[k];int t=q->t[k];for(int f=0;f<2;f++){const double*a=&Rm[f][f*Ne*N];double*d0=&D[f][f*Ne*N],*d1=&D[1-f][f*Ne*N],y=f?-z:z;for(int j=0;j<Ne;j++)for(int i=0;i<N;i++){double x=a[(t?(i%Lx)*Lx+i/Lx:i)+j*N];d0[i+j*N]=c*x;d1[i+j*N]=y*x;}}}  // U T Rm
 void rotL(M*D){double c=q->c[k],z=q->s[k];int t=q->t[k];for(int f=0;f<2;f++){const double*a=&Lm[f][f*Ne*N];double*d0=&D[f][f*Ne*N],*d1=&D[1-f][f*Ne*N],y=f?z:-z;for(int j=0;j<Ne;j++)for(int i=0;i<N;i++){double x=a[(t?(i%Lx)*Lx+i/Lx:i)+j*N];d0[i+j*N]=c*x;d1[i+j*N]=y*x;}}}  // U^T T Lm
 void crossup(){rotR(A);for(int f=0;f<2;f++)mm('N','N',N,Me,N,o->W[f][n-1].data(),N,A[f].data(),N,R[f][n].data());}
 void crossdn(){rotL(A);for(int f=0;f<2;f++)mm('N','N',N,Me,N,o->W[f][n-1].data(),N,A[f].data(),N,L[f][n-1].data());}
 int inv(M&a){static vector<int>p(512);int info,lw=wk.size();dgetrf_(&Me,&Me,a.data(),&Me,p.data(),&info);int z=1;for(int i=0;i<Me;i++){if(p[i]!=i+1)z=-z;if(a[i+i*Me]<0)z=-z;}dgetri_(&Me,a.data(),&Me,p.data(),wk.data(),&lw,&info);return z;}
 void green(int l){int D=2*N;if(l<n){for(int f=0;f<2;f++){vm(f,l,R[f][l],A[f],f*Ne,Ne);mm('T','N',Me,Ne,N,L[f][l].data(),N,&A[f][f*Ne*N],N,&S[f*Ne*Me]);}Si=S;sg=inv(Si);
   for(int h=0;h<2;h++){mm('N','T',Me,N,Me,Si.data(),Me,L[h][l].data(),N,&X[h*N*Me]);}
   for(int f=0;f<2;f++){double al=1,be=0;dgemm_("N","N",&N,&D,&Ne,&al,&A[f][f*Ne*N],&N,&X[f*Ne],&Me,&be,&G[f*N],&D);}}
  else{for(int f=0;f<2;f++){vm(f,l,R[f][l],A[f],0,Me);double al=1,be=0;dgemm_("T","N",&Ne,&Me,&N,&al,&L[f][l][f*Ne*N],&N,A[f].data(),&N,&be,&S[f*Ne],&Me);}Si=S;sg=inv(Si);double al=1,be=0;
   for(int f=0;f<2;f++){dgemm_("N","N",&N,&Me,&Me,&al,A[f].data(),&N,Si.data(),&Me,&be,&Y[f*N],&D);}
   for(int h=0;h<2;h++)dgemm_("N","T",&D,&N,&Ne,&al,&Y[h*Ne*D],&D,&L[h][l][h*Ne*N],&N,&be,&G[h*N*D],&D);}
  if(q->w[k]<0)sg=-sg;}
 void update(int l){int a=lay(l),D=2*N;double*g_=G.data();for(int i=0;i<N;i++){int z=s[l*N+i];double x=2*o->a[a*N+i]*z,d0=exp(-x)-1,d1=exp(x)-1;int b0=i,b1=N+i;double g00=g_[b0+b0*D],g01=g_[b0+b1*D],g10=g_[b1+b0*D],g11=g_[b1+b1*D];
   double m00=1+d0*g00,m01=d0*g01,m10=d1*g10,m11=1+d1*g11,p=m00*m11-m01*m10;tot++;if(u(g)*(1+fabs(p))<fabs(p)){acc++;if(p<0)sg=-sg;s[l*N+i]=-z;double q00=m11*d0/p,q01=-m01*d1/p,q10=-m10*d0/p,q11=m00*d1/p;
    alignas(64) double C0[512],C1[512],r0[512],r1[512];for(int m=0;m<D;m++){C0[m]=-g_[m+b0*D];C1[m]=-g_[m+b1*D];}C0[b0]+=1;C1[b1]+=1;for(int m=0;m<D;m++){double y=g_[b0+m*D],w=g_[b1+m*D];r0[m]=q00*y+q01*w;r1[m]=q10*y+q11*w;}
    for(int j=0;j<D;j++){double y=r0[j],w=r1[j],*B=g_+j*D;for(int m=0;m<D;m++)B[m]+=C0[m]*y+C1[m]*w;}}}}
 void sweepup(int a,int b){for(int l=a;l<b;l++){green(l);update(l);if(l==n-1)mkRm();else if(l<T-1)up(l);}}
 void sweepdn(int a,int b){for(int l=b-1;l>=a;l--){green(l);update(l);if(l==n)mkLm();else if(l>0)dn(l);}}
 // heat bath over the projection nodes, and node-summed energy estimator. wrel_k = w_k/sum|w|, erel_k = w_k e_k/sum|w|
 void node(int j,const double*B,const double*Hb,double&lg,int&z,double*e,const double*PR){// B: Ne x Ne x4 overlaps [f'][f], L_f'^T T R_f
  double c=q->c[j],si=q->s[j];M&Q=S;auto fillm=[&](const double*b,M&O){for(int h=0;h<2;h++)for(int f=0;f<2;f++){double y=h==f?c:(f?-si:si);const double*x=b+(h*2+f)*Ne*Ne;for(int m=0;m<Ne;m++)for(int i=0;i<Ne;i++)O[h*Ne+i+(f*Ne+m)*Me]=y*x[i+m*Ne];}};
  fillm(B,Q);static vector<int>p(512);int info;dgetrf_(&Me,&Me,Q.data(),&Me,p.data(),&info);lg=0;z=q->w[j]<0?-1:1;for(int i=0;i<Me;i++){double x=Q[i+i*Me];lg+=log(fabs(x)+1e-300);if(x<0)z=-z;if(p[i]!=i+1)z=-z;}lg+=log(fabs(q->w[j]));
  if(!e)return;int lw=wk.size();dgetri_(&Me,Q.data(),&Me,p.data(),wk.data(),&lw,&info);static M H;H.resize(Me*Me);fillm(Hb,H);double kin=0;for(int a=0;a<Me;a++)for(int b=0;b<Me;b++)kin+=Q[a+b*Me]*H[b+a*Me];
  // G[f i, h i] = sum (U T Rm)_{fi,a} Q_{a,b} Lm_{hi,b}, b in block h, a in both blocks
  double dg[2][2][256];static M Z;Z.resize(N*Ne);for(int h=0;h<2;h++)for(int a=0;a<2;a++){double al=1,be=0;dgemm_("N","N",&N,&Ne,&Ne,&al,PR+a*N*Ne,&N,&Q[a*Ne+h*Ne*Me],&Me,&be,Z.data(),&N);double y[256]={0};const double*lm=&Lm[h][h*Ne*N];for(int b=0;b<Ne;b++)for(int i=0;i<N;i++)y[i]+=Z[i+b*N]*lm[i+b*N];
    for(int f=0;f<2;f++){double cf=f==a?c:(a?-si:si);for(int i=0;i<N;i++)dg[f][h][i]=(a?dg[f][h][i]:0)+cf*y[i];}}
  double d=0;for(int i=0;i<N;i++)d+=dg[0][0][i]*dg[1][1][i]-dg[0][1][i]*dg[1][0][i];*e=kin+U*d;}
 void rotupd(bool meas,double&num,double&den){static M B[2],H[2],PR[2],KR;int nt=q->t.back()+1;for(int t=0;t<nt;t++){B[t].resize(4*Ne*Ne);H[t].resize(4*Ne*Ne);PR[t].resize(2*N*Ne);KR.resize(N*Ne);
   for(int f=0;f<2;f++){const double*a=&Rm[f][f*Ne*N];double*d=&PR[t][f*N*Ne];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)d[i+j*N]=a[(t?(i%Lx)*Lx+i/Lx:i)+j*N];if(meas){fill(KR.begin(),KR.end(),0.);for(int j=0;j<Ne;j++)for(auto&b:bd){KR[b.first+j*N]-=d[b.second+j*N];KR[b.second+j*N]-=d[b.first+j*N];}}
    for(int h=0;h<2;h++){mm('T','N',Ne,Ne,N,&Lm[h][h*Ne*N],N,d,N,&B[t][(h*2+f)*Ne*Ne]);if(meas)mm('T','N',Ne,Ne,N,&Lm[h][h*Ne*N],N,KR.data(),N,&H[t][(h*2+f)*Ne*Ne]);}}}
  double lg[64],e[64],mx=-1e300;int z[64];for(int j=0;j<q->K;j++){node(j,B[q->t[j]].data(),H[q->t[j]].data(),lg[j],z[j],meas?&e[j]:nullptr,PR[q->t[j]].data());mx=max(mx,lg[j]);}
  double tot=0;num=den=0;for(int j=0;j<q->K;j++){double w=exp(lg[j]-mx);tot+=w;wrel[j]=z[j]*w;den+=z[j]*w;if(meas)num+=z[j]*w*e[j];}num/=tot;den/=tot;for(int j=0;j<q->K;j++)wrel[j]/=tot;
  double r=u(g)*tot;int j=0;for(;j<q->K-1;j++){r-=exp(lg[j]-mx);if(r<0)break;}k=j;sg=z[j];}
 // gradient sample at the middle for the current node k
 double grad(double Eref,double cut,double*a1,double*a2,double*a3,double&sgn){static M D[2],Q1,Q2,QA,C,Gd,t1,t2,q1,q2,z,VR;int DD=2*N;for(int f=0;f<2;f++)D[f].assign(N*Me,0.);Q1.resize(Me*DD);Q2=Q1;QA=Q1;C.resize(Me*Me);t1.resize(Ne*N);t2=t1;q1=t1;q2=t1;z.resize(N*N);VR.resize(N*Me);double e=0,cl=1;int zz=1;
  for(int side=0;side<2;side++){M*r=side?Lm:Rm;if(side)rotR(D);else rotL(D); // S = D^T r, r block diagonal
   for(int f=0;f<2;f++)mm('T','N',Me,Ne,N,D[f].data(),N,&r[f][f*Ne*N],N,&S[f*Ne*Me]);Si=S;int zs=inv(Si);if(!side){zz=zs*(q->w[k]<0?-1:1);}
   for(int h=0;h<2;h++)mm('N','T',Me,N,Me,Si.data(),Me,D[h].data(),N,&Q1[h*N*Me]);double dg[2][2][256];for(int f=0;f<2;f++)for(int h=0;h<2;h++)for(int i=0;i<N;i++){double x=0;for(int a=0;a<Ne;a++)x+=r[f][i+(f*Ne+a)*N]*Q1[f*Ne+a+(h*N+i)*Me];dg[f][h][i]=x;}
   // QA = Q1 * A, A = K + U diag(G_other) - U offdiag
   fill(QA.begin(),QA.end(),0.);for(int h=0;h<2;h++){for(auto&b:bd){double*x=&QA[(h*N+b.first)*Me],*y=&QA[(h*N+b.second)*Me];const double*xx=&Q1[(h*N+b.second)*Me],*yy=&Q1[(h*N+b.first)*Me];for(int a=0;a<Me;a++){x[a]-=xx[a];y[a]-=yy[a];}}for(int i=0;i<N;i++){double*x=&QA[(h*N+i)*Me];const double*p=&Q1[(h*N+i)*Me],*o_=&Q1[((1-h)*N+i)*Me];double g1=U*dg[1-h][1-h][i],g2=-U*dg[1-h][h][i];for(int a=0;a<Me;a++)x[a]+=g1*p[a]+g2*o_[a];}}
   if(!side){for(int f=0;f<2;f++)for(auto&b:bd){for(int a=0;a<Ne;a++)e-=r[f][b.first+(f*Ne+a)*N]*Q1[f*Ne+a+(f*N+b.second)*Me]+r[f][b.second+(f*Ne+a)*N]*Q1[f*Ne+a+(f*N+b.first)*Me];}for(int i=0;i<N;i++)e+=U*(dg[0][0][i]*dg[1][1][i]-dg[0][1][i]*dg[1][0][i]);cl=min(1.,cut/(fabs(e-Eref)+1e-300));}
   for(int f=0;f<2;f++)mm('N','N',Me,Ne,N,&QA[f*N*Me],Me,&r[f][f*Ne*N],N,&C[f*Ne*Me]);Q2=QA;mm('N','N',Me,DD,Me,C.data(),Me,Q1.data(),Me,Q2.data(),1.,-1.);for(int i=0;i<Me*DD;i++)Q2[i]+=(e-Eref)*Q1[i];
   for(int f=0;f<2;f++){for(int i=0;i<N;i++)for(int a=0;a<Ne;a++){q1[a+i*Ne]=Q1[f*Ne+a+(f*N+i)*Me];q2[a+i*Ne]=Q2[f*Ne+a+(f*N+i)*Me];}
    for(int kk=n-1;kk>=0;kk--){int l=side?T-1-kk:kk;const double*B=side?&L[f][l][f*Ne*N]:&R[f][l][f*Ne*N];double vv[256];for(int i=0;i<N;i++)vv[i]=v(f,l,i);for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[i+j*N]=B[i+j*N]*vv[i];
      size_t w0=2*Ne*N+(size_t)(kk*2+f)*N*N,g0=2*Ne*N+(size_t)n*2*N*N+kk*N;const double*w=o->W[f][kk].data();
      mm('N','N',N,N,Ne,VR.data(),N,q1.data(),Ne,z.data());for(int i=0;i<N*N;i++){a2[w0+i]+=zz*z[i];a3[w0+i]+=z[i];}mm('N','N',N,N,Ne,VR.data(),N,q2.data(),Ne,a1+w0,1.,zz*cl);
      mm('N','N',Ne,N,N,q1.data(),Ne,w,N,t1.data());mm('N','N',Ne,N,N,q2.data(),Ne,w,N,t2.data());
      for(int i=0;i<N;i++){double x1=0,x2=0;for(int j=0;j<Ne;j++){x1+=VR[i+j*N]*t1[j+i*Ne];x2+=VR[i+j*N]*t2[j+i*Ne];}double d=-0.5+(f?-1:1)*s[l*N+i]*o->ap[kk*N+i];a1[g0+i]+=zz*cl*d*x2;a2[g0+i]+=zz*d*x1;a3[g0+i]+=d*x1;}
      for(int i=0;i<N;i++)for(int j=0;j<Ne;j++){q1[j+i*Ne]=t1[j+i*Ne]*vv[i];q2[j+i*Ne]=t2[j+i*Ne]*vv[i];}}
    size_t p0=(size_t)f*Ne*N;for(int i=0;i<Ne*N;i++){a1[p0+i]+=zz*cl*q2[i];a2[p0+i]+=zz*q1[i];a3[p0+i]+=q1[i];}}}
  sgn=zz;return e;}
};
'''
s=s[:i]+sim+s[j:]
s=s.replace("void dgetrs_(","void dgetri_(const int*,double*,const int*,const int*,double*,const int*,int*);\nvoid dgetrs_(")
i=s.index(' if(m=="gchk"){');j=s.index(' if(m=="opt"){')
s=s[:i]+r''' int nb=15,chi=0;if(getenv("NB"))nb=atoi(getenv("NB"));if(getenv("CHI"))chi=atoi(getenv("CHI"));Rot rot=mkrot(nb,chi); // NB = nodes (1: no projection), CHI = 0, 1, -1
 if(m=="gchk"){auto ex=[&](const Par&p,M*g,double&ls,double&e2){Ops o;o.build(p);Sim s;s.init(&o,&rot,1);int b=s.T*N;double Z=0,E=0,Za=0,E2=0,D2=0;size_t len=Acc::len(p.n);M a1(len,0.),a2(len,0.),a3(len,0.);for(long x=0;x<(1L<<b);x++){for(int i=0;i<b;i++)s.s[i]=(x>>i&1)?1:-1;for(int l=0;l<s.n-1;l++)s.up(l);for(int l=s.T-1;l>s.n;l--)s.dn(l);s.mkRm();s.mkLm();
    double num,den;s.rotupd(true,num,den);double wt[64];memcpy(wt,s.wrel,sizeof wt);for(int k=0;k<rot.K;k++){s.k=k;s.rotR(s.A);double w=1;M S(4*Ne*Ne);int Me=2*Ne;fill(S.begin(),S.end(),0.);for(int f=0;f<2;f++)mm('T','N',Me,Me,N,s.Lm[f].data(),N,s.A[f].data(),N,S.data(),1.);int ip[64],info;dgetrf_(&Me,&Me,S.data(),&Me,ip,&info);for(int i=0;i<Me;i++)w*=S[i+i*Me]*(ip[i]!=i+1?-1:1);w*=rot.w[k];if(k==0){double t=fabs(w)/max(1e-300,fabs(wt[0]));E2+=t*num;D2+=t*den;}
     M b1(len,0.),b2(len,0.),b3(len,0.);double sg;double e=s.grad(0,1e300,b1.data(),b2.data(),b3.data(),sg);if(g)for(size_t i=0;i<len;i++){a1[i]+=fabs(w)*b1[i];a2[i]+=fabs(w)*b2[i];a3[i]+=fabs(w)*b3[i];}Z+=w;Za+=fabs(w);E+=w*e;}}
    E/=Z;e2=E2/D2;ls=log(Z/Za);if(g){for(size_t i=0;i<len;i++){a1[i]=(a1[i]-E*a2[i])/Z;a2[i]=a2[i]/Z-a3[i]/Za;}g[0]=chain(o,a1.data());g[1]=chain(o,a2.data());}return E;};
  M g[2];double ls,e2;double E=ex(P,g,ls,e2);printf("E exact enumeration %.10f per site (node sum %.10f), log sign %.6g\n",E/N,e2/N,ls);double worst=0;mt19937_64 r(c>4?atoi(v[4]):3);for(int t=0;t<(c>3?atoi(v[3]):12);t++){size_t i=r()%P.p.size();if(i<(size_t)P.bl()&&i>=(size_t)(NBd+2*N))continue;Par q=P;double h=1e-4,l1,l2;q.p[i]+=h;double e1=ex(q,nullptr,l1,e2);q.p[i]-=2*h;double e3=ex(q,nullptr,l2,e2);double fd=(e1-e3)/2/h,fs=(l1-l2)/2/h;printf("%5zu dE %.7f fd %.7f | dlogs %.7f fd %.7f\n",i,g[0][i],fd,g[1][i],fs);worst=max(worst,max(fabs(fd-g[0][i]),fabs(fs-g[1][i])));}printf("worst %.2e\n",worst);return 0;}
 if(m=="run"){int np=atoi(v[3]);double sec=atof(v[4]);long seed=atol(v[5]);int th=atoi(v[6]);const char*of=v[7];int pb=c>8?atoi(v[8]):50;Ops o;o.build(P);vector<pid_t>kid;FILE*h=fopen(of,"a");setvbuf(h,0,_IOLBF,1<<16);
  for(int w=0;w<np;w++){pid_t p=fork();if(!p){Sim s;s.init(&o,&rot,seed*1000003ULL+w);double t0=now(),x,y;auto sweep=[&](bool me,auto rec){s.sweepup(0,s.n);s.rotupd(me,x,y);if(me)rec();s.crossup();s.sweepup(s.n,s.T);s.sweepdn(s.n,s.T);s.rotupd(me,x,y);if(me)rec();s.crossdn();s.sweepdn(0,s.n);};for(int i=0;i<th;i++)sweep(false,[]{});long b=0;while(1){double a[5]={0,0,0,0,0},sq=0,ma=0;int cnt=0;for(int i=0;i<pb;i++)sweep(true,[&]{a[0]+=x;a[1]+=y;double cb=0;for(int k=0;k<rot.K;k++)cb+=s.wrel[k]*(rot.c[k]*rot.c[k]-rot.s[k]*rot.s[k]);a[2]+=cb;double t=0;for(int k=0;k<rot.K;k++)if(rot.t[k])t+=s.wrel[k];a[3]+=t;a[4]+=y;sq+=x*x;ma=max(ma,fabs(x));cnt++;});
     double el=now()-t0;fprintf(h,"%d %ld %d %.10g %.10g %.10g %.10g %.10g %.6g %.6g %.1f\n",w,b++,cnt,a[1],a[0],a[2],a[4],a[3],sq/cnt,ma,el);if(el+el/b>sec)break;}fflush(h);_exit(0);}kid.push_back(p);}
  for(auto p:kid)waitpid(p,0,0);return 0;}
'''+s[j:]
def rep(a,b):
    global s
    assert a in s,a[:70]
    s=s.replace(a,b,1)
rep("if(!t)s.init(&o,seed*1000003ULL+w);","if(!t)s.init(&o,&rot,seed*1000003ULL+w);")
rep("for(int i=0;i<th;i++){s.sweepup(0,s.T);s.sweepdn(0,s.T);}\n      for(int i=0;i<sw;i++)for(int d=0;d<2;d++){","double q1,q2;for(int i=0;i<th;i++){s.sweepup(0,s.n);s.rotupd(false,q1,q2);s.crossup();s.sweepup(s.n,s.T);s.sweepdn(s.n,s.T);s.rotupd(false,q1,q2);s.crossdn();s.sweepdn(0,s.n);}\n      for(int i=0;i<sw;i++)for(int d=0;d<2;d++){")
a=s.index("if(!d)s.sweepup(0,s.n);else s.sweepdn(s.n-1,s.T);if(d){");b=s.index("double sg;double e=s.grad(er,25.")
s=s[:a]+"if(!d)s.sweepup(0,s.n);else s.sweepdn(s.n,s.T);s.rotupd(false,q1,q2);"+s[b:]
rep("if(!d){for(int f=0;f<2;f++)s.up(f,s.n-1);s.sweepup(s.n,s.T);}else s.sweepdn(0,s.n-1);}","if(!d){s.crossup();s.sweepup(s.n,s.T);}else{s.crossdn();s.sweepdn(0,s.n);}}")
open('out/src/vp3.cpp','w').write(s)
E
g++ -O3 -march=native -ffast-math -o w/vp3 out/src/vp3.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep -E "error|Error" | head
cat w/J.par.res; tail -n 1 w/J.par.log; cat w/H.par.res
````

### TOOL RESULT  2026-12-26T09:38:38

````
cat: w/J.par.res: No such file or directory
 120 E/N -0.69914(0.00277) sign 0.6780 sd(e) 8.12 |g| 5.874 t 157
w/H.par.run sign 0.7359 E -0.69731(0.00053 walkers)(0.00053 bins) S2 3.747 simple -0.69988(0.00405) bins 1375 kurt 3.0
````

### TOOL CALL Bash  2026-12-26T09:38:47

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=SkylakeX
./w/vpq init w/c1.par 2 2 2 8 2 0.6 0.4 0.6 0; ./w/vpq init w/c2.par 2 3 2 8 1 0.4 0.4 0.6 0; ./w/vpq init w/c3.par 2 2 1 8 2 0.6 0.4 0.6 0
# add random layer fields so that nothing is symmetric
python3 -I - <<'E'
import random
random.seed(4)
for q in ('c1','c2','c3'):
    L=open(f'w/{q}.par').read().split('\n');o=[L[0]]
    for l in L[1:]:
        if l.strip(): o.append(' '.join('%.6f'%(float(x)*(1+.1*random.random())+(0.05*random.random())) for x in l.split()))
    open(f'w/{q}.par','w').write('\n'.join(o)+'\n')
E
t(){ rm -f w/$1.$2$3.t; (NB=$2 CHI=$3 timeout 60 ./w/vp3 gchk w/$1.par ${5:-6} | sed -n '1p;$p'); NB=$2 CHI=$3 ./w/vp3 run w/$1.par 1 14 3 50 w/$1.$2$3.t 50; echo "$1 NB $2 CHI $3: $(NS=$4 python3 -I w/pool.py w/$1.$2$3.t)"; }
(t c1 1 0 4 > w/z1)& (t c1 15 0 4 2 >w/z2)& (t c2 15 0 6 > w/z3)& (t c1 5 -1 4 3 >w/z4)& (t c3 7 1 4 4 >w/z5)& (./w/vpq gchk w/c1.par 2 | head -1 >w/z6)& sleep 50; cat w/z[1-6]; cat w/J.par.res
````

### TOOL RESULT  2026-12-26T09:39:37

````
Exit code 1
[1]   Done                    ( t c1 1 0 4 > w/z1 )
[2]   Done                    ( t c1 15 0 4 2 > w/z2 )
[3]   Done                    ( t c2 15 0 6 > w/z3 )
[4]   Done                    ( t c1 5 -1 4 3 > w/z4 )
[5]-  Done                    ( t c3 7 1 4 4 > w/z5 )
[6]+  Done                    ( ./w/vpq gchk w/c1.par 2 | head -1 > w/z6 )
E exact enumeration -0.2280468662 per site (node sum -0.2280468662), log sign -1.20751e-08
worst 1.45e-09
c1 NB 1 CHI 0: w/c1.10.t sign 1.0000 E -0.22780(nan walkers)(0.00019 bins) S2 1.000 simple 0.00000(nan) bins 28473 kurt 188.3
E exact enumeration -0.2492924989 per site (node sum -0.2492924989), log sign -0.0662158
worst 4.56e-10
c1 NB 15 CHI 0: w/c1.150.t sign 0.9353 E -0.24952(nan walkers)(0.00017 bins) S2 0.185 simple 0.00000(nan) bins 10225 kurt 7.2
E exact enumeration -0.6277114907 per site (node sum -0.6277114907), log sign -0.00469763
worst 1.88e-06
c2 NB 15 CHI 0: w/c2.150.t sign 0.9954 E -0.62761(nan walkers)(0.00007 bins) S2 0.033 simple 0.00000(nan) bins 10939 kurt 3.2
E exact enumeration -0.2502512071 per site (node sum -0.2502512071), log sign -0.0669829
worst 2.29e-06
c1 NB 5 CHI -1: w/c1.5-1.t sign 0.9348 E -0.25027(nan walkers)(0.00005 bins) S2 0.184 simple 0.12473(nan) bins 12284 kurt 4.1
E exact enumeration -0.7689260811 per site (node sum -0.7689260811), log sign 0
worst 1.71e-09
c3 NB 7 CHI 1: w/c3.71.t sign 1.0000 E -0.76895(nan walkers)(0.00008 bins) S2 0.000 simple 0.12497(nan) bins 14086 kurt 3.0
E exact enumeration -0.2280468662 per site, log sign -1.20751e-08
cat: w/J.par.res: No such file or directory
````

### TOOL CALL Bash  2026-12-26T09:39:42

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=SkylakeX
r(){ rm -f w/v$1.t; NB=$3 CHI=$4 ./w/vp3 run $2 $5 48 5 30 w/v$1.t 20; echo "$1 $2 NB $3 CHI $4 $(python3 -I w/pool.py w/v$1.t) ms $(awk '{n+=$3;t=$11}END{print 1000*'$5'*t/n}' w/v$1.t)"; }
r 1 w/r1f.par 15 0 7 > w/z1 & r 2 w/E.par 15 0 7 >w/z2 & r 3 w/r1f.par 15 1 3 >w/z3 & r 4 w/r1f.par 15 -1 3 >w/z4 & sleep 54; cat w/z[1-4]; cat w/J.par.res; date -u
````

### TOOL RESULT  2026-12-26T09:40:36

````
[1]   Done                    r 1 w/r1f.par 15 0 7 > w/z1
[2]   Done                    r 2 w/E.par 15 0 7 > w/z2
[3]-  Done                    r 3 w/r1f.par 15 1 3 > w/z3
[4]+  Done                    r 4 w/r1f.par 15 -1 3 > w/z4
1 w/r1f.par NB 15 CHI 0 w/v1.t sign 0.0148 E -0.67223(0.01514 walkers)(0.02188 bins) S2 0.492 simple 0.00000(0.00000) bins 3688 kurt 3.6 ms 2.27766
2 w/E.par NB 15 CHI 0 w/v2.t sign -0.0010 E -0.54166(0.26571 walkers)(0.31340 bins) S2 -1.563 simple -0.00000(0.00000) bins 3086 kurt 80.4 ms 2.72197
3 w/r1f.par NB 15 CHI 1 w/v3.t sign 0.0064 E -0.72443(0.02872 walkers)(0.10981 bins) S2 0.560 simple 0.00596(0.00588) bins 1139 kurt 3.0 ms 3.16067
4 w/r1f.par NB 15 CHI -1 w/v4.t sign 0.0015 E -0.75467(1.10350 walkers)(0.54069 bins) S2 0.784 simple -0.02460(0.22664) bins 1145 kurt 2.9 ms 3.13755
w/J.par.run sign 0.6709 E -0.69795(0.00026 walkers)(0.00035 bins) S2 3.001 simple -0.69857(0.00283) bins 3891 kurt 3.1
Sat Dec 26 09:40:36 UTC 2026
````

### TOOL CALL Bash  2026-12-26T09:41:34

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=SkylakeX
cat >> notes.md <<'E'
- 09:41 vp3 (singlet projection by sampling) verified against enumeration on 3 small cases, but on 8x8 sign .86 -> .015 (r1f), 0 (E). DEAD END. H (bond layers) -0.6973(5) s .74: no help. J (mu .03) -0.6980(4) s .67: no help.
- Next: other magnetic patterns (K1 Neel D4, K2 two walls sym 5, K3 random sym 0) with 5 layers, mask 63.
E
sed -i 's/if(sym==1&&(t&2))z=-z;/if(sym==1\&\&(t\&2))z=-z;if(sym==5\&\&((t\&1)!=((t>>1)\&1)))z=-z;/; s/if(sym>=2&&((t&1)/if((sym==2||sym==3)\&\&((t\&1)/; s/(sym>=3?0:w\*sm\[t\])/((sym==3||sym==4)?0:w*sm[t])/; s/4 D2 with m=0/4 D2 with m=0, 5 D2 with Rx,Ry odd in m (even number of walls)/' out/src/vpq.cpp
g++ -O3 -march=native -ffast-math -o w/vpq7 out/src/vpq.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep error; sed 's/vpq5 /vpq7 /g' w/go5.sh > w/go7.sh
python3 -I - <<'E'
import numpy as np
L=open('w/r1f.par').read().split('\n');n=int(L[0].split()[4]);P=np.array([[float(x) for x in l.split()] for l in L[1:n+2]])
rng=np.random.default_rng(8);NB=112
def mk(fn,m,rho,rand=0):
    Q=P.copy()
    for k in range(n+1):
        Q[k,:NB]=P[k,:NB].mean(); Q[k,NB:NB+128]=0
        if k: Q[k,NB+128:]=P[k,NB+128:].mean()
    Q[0,NB:NB+64]=rho.ravel();Q[0,NB+64:NB+128]=m.ravel()
    open(fn,'w').write(L[0]+'\n'+'\n'.join(' '.join('%.8g'%x for x in q) for q in Q)+'\n')
y,x=np.mgrid[0:8,0:8];st=(-1.)**(x+y)
r=np.maximum(abs(x-3.5),abs(y-3.5))
mk('w/k1.par',.35*st*np.where(r>3,.6,1),np.where(r>3,-.2,0.))
w=np.tanh((x-1.8)/.8)*np.tanh((x-5.2)/.8)
mk('w/k2.par',.35*st*w,-.2*abs(w))
mk('w/k3.par',.25*rng.normal(size=(8,8)),.2*rng.normal(size=(8,8)))
E
i=0; for c in "k1 K1 2" "k2 K2 5" "k3 K3 0"; do set -- $c; i=$((i+1)); nohup setsid bash w/go7.sh w/$1.par w/$2.par 6 160 250 4 0.05 6$i $3 63 30 40 >/dev/null 2>&1 & done; sleep 45; tail -qn1 w/K?.par.log
````

### TOOL RESULT  2026-12-26T09:42:23

````
[1]   Done                    nohup setsid bash w/go7.sh w/$1.par w/$2.par 6 160 250 4 0.05 6$i $3 63 30 40 > /dev/null 2>&1
[2]-  Done                    nohup setsid bash w/go7.sh w/$1.par w/$2.par 6 160 250 4 0.05 6$i $3 63 30 40 > /dev/null 2>&1
[3]+  Done                    nohup setsid bash w/go7.sh w/$1.par w/$2.par 6 160 250 4 0.05 6$i $3 63 30 40 > /dev/null 2>&1
  55 E/N -0.69264(0.00363) sign 0.8040 sd(e) 8.28 |g| 3.980 t 41
  60 E/N -0.68664(0.00336) sign 0.7640 sd(e) 8.66 |g| 6.392 t 44
  55 E/N -0.69523(0.00475) sign 0.8060 sd(e) 7.90 |g| 9.261 t 42
````

### TOOL CALL Bash  2026-12-26T09:42:33

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=SkylakeX
python3 -I - <<'E'
s=open('out/src/vp3.cpp').read()
s=s.replace("Rot rot=mkrot(nb,chi);","Rot rot=mkrot(nb,chi);if(getenv(\"FLIP\")){int nt=chi?2:1;rot=Rot();double z=atof(getenv(\"FLIP\"));for(int t=0;t<nt;t++)for(int i=0;i<2;i++){rot.c.push_back(i?0:1);rot.s.push_back(i?1:0);rot.w.push_back((i?z:1)*(t?chi:1)/(2.*nt));rot.t.push_back(t);}rot.K=2*nt;}")
s=s.replace("(1: no projection), CHI = 0, 1, -1","(1: no projection), CHI = 0, 1, -1, FLIP = +-1: only the spin flip exp(-i pi Sy)")
open('out/src/vp3.cpp','w').write(s)
E
g++ -O3 -march=native -ffast-math -o w/vp3 out/src/vp3.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep error
FLIP=1 CHI=1 ./w/vp3 gchk w/c1.par 1 | sed -n '1p;$p'
r(){ rm -f w/v$1.t; FLIP=$3 CHI=$4 ./w/vp3 run $2 1 45 5 30 w/v$1.t 20; echo "$1 $2 F $3 CHI $4 $(python3 -I w/pool.py w/v$1.t) Tfrac $(awk '{a+=$8;b+=$4}END{print a/b}' w/v$1.t)"; }
r 1 w/r1f.par 1 0 > w/z1 & r 2 w/r1f.par 1 1 >w/z2 & sleep 48; cat w/z1 w/z2; tail -qn1 w/K?.par.log
````

### TOOL RESULT  2026-12-26T09:43:29

````
E exact enumeration 0.3852453257 per site (node sum 0.3852453257), log sign -6.50141
worst 1.24e-08
[1]-  Done                    r 1 w/r1f.par 1 0 > w/z1
[2]+  Done                    r 2 w/r1f.par 1 1 > w/z2
1 w/r1f.par F 1 CHI 0 w/v1.t sign 0.8627 E -0.69685(nan walkers)(0.00097 bins) S2 1.000 simple 0.00000(nan) bins 717 kurt 3.8 Tfrac 0
2 w/r1f.par F 1 CHI 1 w/v2.t sign 0.7919 E -0.69717(nan walkers)(0.00122 bins) S2 1.000 simple 0.00402(nan) bins 618 kurt 11.2 Tfrac 0.257028
 145 E/N -0.69802(0.00188) sign 0.7293 sd(e) 8.21 |g| 4.423 t 108
 150 E/N -0.69944(0.00320) sign 0.7253 sd(e) 8.11 |g| 5.181 t 109
 145 E/N -0.69587(0.00275) sign 0.7713 sd(e) 7.69 |g| 8.721 t 109
````

### TOOL CALL Bash  2026-12-26T09:44:13

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=SkylakeX
python3 -I - <<'E'
s=open('out/src/vp3.cpp').read()
s=s.replace(" if(m==\"gchk\"){auto ex"," if(getenv(\"BETA\")){double b=atof(getenv(\"BETA\"));rot=Rot();rot.c={cos(b/2)};rot.s={sin(b/2)};rot.w={1};rot.t={0};}\n if(m==\"gchk\"){auto ex",1)
s=s.replace("FLIP = +-1: only","BETA = one fixed angle, FLIP = +-1: only")
open('out/src/vp3.cpp','w').write(s)
E
g++ -O3 -march=native -ffast-math -o w/vp3 out/src/vp3.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep error
for b in 0.15 0.3 0.45 0.6 0.8 1.0; do (rm -f w/be$b.t; BETA=$b ./w/vp3 run w/r1f.par 3 45 5 50 w/be$b.t 20; echo "$b $(python3 -I w/pool.py w/be$b.t)")& done; sleep 49; cat w/K?.par.res
````

### TOOL RESULT  2026-12-26T09:45:06

````
0.6 w/be0.6.t sign 0.1462 E -0.70226(0.00348 walkers)(0.00295 bins) S2 0.825 simple 0.00000(0.00000) bins 2187 kurt 5.4
1.0 w/be1.0.t sign 0.0157 E -0.72223(0.04539 walkers)(0.03813 bins) S2 0.540 simple 0.00000(0.00000) bins 2198 kurt 20.7
0.15 w/be0.15.t sign 0.8012 E -0.69763(0.00059 walkers)(0.00060 bins) S2 0.989 simple 0.00000(0.00000) bins 2240 kurt 7.0
0.3 w/be0.3.t sign 0.5647 E -0.69671(0.00118 walkers)(0.00085 bins) S2 0.955 simple 0.00000(0.00000) bins 2184 kurt 10.8
0.8 w/be0.8.t sign 0.0488 E -0.69091(0.00457 walkers)(0.00964 bins) S2 0.697 simple 0.00000(0.00000) bins 2181 kurt 31.6
0.45 w/be0.45.t sign 0.3115 E -0.69596(0.00061 walkers)(0.00139 bins) S2 0.900 simple 0.00000(0.00000) bins 2209 kurt 7.2
[1]   Done                    ( rm -f w/be$b.t; BETA=$b ./w/vp3 run w/r1f.par 3 45 5 50 w/be$b.t 20; echo "$b $(python3 -I w/pool.py w/be$b.t)" )
[2]   Done                    ( rm -f w/be$b.t; BETA=$b ./w/vp3 run w/r1f.par 3 45 5 50 w/be$b.t 20; echo "$b $(python3 -I w/pool.py w/be$b.t)" )
[3]   Done                    ( rm -f w/be$b.t; BETA=$b ./w/vp3 run w/r1f.par 3 45 5 50 w/be$b.t 20; echo "$b $(python3 -I w/pool.py w/be$b.t)" )
[4]   Done                    ( rm -f w/be$b.t; BETA=$b ./w/vp3 run w/r1f.par 3 45 5 50 w/be$b.t 20; echo "$b $(python3 -I w/pool.py w/be$b.t)" )
[5]-  Done                    ( rm -f w/be$b.t; BETA=$b ./w/vp3 run w/r1f.par 3 45 5 50 w/be$b.t 20; echo "$b $(python3 -I w/pool.py w/be$b.t)" )
[6]+  Done                    ( rm -f w/be$b.t; BETA=$b ./w/vp3 run w/r1f.par 3 45 5 50 w/be$b.t 20; echo "$b $(python3 -I w/pool.py w/be$b.t)" )
w/K1.par.run sign 0.7298 E -0.69419(0.00013 walkers)(0.00036 bins) S2 0.090 simple -0.69653(0.00223) bins 2636 kurt 2.9
w/K2.par.run sign 0.7249 E -0.69515(0.00055 walkers)(0.00036 bins) S2 0.036 simple -0.69875(0.00290) bins 2686 kurt 3.1
w/K3.par.run sign 0.7781 E -0.69323(0.00041 walkers)(0.00034 bins) S2 0.828 simple -0.69289(0.00379) bins 2657 kurt 3.1
````

### TOOL CALL Bash  2026-12-26T09:46:06

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=SkylakeX
cat >> notes.md <<'E'
- Patterns: K1 Neel -0.6942(4) s .73, K2 two walls -0.6952(4) s .72, K3 random -0.6932(3) s .78. All worse than the single stripe (-0.697, s .86).
- vp3 at fixed beta: ln sign = -.15 - 4.9 beta^2. Partial spin projection also useless. Spin flip partner: overlap ~ 0.
- Test: SU(2) invariant charge HS (complex fields): out/src/vpc.cpp. e^{-gD}=e^{-g(n-1)/2} (1/2) sum_s e^{i a s (n-1)}, cos a = e^{-g/2}. Needs layers without m fields (use p1.par).
E
python3 -I - <<'E'
s=open('out/src/vpq.cpp').read()
i=s.index("struct Acc{");head=s[:i]
head=head.replace("#include <cstdio>","#include <complex>\n#include <cstdio>",1).replace('extern "C"{','typedef complex<double> cd;typedef vector<cd> CM;\nextern "C"{void zgemm_(const char*,const char*,const int*,const int*,const int*,const cd*,const cd*,const int*,const cd*,const int*,const cd*,cd*,const int*);\nvoid zgetrf_(const int*,const int*,cd*,const int*,int*,int*);\nvoid zgetri_(const int*,cd*,const int*,const int*,cd*,const int*,int*);\n',1)
head=head[:head.index("// modes:")].replace("// Variational projector","// TEST PROGRAM (charge channel, SU(2) invariant complex fields, singlet projection). Variational projector",1).rstrip()+"\n// usage: vpc IN nproc seconds seed OUT beta (beta < 0: singlet projection, 15 nodes)\n"+head[head.index("#include <complex>"):]
body=r'''static inline void zm(char ta,char tb,int m,int n,int k,const cd*A,int la,const cd*B,int lb,cd*C,int lc){cd o=1,z=0;zgemm_(&ta,&tb,&m,&n,&k,&o,A,&la,B,&lb,&z,C,&lc);}
struct Sim{Ops*o;int n,T,Me,D,k=0;mt19937_64 g;uniform_real_distribution<double>u{0,1};vector<signed char>s;vector<CM>R,L;vector<CM>W[2];CM Wm[2],Rm,Lm,A,G,S,X,wk;cd ph=1;vector<double>c,z,w;vector<double>a;
 int lay(int l){return l<n?l:2*n-1-l;}
 cd v(int l,int i){int q=lay(l);double gg=-2*log(o->eg[q*N+i]);return exp(cd(-gg/2,a[q*N+i]*s[l*N+i]));}
 void init(Ops*op,uint64_t seed,double beta){o=op;n=o->n;T=2*n;Me=2*Ne;D=2*N;g.seed(seed);s.resize(T*N);for(auto&q:s)q=u(g)<.5?1:-1;a.resize(n*N);for(int i=0;i<n*N;i++)a[i]=acos(o->eg[i]);R.assign(T,CM(D*Me));L=R;Rm.resize(D*Me);Lm=Rm;A=Rm;G.resize(D*D);S.resize(Me*Me);X.resize(D*Me);wk.resize(Me*64);
  for(int f=0;f<2;f++){W[f].resize(n);for(int l=0;l<n;l++)W[f][l].assign(o->W[f][l].begin(),o->W[f][l].end());for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)R[0][f*N+i+(f*Ne+j)*D]=L[T-1][f*N+i+(f*Ne+j)*D]=o->P[f][i+j*N];}
  if(beta>=0){c={cos(beta/2)};z={sin(beta/2)};w={1};}else{int nb=15;M J(nb*nb,0.),ev;for(int i=1;i<nb;i++)J[i-1+i*nb]=J[i+(i-1)*nb]=i/sqrt(4.*i*i-1);eigh(J,ev,nb);for(int i=0;i<nb;i++){c.push_back(sqrt(.5*(1+ev[i])));z.push_back(sqrt(.5*(1-ev[i])));w.push_back(J[i*nb]*J[i*nb]);}k=nb-1;}
  for(int l=T-1;l>n;l--)dn(l);mk(L[n],n,Lm);crossdn();for(int l=n-1;l>0;l--)dn(l);}
 void app(const CM&B,int l,int h,CM&C){for(int i=0;i<N;i++){cd y=v(l,i);for(int f=0;f<2;f++)for(int j=0;j<Me;j++)A[f*N+i+j*D]=B[f*N+i+j*D]*y;}for(int f=0;f<2;f++)zm('N','N',N,Me,N,W[f][h].data(),N,&A[f*N],D,&C[f*N],D);}
 void dn(int l){app(L[l],l,l>n?2*n-1-l:l-1,L[l-1]);}
 void up(int l){app(R[l],l,l<n?l:2*n-2-l,R[l+1]);}
 void mk(const CM&B,int l,CM&C){app(B,l,n-1,C);}
 void rot(const CM&B,double si,CM&C){for(int j=0;j<Me;j++)for(int i=0;i<N;i++){cd x=B[i+j*D],y=B[N+i+j*D];C[i+j*D]=c[k]*x-si*y;C[N+i+j*D]=si*x+c[k]*y;}}
 void crossup(){rot(Rm,z[k],X);for(int f=0;f<2;f++)zm('N','N',N,Me,N,W[f][n-1].data(),N,&X[f*N],D,&R[n][f*N],D);}
 void crossdn(){rot(Lm,-z[k],X);for(int f=0;f<2;f++)zm('N','N',N,Me,N,W[f][n-1].data(),N,&X[f*N],D,&L[n-1][f*N],D);}
 cd inv(CM&B,double&lg){int p[512],info,lw=wk.size();zgetrf_(&Me,&Me,B.data(),&Me,p,&info);cd r=1;lg=0;for(int i=0;i<Me;i++){cd x=B[i+i*Me];double m=abs(x)+1e-300;lg+=log(m);r*=x/m;if(p[i]!=i+1)r=-r;}zgetri_(&Me,B.data(),&Me,p,wk.data(),&lw,&info);for(int l=0;l<T;l++)for(int i=0;i<N;i++)r*=exp(cd(0,-a[lay(l)*N+i]*s[l*N+i]));return r;}
 cd gf(const CM&r,const CM&l,double&lg){zm('T','N',Me,Me,D,l.data(),D,r.data(),D,S.data(),Me);cd p=inv(S,lg);zm('N','N',D,Me,Me,r.data(),D,S.data(),Me,X.data(),D);zm('N','T',D,D,Me,X.data(),D,l.data(),D,G.data(),D);return p;}
 void green(int l){for(int i=0;i<N;i++){cd y=v(l,i);for(int f=0;f<2;f++)for(int j=0;j<Me;j++)A[f*N+i+j*D]=R[l][f*N+i+j*D]*y;}double lg;ph=gf(A,L[l],lg);}
 void update(int l){int q=lay(l);cd*h=G.data();for(int i=0;i<N;i++){double x=2*a[q*N+i]*s[l*N+i];cd d=exp(cd(0,-x))-1.;int b0=i,b1=N+i;cd g00=h[b0+b0*D],g01=h[b0+b1*D],g10=h[b1+b0*D],g11=h[b1+b1*D],m00=1.+d*g00,m01=d*g01,m10=d*g10,m11=1.+d*g11,p=m00*m11-m01*m10,pp=p*exp(cd(0,x));double y=abs(pp);
   if(u(g)*(1+y)<y){ph*=pp/y;s[l*N+i]*=-1;cd q00=m11*d/p,q01=-m01*d/p,q10=-m10*d/p,q11=m00*d/p,C0[256],C1[256],r0[256],r1[256];for(int m=0;m<D;m++){C0[m]=-h[m+b0*D];C1[m]=-h[m+b1*D];}C0[b0]+=1;C1[b1]+=1;for(int m=0;m<D;m++){cd e=h[b0+m*D],f=h[b1+m*D];r0[m]=q00*e+q01*f;r1[m]=q10*e+q11*f;}for(int j=0;j<D;j++)for(int m=0;m<D;m++)h[m+j*D]+=C0[m]*r0[j]+C1[m]*r1[j];}}}
 void su(int b,int e){for(int l=b;l<e;l++){green(l);update(l);if(l==n-1)mk(R[l],l,Rm);else if(l<T-1)up(l);}}
 void sd(int b,int e){for(int l=e-1;l>=b;l--){green(l);update(l);if(l==n)mk(L[l],l,Lm);else if(l>0)dn(l);}}
 void nodes(cd&num,cd&den,cd&mb){int K=c.size();double lg[64],mx=-1e300;cd p[64],e[64];for(k=0;k<K;k++){rot(Rm,z[k],A);p[k]=gf(A,Lm,lg[k]);lg[k]+=log(w[k]);mx=max(mx,lg[k]);cd t=0;for(auto&b:bd)for(int f=0;f<2;f++)t-=G[f*N+b.first+(f*N+b.second)*D]+G[f*N+b.second+(f*N+b.first)*D];for(int i=0;i<N;i++)t+=U*(G[i+i*D]*G[N+i+(N+i)*D]-G[i+(N+i)*D]*G[N+i+i*D]);e[k]=t;}
  double t=0;num=den=mb=0;for(k=0;k<K;k++){double y=exp(lg[k]-mx);t+=y;num+=y*p[k]*e[k];den+=y*p[k];mb+=y*p[k]*(c[k]*c[k]-z[k]*z[k]);}num/=t;den/=t;mb/=t;double r=u(g)*t;for(k=0;k<K-1;k++){r-=exp(lg[k]-mx);if(r<0)break;}}
};
double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
int main(int c,char**v){Par P;if(!rd(v[1],P))return 1;int np=atoi(v[2]);double sec=atof(v[3]);long seed=atol(v[4]);double beta=atof(v[6]);Ops o;o.build(P);FILE*h=fopen(v[5],"w");setvbuf(h,0,_IOLBF,1<<16);
 for(int w=0;w<np;w++)if(!fork()){Sim s;s.init(&o,seed*1000003ULL+w,beta);double t0=now();long b=0;for(int it=-1;;it++){cd a0=0,a1=0,a2=0,x,y,m;int cnt=0;for(int i=0;i<10;i++){s.su(0,s.n);s.nodes(x,y,m);a0+=x;a1+=y;a2+=m;s.crossup();s.su(s.n,s.T);s.sd(s.n,s.T);s.nodes(x,y,m);a0+=x;a1+=y;a2+=m;s.crossdn();s.sd(0,s.n);cnt+=2;}if(it<0)continue;double el=now()-t0;fprintf(h,"%d %ld %d %.10g %.10g %.10g %.10g 0 0 0 %.1f\n",w,b++,cnt,a1.real(),a0.real(),a2.real(),a1.real(),el);if(el>sec)break;}fflush(h);_exit(0);}
 while(wait(0)>0);return 0;}
'''
open('out/src/vpc.cpp','w').write(head+body)
E
g++ -O3 -march=native -ffast-math -o w/vpc out/src/vpc.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep -E "error" | head
./w/vpq init w/d1.par 2 3 2 8 2 0.6 0.4 0.6 0
t(){ ./w/vpc w/d1.par 1 10 3 w/$1.t $2; echo "small beta $2 $(NS=6 python3 -I w/pool.py w/$1.t)"; }
(t d1a 0 >w/z1)& (t d1b -1 >w/z2)& (NB=15 ./w/vp3 run w/d1.par 1 10 3 50 w/d1c.t 50;echo "vp3 NB15 $(NS=6 python3 -I w/pool.py w/d1c.t)">w/z3)& (NB=1 ./w/vp3 run w/d1.par 1 10 3 50 w/d1d.t 50;echo "vp3 NB1 $(NS=6 python3 -I w/pool.py w/d1d.t)">w/z4)&
for b in 0 0.5 1.0 -1; do (./w/vpc w/p1.par 3 45 3 w/cc$b.t $b; echo "8x8 p1 beta $b $(python3 -I w/pool.py w/cc$b.t)">w/zz$b)& done; sleep 52; cat w/z[1-4] w/zz*
````

### TOOL RESULT  2026-12-26T09:47:00

````
[1]   Done                    ( t d1a 0 > w/z1 )
[2]   Done                    ( t d1b -1 > w/z2 )
[3]   Done                    ( NB=15 ./w/vp3 run w/d1.par 1 10 3 50 w/d1c.t 50; echo "vp3 NB15 $(NS=6 python3 -I w/pool.py w/d1c.t)" > w/z3 )
[4]   Done                    ( NB=1 ./w/vp3 run w/d1.par 1 10 3 50 w/d1d.t 50; echo "vp3 NB1 $(NS=6 python3 -I w/pool.py w/d1d.t)" > w/z4 )
[5]   Done                    ( ./w/vpc w/p1.par 3 45 3 w/cc$b.t $b; echo "8x8 p1 beta $b $(python3 -I w/pool.py w/cc$b.t)" > w/zz$b )
[6]   Done                    ( ./w/vpc w/p1.par 3 45 3 w/cc$b.t $b; echo "8x8 p1 beta $b $(python3 -I w/pool.py w/cc$b.t)" > w/zz$b )
[7]-  Done                    ( ./w/vpc w/p1.par 3 45 3 w/cc$b.t $b; echo "8x8 p1 beta $b $(python3 -I w/pool.py w/cc$b.t)" > w/zz$b )
[8]+  Done                    ( ./w/vpc w/p1.par 3 45 3 w/cc$b.t $b; echo "8x8 p1 beta $b $(python3 -I w/pool.py w/cc$b.t)" > w/zz$b )
small beta 0 w/d1a.t sign 0.0005 E 0.88968(nan walkers)(2.86119 bins) S2 1.000 simple 0.00000(nan) bins 35523 kurt 14.6
small beta -1 w/d1b.t sign 0.0012 E -1.12153(nan walkers)(2.17679 bins) S2 0.084 simple 0.00000(nan) bins 13480 kurt 4.2
vp3 NB15 w/d1c.t sign 0.9579 E -0.73454(nan walkers)(0.00021 bins) S2 0.027 simple 0.00000(nan) bins 6620 kurt 3.2
vp3 NB1 w/d1d.t sign 0.9728 E -0.72306(nan walkers)(0.00116 bins) S2 1.000 simple 0.00000(nan) bins 16654 kurt 15608.3
8x8 p1 beta -1 w/cc-1.t sign -0.0021 E -4.06869(5.36033 walkers)(14.63670 bins) S2 0.620 simple -0.00000(0.00000) bins 482 kurt 3.5
8x8 p1 beta 0 w/cc0.t sign 0.0093 E 0.33952(1.14956 walkers)(0.41327 bins) S2 1.000 simple 0.00000(0.00000) bins 821 kurt 4.7
8x8 p1 beta 0.5 w/cc0.5.t sign 0.0036 E -2.09685(6.44398 walkers)(3.50140 bins) S2 0.878 simple 0.00000(0.00000) bins 796 kurt 2.9
8x8 p1 beta 1.0 w/cc1.0.t sign -0.0036 E 1.81030(3.07794 walkers)(2.89032 bins) S2 0.540 simple -0.00000(0.00000) bins 822 kurt 3.5
````

### TOOL CALL Bash  2026-12-26T09:47:14

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=SkylakeX
cat >> notes.md <<'E'
- 09:50 vpc (charge HS): phase averages to 0 even on 2x3 (each non singly occupied site-slice costs e^{-g/2}). DEAD END. No spin projection possible.
- Now: E(Theta) of E.par with +1,+2 layers of dt .2 (E_2a, E_2b) to see the slope.
E
grep -E "^layer" w/E.par.log; for k in 1 2; do python3 -I w/ext.py w/E.par w/E2$k.par $k 0.2; done
m(){ rm -f $1.t; ./w/vpq7 run $1 $2 $3 80 50 $1.t 50; python3 -I w/pool.py $1.t; }
nohup setsid bash -c "$(declare -f m); m w/E21.par 6 170 > w/e21.res" >/dev/null 2>&1 &
nohup setsid bash -c "$(declare -f m); m w/E22.par 14 170 > w/e22.res" >/dev/null 2>&1 &
sleep 2; echo started
````

### TOOL RESULT  2026-12-26T09:47:16

````
layer 1 hop 0.0908 g 1.0631
layer 2 hop 0.1022 g 1.0194
layer 3 hop 0.0970 g 0.8688
layer 4 hop 0.1116 g 0.9411
layer 5 hop 0.1113 g 0.9412
layer 6 hop 0.0417 g 0.8057
[1]-  Done                    nohup setsid bash -c "$(declare -f m); m w/E21.par 6 170 > w/e21.res" > /dev/null 2>&1
[2]+  Done                    nohup setsid bash -c "$(declare -f m); m w/E22.par 14 170 > w/e22.res" > /dev/null 2>&1
started
````

### TOOL CALL Bash  2026-12-26T09:48:43

````
command:
cd /WORK/PC-8300012; cat > out/src/fast.cpp <<'E'
// Fast sampler for fixed states written by vpq.cpp. Same state, same estimator, lattice size fixed at compile time.
// build: g++ -O3 -march=native -mprefer-vector-width=512 -ffast-math -DLX=8 -DLY=8 -DNE=28 -o fast fast.cpp -lopenblas (LAPACK dsyev only)
// usage: fast PARAMS nproc seconds seed therm OUT sweeps_per_bin
// Output line: walker bin count sum(den) sum(num) sum(docc) sum(sign) 0 mean(num^2) max|num| seconds.   E = sum(num)/sum(den).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <random>
#include <chrono>
#include <algorithm>
#include <unistd.h>
#include <sys/wait.h>
using namespace std;
extern "C" void dsyev_(const char*,const char*,const int*,double*,const int*,double*,double*,const int*,int*);
#ifndef LX
#define LX 8
#define LY 8
#define NE 28
#endif
const int N=LX*LY,Ne=NE,ND=(N+7)/8*8,EP=(Ne+7)/8*8; // padded leading dimensions
typedef double v8 __attribute__((vector_size(64)));typedef double v8u __attribute__((vector_size(64),aligned(8)));
struct alignas(64) MG{double a[ND*N];};struct alignas(64) MR{double a[ND*Ne];};struct alignas(64) ML{double a[EP*N];};struct alignas(64) MS{double a[EP*Ne];};
// C(8*R x nc) = A(8*R x K) * B(K x nc), leading dimensions 8R for A and C, lb for B
template<int R,int K>static inline __attribute__((always_inline)) void gemm(const double*__restrict A,const double*__restrict B,int lb,double*__restrict C,int nc){const int J=R>=8?3:(R>=4?6:8);int j=0;
 for(;j+J<=nc;j+=J){v8 c[J][R];for(int x=0;x<J;x++)for(int r=0;r<R;r++)c[x][r]=v8{};const v8*a=(const v8*)A;for(int k=0;k<K;k++,a+=R)for(int x=0;x<J;x++){double y=B[k+(j+x)*lb];v8 b=v8{}+y;for(int r=0;r<R;r++)c[x][r]+=a[r]*b;}for(int x=0;x<J;x++)for(int r=0;r<R;r++)((v8*)(C+(j+x)*8*R))[r]=c[x][r];}
 for(;j<nc;j++){v8 c[R];for(int r=0;r<R;r++)c[r]=v8{};const v8*a=(const v8*)A;for(int k=0;k<K;k++,a+=R){v8 b=v8{}+B[k+j*lb];for(int r=0;r<R;r++)c[r]+=a[r]*b;}for(int r=0;r<R;r++)((v8*)(C+j*8*R))[r]=c[r];}}
// in-place inverse, Gauss-Jordan with column pivoting, returns sign of det
static int inv(double*S){int sw[Ne],z=1;for(int p=0;p<Ne;p++){int q=p;double m=fabs(S[p+p*EP]);for(int j=p+1;j<Ne;j++){double x=fabs(S[p+j*EP]);if(x>m){m=x;q=j;}}sw[p]=q;if(q!=p){z=-z;for(int i=0;i<EP;i++)swap(S[i+p*EP],S[i+q*EP]);}
  double pv=S[p+p*EP];if(pv<0)z=-z;double d=1/pv;double*cp=S+p*EP;for(int i=0;i<EP;i++)cp[i]*=d;cp[p]=d;for(int j=0;j<Ne;j++)if(j!=p){double*cj=S+j*EP,f=cj[p];cj[p]=0;for(int i=0;i<EP;i++)cj[i]-=f*cp[i];}}
 for(int p=Ne-1;p>=0;p--)if(sw[p]!=p)for(int j=0;j<Ne;j++)swap(S[p+j*EP],S[sw[p]+j*EP]);return z;}
int n,T;double U;vector<pair<int,int>>bd;typedef vector<double>M;
struct Layer{M W[2],Wi[2];double a[N],eg[N];};vector<Layer>Ly_;M P[2],Wmid[2];
void eigh(M&v,M&e){e.resize(N);M w(1<<14);int lw=1<<14,info,nn=N;dsyev_("V","U",&nn,v.data(),&nn,e.data(),w.data(),&lw,&info);}
bool load(const char*f){FILE*h=fopen(f,"r");if(!h)return false;int lx,ly,ne;if(fscanf(h,"%d %d %d %lf %d",&lx,&ly,&ne,&U,&n)!=5||lx!=LX||ly!=LY||ne!=NE){puts("size mismatch");return false;}T=2*n;
 for(int y=0;y<LY;y++)for(int x=0;x<LX;x++){int i=x+LX*y;if(x+1<LX)bd.push_back({i,i+1});if(y+1<LY)bd.push_back({i,i+LX});}int B=bd.size();Ly_.resize(n);
 for(int k=0;k<=n;k++){M p(B+3*N);for(auto&x:p)if(fscanf(h,"%lf",&x)!=1)return false;for(int f=0;f<2;f++){M K(N*N,0.),e;for(int q=0;q<B;q++){int i=bd[q].first,j=bd[q].second;K[i+j*N]=K[j+i*N]=-p[q];}for(int i=0;i<N;i++)K[i+i*N]=p[B+i]+(f?-1:1)*p[B+N+i];eigh(K,e);
   if(!k){P[f].assign(K.begin(),K.begin()+N*Ne);continue;}Layer&L=Ly_[k-1];auto ex=[&](double s){M r(ND*N,0.);for(int a=0;a<N;a++){double y=exp(s*e[a]);for(int j=0;j<N;j++)for(int i=0;i<N;i++)r[i+j*ND]+=K[i+a*N]*y*K[j+a*N];}return r;};L.W[f]=ex(-1);L.Wi[f]=ex(1);if(k==n)Wmid[f]=ex(-2);
   for(int i=0;i<N;i++){double g=p[B+2*N+i];L.a[i]=acosh(exp(g/2));L.eg[i]=exp(-g/2);}}}fclose(h);return true;}
struct alignas(64) Sim{vector<MR>R[2];vector<ML>L[2];MG F[2],Fs[2],Cc[2],Rr[2],Gm[2],KC[2],tm,W1[2],Wi1[2];MR VR;ML X;MS S;vector<double>ev[2];vector<vector<double>>al;vector<signed char>s;int sg;mt19937_64 g;vector<MG>hp[2];
 int lay(int l){return l<n?l:2*n-1-l;}double u(){return (g()>>11)*0x1.0p-53;}
 double v(int f,int l,int i){return ev[f][(l*N+i)*2+(s[l*N+i]>0)];}
 void init(uint64_t seed){g.seed(seed);s.resize(T*N);for(auto&q:s)q=(g()>>40)&1?1:-1;for(int f=0;f<2;f++){R[f].resize(T);L[f].resize(T);ev[f].resize(2*T*N);hp[f].resize(T);for(int l=0;l<T;l++){Layer&y=Ly_[lay(l)];for(int i=0;i<N;i++)for(int q=0;q<2;q++)ev[f][(l*N+i)*2+q]=y.eg[i]*exp((f?-1:1)*(q?1:-1)*y.a[i]);
    const M&w=l==n-1?Wmid[f]:Ly_[l<n?l:2*n-2-min(l,2*n-2)].W[f];memcpy(hp[f][l].a,w.data(),sizeof(MG));}memcpy(W1[f].a,Ly_[n-1].W[f].data(),sizeof(MG));memcpy(Wi1[f].a,Ly_[n-1].Wi[f].data(),sizeof(MG));
   memset(R[f][0].a,0,sizeof(MR));memset(L[f][T-1].a,0,sizeof(ML));for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)R[f][0].a[i+j*ND]=L[f][T-1].a[j+i*EP]=P[f][i+j*N];for(int l=T-1;l>0;l--)down(f,l);}}
 void down(int f,int l){double*A=L[f][l].a;for(int i=0;i<N;i++){double y=v(f,l,i);for(int j=0;j<EP;j++)X.a[j+i*EP]=A[j+i*EP]*y;}gemm<EP/8,N>(X.a,hp[f][l-1].a,ND,L[f][l-1].a,N);}
 void vr(int f,int l){alignas(64) double y[ND]={0};for(int i=0;i<N;i++)y[i]=v(f,l,i);double*A=R[f][l].a;for(int j=0;j<Ne;j++)for(int i=0;i<ND;i++)VR.a[i+j*ND]=A[i+j*ND]*y[i];}
 void up(int f,int l){vr(f,l);gemm<ND/8,N>(hp[f][l].a,VR.a,ND,R[f][l+1].a,Ne);}
 void green(int l){int z=1;for(int f=0;f<2;f++){vr(f,l);gemm<EP/8,N>(L[f][l].a,VR.a,ND,S.a,Ne);z*=inv(S.a);gemm<EP/8,Ne>(S.a,L[f][l].a,EP,X.a,N);gemm<ND/8,Ne>(VR.a,X.a,EP,F[f].a,N);}sg=z;}
 void flip(int f,int i,double x){alignas(64) double c[ND],r[N];double*G=F[f].a;for(int j=0;j<ND;j++)c[j]=-G[j+i*ND];for(int j=0;j<N;j++)r[j]=x*G[i+j*ND];c[i]+=1;for(int j=0;j<N;j++){double y=r[j];double*q=G+j*ND;for(int m=0;m<ND;m++)q[m]+=c[m]*y;}}
 void deltas(int l,int i,double*D){double a=ev[0][(l*N+i)*2],b=ev[0][(l*N+i)*2+1];double x=s[l*N+i]>0?a/b:b/a;D[0]=x-1;D[1]=1/x-1;}
 void update(int l){for(int i=0;i<N;i++){double D[2];deltas(l,i,D);double r0=1+D[0]*F[0].a[i+i*ND],r1=1+D[1]*F[1].a[i+i*ND],p=r0*r1,y=fabs(p);if(u()*(1+y)<y){if(p<0)sg=-sg;s[l*N+i]=-s[l*N+i];flip(0,i,D[0]/r0);flip(1,i,D[1]/r1);}}}
 void sweepup(int a,int b){for(int l=a;l<b;l++){green(l);update(l);if(l<T-1)for(int f=0;f<2;f++)up(f,l);}}
 void sweepdn(int a,int b){for(int l=b-1;l>=a;l--){green(l);update(l);if(l>0)for(int f=0;f<2;f++)down(f,l);}}
 // neighbour averaged estimator at the middle: one random flip (or none) in slice n-1, then the sum over all single flips
 void measure(double&num,double&den,double&dnum){int l=n-1,ss=sg,j0=int(u()*(N+1)),q0=0;Fs[0]=F[0];Fs[1]=F[1];if(j0<N){double D[2];deltas(l,j0,D);double r0=1+D[0]*F[0].a[j0+j0*ND],r1=1+D[1]*F[1].a[j0+j0*ND];if(r0*r1<0)sg=-sg;q0=s[l*N+j0];flip(0,j0,D[0]/r0);flip(1,j0,D[1]/r1);s[l*N+j0]=-q0;}
  for(int f=0;f<2;f++){for(int i=0;i<ND*N;i++)tm.a[i]=-F[f].a[i];for(int i=0;i<N;i++)tm.a[i+i*ND]+=1;gemm<ND/8,N>(W1[f].a,tm.a,ND,Cc[f].a,N);gemm<ND/8,N>(F[f].a,Wi1[f].a,ND,Rr[f].a,N);gemm<ND/8,N>(W1[f].a,Rr[f].a,ND,Gm[f].a,N);
   memset(KC[f].a,0,sizeof(MG));for(int m=0;m<N;m++){double*k=KC[f].a+m*ND;const double*c=Cc[f].a+m*ND;for(auto&b:bd){k[b.first]-=c[b.second];k[b.second]-=c[b.first];}}}
  double e0=0,d0=0;alignas(64) double gd[2][ND]={{0}};for(auto&b:bd)for(int f=0;f<2;f++)e0-=Gm[f].a[b.first+b.second*ND]+Gm[f].a[b.second+b.first*ND];for(int i=0;i<N;i++){gd[0][i]=Gm[0].a[i+i*ND];gd[1][i]=Gm[1].a[i+i*ND];d0+=gd[0][i]*gd[1][i];}
  num=sg*(e0+U*d0);den=sg;dnum=sg*d0;double ab=1;static MG Rt[2];for(int f=0;f<2;f++)for(int j=0;j<N;j++)for(int i=0;i<N;i++)Rt[f].a[j+i*ND]=Rr[f].a[i+j*ND];
  for(int i=0;i<N;i++){double D[2];deltas(l,i,D);double r0=1+D[0]*F[0].a[i+i*ND],r1=1+D[1]*F[1].a[i+i*ND],p=r0*r1,x0=D[0]*r1,x1=D[1]*r0,x01=D[0]*D[1],k0=0,k1=0,du=0,dd=0,dud=0;const double*c0=Cc[0].a+i*ND,*c1=Cc[1].a+i*ND,*q0_=KC[0].a+i*ND,*q1=KC[1].a+i*ND,*t0=Rt[0].a+i*ND,*t1=Rt[1].a+i*ND;
   for(int m=0;m<N;m++){k0+=t0[m]*q0_[m];k1+=t1[m]*q1[m];double y0=t0[m]*c0[m],y1=t1[m]*c1[m];du+=y0*gd[1][m];dd+=y1*gd[0][m];dud+=y0*y1;}
   double d=p*d0+x0*du+x1*dd+x01*dud;num+=sg*(p*e0+x0*k0+x1*k1+U*d);den+=sg*p;dnum+=sg*d;ab+=fabs(p);}
  num/=ab;den/=ab;dnum/=ab;if(j0<N)s[l*N+j0]=q0;F[0]=Fs[0];F[1]=Fs[1];sg=ss;}
};
double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
int main(int c,char**v){if(c<8||!load(v[1]))return 1;int np=atoi(v[2]);double sec=atof(v[3]);long seed=atol(v[4]);int th=atoi(v[5]),pb=atoi(v[7]);FILE*h=fopen(v[6],"a");setvbuf(h,0,_IOLBF,1<<16);
 for(int w=0;w<np;w++)if(!fork()){Sim*p=new Sim;Sim&s=*p;s.init(seed*1000003ULL+w);double t0=now(),err=0;for(int i=0;i<th;i++){s.sweepup(0,T);s.sweepdn(0,T);}
  for(long b=0;;b++){double a[5]={0,0,0,0,0},ma=0;int cnt=0;for(int i=0;i<pb;i++)for(int d=0;d<2;d++){if(d)s.sweepdn(n-1,T);else s.sweepup(0,n);double x,y,z;s.measure(x,y,z);a[0]+=x;a[1]+=y;a[2]+=z;a[3]+=s.sg;a[4]+=x*x;ma=max(ma,fabs(x));cnt++;
     if(!i&&!d){MG o=s.F[0];int q=s.sg;s.green(n-1);if(q!=s.sg)err=1e9;for(int k=0;k<ND*N;k++)err=max(err,fabs(o.a[k]-s.F[0].a[k])/(1+fabs(o.a[k])));}
     if(d)s.sweepdn(0,n-1);else s.sweepup(n,T);}
   double el=now()-t0;fprintf(h,"%d %ld %d %.10g %.10g %.10g %.10g 0 %.6g %.6g %.1f\n",w,b,cnt,a[1],a[0],a[2],a[3],a[4]/cnt,ma,el);if(el+el/(b+1)>sec)break;}
  if(err>1e-4){fprintf(stderr,"walker %d update error %.1e\n",w,err);}fflush(h);_exit(0);}
 while(wait(0)>0);return 0;}
E
F="-O3 -march=native -mprefer-vector-width=512 -ffast-math"; O=/lib/x86_64-linux-gnu/libopenblas.so
g++ $F -DLX=8 -DLY=8 -DNE=28 -o w/fast out/src/fast.cpp $O 2>&1 | grep -E "error" ; g++ $F -DLX=2 -DLY=3 -DNE=2 -o w/fast23 out/src/fast.cpp $O; g++ $F -DLX=2 -DLY=2 -DNE=2 -o w/fast22 out/src/fast.cpp $O
export OPENBLAS_NUM_THREADS=1; rm -f w/f*.t; ./w/fast23 w/d1.par 1 8 3 50 w/f1.t 50 & ./w/fast22 w/c1.par 1 8 3 50 w/f2.t 50 & ./w/fast w/E.par 1 20 3 20 w/f3.t 20 & sleep 22; NS=6 python3 -I w/pool.py w/f1.t; NS=4 python3 -I w/pool.py w/f2.t; echo "exact: -0.2280468662 for the second"; python3 -I w/pool.py w/f3.t;awk '{n+=$3;t=$11}END{print 1000*t/n,"ms per measurement"}' w/f3.t; cat w/e2?.res
````

### TOOL RESULT  2026-12-26T09:49:10

````
[1]   Done                    ./w/fast23 w/d1.par 1 8 3 50 w/f1.t 50
[2]-  Done                    ./w/fast22 w/c1.par 1 8 3 50 w/f2.t 50
[3]+  Done                    ./w/fast w/E.par 1 20 3 20 w/f3.t 20
w/f1.t sign 0.9728 E -0.72204(nan walkers)(0.00009 bins) S2 0.178 simple 0.00000(nan) bins 57185 kurt 3.0
w/f2.t sign 1.0000 E -0.22797(nan walkers)(0.00007 bins) S2 0.261 simple 0.00000(nan) bins 111294 kurt 54.5
exact: -0.2280468662 for the second
w/f3.t sign 0.6956 E -0.69767(nan walkers)(0.00132 bins) S2 2.472 simple 0.00000(nan) bins 626 kurt 3.0
0.798722 ms per measurement
````

## ASSISTANT  2026-12-26T09:49:14

The fast version gives the right answers but is only 1.3 times faster, where I expected 2.5. I am checking where the time goes.

### TOOL CALL Bash  2026-12-26T09:49:20

````
command:
cd /WORK/PC-8300012; which perf gprof 2>/dev/null; cat > w/prof.cpp <<'E'
#define main main_
#include "../out/src/fast.cpp"
#undef main
#include <x86intrin.h>
int main(int c,char**v){load(v[1]);Sim*p=new Sim;Sim&s=*p;s.init(3);for(int i=0;i<30;i++){s.sweepup(0,T);s.sweepdn(0,T);}double t[8]={0};int R=300;double x,y,z;
 for(int i=0;i<R;i++){for(int l=0;l<T;l++){double a=now();s.green(l);double b=now();s.update(l);double d=now();if(l<T-1)for(int f=0;f<2;f++)s.up(f,l);double e=now();t[0]+=b-a;t[1]+=d-b;t[2]+=e-d;if(l==n-1){double q=now();s.measure(x,y,z);t[3]+=now()-q;}}s.sweepdn(0,T);}
 printf("us per slice: green %.1f update %.1f prop %.1f measure %.1f\n",1e6*t[0]/R/T,1e6*t[1]/R/T,1e6*t[2]/R/T,1e6*t[3]/R);
 double a=now();for(int i=0;i<20000;i++){s.VR=s.R[0][3];gemm<EP/8,N>(s.L[0][3].a,s.VR.a,ND,s.S.a,Ne);}double b=now();for(int i=0;i<20000;i++){MS q=s.S;inv(q.a);t[7]+=q.a[3];}double d=now();for(int i=0;i<20000;i++)gemm<ND/8,Ne>(s.VR.a,s.X.a,EP,s.F[0].a,N);double e=now();printf("S %.2f inv %.2f G %.2f us\n",(b-a)*50,(d-b)*50,(e-d)*50);return t[7]>1e300;}
E
g++ -O3 -march=native -mprefer-vector-width=512 -ffast-math -o w/prof w/prof.cpp /lib/x86_64-linux-gnu/libopenblas.so && ./w/prof w/E.par; grep MHz /proc/cpuinfo | sort -k4 -n | awk '{a[NR]=$4}END{print "MHz",a[1],a[int(NR/2)],a[NR]}'; uptime; cat w/e2?.res
````

### TOOL RESULT  2026-12-26T09:49:23

````
/usr/bin/perf
/usr/bin/gprof
us per slice: green 33.2 update 15.9 prop 9.5 measure 98.8
S 2.30 inv 7.11 G 4.77 us
MHz 1500.000 1500.000 3638.588
 09:49:23 up 25 days, 10:59,  4 users,  load average: 46.02, 47.22, 53.40
````

### TOOL CALL Bash  2026-12-26T09:49:45

````
command:
cd /WORK/PC-8300012; python3 -I - <<'E'
s=open('out/src/fast.cpp').read()
a=s.index("static int inv(double*S){");b=s.index("int n,T;double U;")
s=s[:a]+r'''static int inv(double*__restrict S){const int R=EP/8;int sw[Ne],z=1;for(int p=0;p<Ne;p++){int q=p;double m=fabs(S[p+p*EP]);for(int j=p+1;j<Ne;j++){double x=fabs(S[p+j*EP]);if(x>m){m=x;q=j;}}sw[p]=q;v8*cp=(v8*)(S+p*EP);if(q!=p){z=-z;v8*cq=(v8*)(S+q*EP);for(int r=0;r<R;r++){v8 t=cp[r];cp[r]=cq[r];cq[r]=t;}}
  double pv=S[p+p*EP];if(pv<0)z=-z;double d=1/pv;v8 t[R],dd=v8{}+d;for(int r=0;r<R;r++)t[r]=cp[r]*dd;((double*)t)[p]=d;for(int j=0;j<Ne;j++){v8*cj=(v8*)(S+j*EP);v8 f=v8{}+S[p+j*EP];S[p+j*EP]=0;for(int r=0;r<R;r++)cj[r]-=f*t[r];}for(int r=0;r<R;r++)cp[r]=t[r];}
 alignas(64) double o[EP*Ne];int pr[Ne];for(int i=0;i<Ne;i++)pr[i]=i;for(int p=Ne-1;p>=0;p--)swap(pr[p],pr[sw[p]]);for(int j=0;j<Ne;j++)for(int i=0;i<Ne;i++)o[i+j*EP]=S[pr[i]+j*EP];memcpy(S,o,sizeof o);return z;}
'''+s[b:]
a=s.index(" void update(int l){");b=s.index(" void sweepup(int a")
s=s[:a]+r''' // delayed rank-one updates: F = F0 + sum_k c_k r_k^T, flushed after KD accepted flips
 static const int KD=8;alignas(64) double uc[2][KD*ND],ur[2][KD*ND];int nu=0;
 void flush(){if(!nu)return;for(int f=0;f<2;f++){alignas(64) double B[KD*N];for(int j=0;j<N;j++)for(int k=0;k<KD;k++)B[k+j*KD]=k<nu?ur[f][j+k*ND]:0;const int R=ND/8,J=R>=8?2:4;double*G=F[f].a;const v8*A=(const v8*)uc[f];int kk=nu;for(int j=0;j<N;j+=J){v8 c[J][R];int jj=min(J,N-j);for(int x=0;x<jj;x++)for(int r=0;r<R;r++)c[x][r]=((v8*)(G+(j+x)*ND))[r];for(int k=0;k<kk;k++)for(int x=0;x<jj;x++){v8 b=v8{}+B[k+(j+x)*KD];for(int r=0;r<R;r++)c[x][r]+=A[k*R+r]*b;}for(int x=0;x<jj;x++)for(int r=0;r<R;r++)((v8*)(G+(j+x)*ND))[r]=c[x][r];}}nu=0;}
 void update(int l){for(int i=0;i<N;i++){double D[2],r[2];deltas(l,i,D);for(int f=0;f<2;f++){double x=F[f].a[i+i*ND];for(int k=0;k<nu;k++)x+=uc[f][i+k*ND]*ur[f][i+k*ND];r[f]=1+D[f]*x;}double p=r[0]*r[1],y=fabs(p);if(u()*(1+y)<y){if(p<0)sg=-sg;s[l*N+i]=-s[l*N+i];
    for(int f=0;f<2;f++){double*__restrict c=uc[f]+nu*ND,*__restrict w=ur[f]+nu*ND;const double*G=F[f].a,x=D[f]/r[f];for(int j=0;j<ND;j++)c[j]=-G[j+i*ND];for(int j=0;j<N;j++)w[j]=G[i+j*ND];for(int k=0;k<nu;k++){double a=ur[f][i+k*ND],b=uc[f][i+k*ND];const double*uk=uc[f]+k*ND,*rk=ur[f]+k*ND;for(int j=0;j<ND;j++){c[j]-=a*uk[j];w[j]+=b*rk[j];}}for(int j=0;j<N;j++)w[j]*=x;c[i]+=1;}
    if(++nu==KD)flush();}}flush();}
'''+s[b:]
open('out/src/fast.cpp','w').write(s)
E
F="-O3 -march=native -mprefer-vector-width=512 -ffast-math"; O=/lib/x86_64-linux-gnu/libopenblas.so
g++ $F -o w/prof w/prof.cpp $O && ./w/prof w/E.par;g++ $F -DLX=8 -DLY=8 -DNE=28 -o w/fast out/src/fast.cpp $O; g++ $F -DLX=2 -DLY=3 -DNE=2 -o w/fast23 out/src/fast.cpp $O; g++ $F -DLX=2 -DLY=2 -DNE=2 -o w/fast22 out/src/fast.cpp $O
rm -f w/f*.t; ./w/fast23 w/d1.par 1 8 3 50 w/f1.t 50 & ./w/fast22 w/c1.par 1 8 3 50 w/f2.t 50 & ./w/fast w/E.par 1 20 3 20 w/f3.t 20 & sleep 22; NS=6 python3 -I w/pool.py w/f1.t; NS=4 python3 -I w/pool.py w/f2.t; python3 -I w/pool.py w/f3.t;awk '{n+=$3;t=$11}END{print 1000*t/n,"ms per measurement"}' w/f3.t; cat w/e2?.res
````

### TOOL RESULT  2026-12-26T09:50:19

````
us per slice: green 34.6 update 16.8 prop 9.5 measure 100.6
S 2.30 inv 8.01 G 4.75 us
[1]   Done                    ./w/fast23 w/d1.par 1 8 3 50 w/f1.t 50
[2]-  Done                    ./w/fast22 w/c1.par 1 8 3 50 w/f2.t 50
[3]+  Done                    ./w/fast w/E.par 1 20 3 20 w/f3.t 20
w/f1.t sign 0.9727 E -0.72203(nan walkers)(0.00011 bins) S2 0.178 simple 0.00000(nan) bins 41167 kurt 3.0
w/f2.t sign 1.0000 E -0.22797(nan walkers)(0.00008 bins) S2 0.261 simple 0.00000(nan) bins 86812 kurt 51.8
w/f3.t sign 0.6956 E -0.69753(nan walkers)(0.00136 bins) S2 2.474 simple 0.00000(nan) bins 570 kurt 3.0
0.877193 ms per measurement
w/E21.par.t sign 0.3381 E -0.68933(0.00038 walkers)(0.00033 bins) S2 2.250 simple -0.69456(0.00236) bins 8455 kurt 3.1
w/E22.par.t sign 0.1218 E -0.68832(0.00058 walkers)(0.00063 bins) S2 8.739 simple -0.71025(0.01385) bins 16471 kurt 3.0
````

### TOOL CALL Bash  2026-12-26T09:50:45

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
cat >> notes.md <<'E'
- 09:54 KEY: E + 1 or 2 layers of dt .2 gives -0.6893(3) and -0.6883(6): the Trotter error of the layers next to the middle raises the energy strongly. So use FINE steps near the middle (graded dt). The earlier plateau with dt .1 layers was partly Trotter error.
- out/src/fast.cpp: fixed size sampler (AVX512), same estimator, verified on 2x2 and 2x3. Build flags in the header.
E
python3 -I - <<'E'
s=open('out/src/fast.cpp').read()
s=s.replace("((double*)t)[p]=d;","((double*)t)[p]=1+d;").replace("S[p+j*EP]=0;","").replace("for(int r=0;r<R;r++)cp[r]=t[r];}","for(int r=0;r<R;r++)cp[r]=t[r];S[p+p*EP]=d;}")
s=s.replace("v8 f=v8{}+S[p+j*EP];for(int r","if(j==p)continue;v8 f=v8{}+S[p+j*EP];for(int r")
open('out/src/fast.cpp','w').write(s)
s=open('w/ext.py').read()
# graded version: list of dts
open('w/extg.py','w').write('''# extg.py IN OUT dt1,dt2,...: append physical layers with the given steps (symmetric Trotter each)
import sys
L=open(sys.argv[1]).read().split('\\n'); h=L[0].split(); n=int(h[4])
P=[[float(x) for x in l.split()] for l in L[1:n+2]]; NB=112;N=64
for dt in map(float,sys.argv[3].split(',')):
    P[-1][:NB]=[x+dt/2 for x in P[-1][:NB]]; P.append([dt/2]*NB+[0.]*(2*N)+[8*dt]*N); n+=1
h[4]=str(n); open(sys.argv[2],'w').write(' '.join(h)+'\\n'+'\\n'.join(' '.join('%.9g'%x for x in p) for p in P)+'\\n')
''')
E
F="-O3 -march=native -mprefer-vector-width=512 -ffast-math"; O=/lib/x86_64-linux-gnu/libopenblas.so
g++ $F -o w/prof w/prof.cpp $O && ./w/prof w/E.par;g++ $F -DLX=8 -DLY=8 -DNE=28 -o w/fast out/src/fast.cpp $O; g++ $F -DLX=2 -DLY=2 -DNE=2 -o w/fast22 out/src/fast.cpp $O; rm -f w/f2.t; ./w/fast22 w/c1.par 1 6 3 50 w/f2.t 50;  NS=4 python3 -I w/pool.py w/f2.t
python3 -I w/extg.py w/E.par w/g1.par 0.05; python3 -I w/extg.py w/E.par w/g2.par 0.05,0.05;python3 -I w/extg.py w/E.par w/g3.par 0.08,0.05,0.03;  python3 -I w/extg.py w/E.par w/g4.par 0.1,0.1,0.05,0.03
cat > w/mf.sh <<'E'
# mf.sh PAR np sec seed
export OPENBLAS_NUM_THREADS=1; rm -f $1.t$4; ./w/fast $1 $2 $3 $4 40 $1.t$4 40; python3 -I w/pool.py $1.t$4 > $1.r$4
E
for q in g1 g2 g3 g4; do nohup setsid bash w/mf.sh w/$q.par 5 130 1 >/dev/null 2>&1 & done; sleep 1; echo ok
````

### TOOL RESULT  2026-12-26T09:51:01

````
us per slice: green 24.0 update 17.1 prop 9.5 measure 98.3
S 2.30 inv 2.69 G 4.75 us
w/f2.t sign 1.0000 E -0.22799(nan walkers)(0.00009 bins) S2 0.261 simple 0.00000(nan) bins 63046 kurt 45.8
[1]   Done                    nohup setsid bash w/mf.sh w/$q.par 5 130 1 > /dev/null 2>&1
[2]   Done                    nohup setsid bash w/mf.sh w/$q.par 5 130 1 > /dev/null 2>&1
[3]-  Done                    nohup setsid bash w/mf.sh w/$q.par 5 130 1 > /dev/null 2>&1
[4]+  Done                    nohup setsid bash w/mf.sh w/$q.par 5 130 1 > /dev/null 2>&1
ok
````

## ASSISTANT  2026-12-26T09:51:06

Inverting the small matrix is now 3 times faster, and the full sampler runs about 1.6 times faster than the original. The four graded-step tests are running (about two minutes).

### TOOL CALL Bash  2026-12-26T09:51:09

````
command:
cd /WORK/PC-8300012; cat >> out/log.md <<'E'

## 2026-12-26 08:54 to 09:58 UTC. Variational projector program and dead ends
Wrote `src/vpq.cpp`: layers of site dependent Gutzwiller factors and hopping on a mean-field determinant, optimised after projection. Gradients
agree with finite differences of an exact enumeration. Best optimised states so far: -0.6973(3) at total time 1.0 and -0.6980(4) at 1.2.
Dead ends: second-neighbour hopping, bond singlet layers, Neel or two-wall or random patterns, singlet projection (sign goes to zero with the
rotation angle), charge-channel fields (phase averages to zero). Finding: coarse steps next to the middle slice raise the energy
(-0.6893(3) and -0.6883(6) with steps of 0.2). Steps must become finer towards the middle.
E
sleep 50; date -u
````

### TOOL CALL Bash  2026-12-26T09:51:09

````
command:
cd /WORK/PC-8300012; sleep 57; cat w/g?.r1 2>/dev/null || cat w/g?.par.r1
````

### TOOL RESULT  2026-12-26T09:51:59

````
Sat Dec 26 09:51:59 UTC 2026
````

### TOOL RESULT  2026-12-26T09:52:56

````
Exit code 1
cat: 'w/g?.par.r1': No such file or directory
````

## ASSISTANT  2026-12-26T09:52:59

My log header guessed the end time. The clock says 09:52, so I am correcting that. The runs need a few more seconds.

### TOOL CALL Bash  2026-12-26T09:53:00

````
command:
cd /WORK/PC-8300012; sed -i 's/08:54 to 09:58 UTC/08:54 to 09:52 UTC/' out/log.md; sleep 28; date -u; for q in g1 g2 g3 g4; do python3 -I w/pool.py w/$q.par.t1; done
````

### TOOL RESULT  2026-12-26T09:53:28

````
Sat Dec 26 09:53:28 UTC 2026
w/g1.par.t1 sign 0.6007 E -0.69836(0.00023 walkers)(0.00028 bins) S2 2.503 simple 0.00000(0.00000) bins 9324 kurt 3.1
w/g2.par.t1 sign 0.5088 E -0.69886(0.00015 walkers)(0.00035 bins) S2 2.522 simple 0.00000(0.00000) bins 8188 kurt 3.1
w/g3.par.t1 sign 0.3988 E -0.69947(0.00046 walkers)(0.00048 bins) S2 2.546 simple 0.00000(0.00000) bins 7286 kurt 3.2
w/g4.par.t1 sign 0.2343 E -0.69894(0.00042 walkers)(0.00084 bins) S2 2.588 simple 0.00000(0.00000) bins 6625 kurt 3.5
````

### TOOL CALL Bash  2026-12-26T09:53:41

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=SkylakeX
cat >> notes.md <<'E'
- 09:53 CONFIRMED: E + graded physical layers: [.05] -0.69836(28) s .60; [.05,.05] -0.69886(35) s .51; [.08,.05,.03] -0.69947(48) s .40; [.1,.1,.05,.03] -0.6989(8) s .23.
- Now optimise graded states: P1 = r1f+[.06,.03,.015], P2 = E+[.05,.025] (go7.sh, mu .03, mask 63).
E
python3 -I w/extg.py w/r1f.par w/P1s.par 0.06,0.03,0.015; python3 -I w/extg.py w/E.par w/P2s.par 0.05,0.025
nohup setsid bash w/go7.sh w/P1s.par w/P1.par 10 140 300 3 0.03 71 1 63 30 60 >/dev/null 2>&1 &
nohup setsid bash w/go7.sh w/P2s.par w/P2.par 10 140 300 3 0.03 72 1 63 30 60 >/dev/null 2>&1 &
cat > w/ins.py <<'E'
# ins.py IN OUT k dt1,dt2,...: insert physical layers before the last k layers. New layer: g = 8 dt, hop dt (order V then hop)
import sys
L=open(sys.argv[1]).read().split('\n'); h=L[0].split(); n=int(h[4]); k=int(sys.argv[3])
P=[l.split() for l in L[1:n+2]]; new=[]
for dt in map(float,sys.argv[4].split(',')): new.append(['%g'%dt]*112+['0']*128+['%g'%(8*dt)]*64)
P=P[:n+1-k]+new+P[n+1-k:]; h[4]=str(len(P)-1)
open(sys.argv[2],'w').write(' '.join(h)+'\n'+'\n'.join(' '.join(p) for p in P)+'\n')
E
sleep 45; tail -qn1 w/P1.par.log w/P2.par.log
````

### TOOL RESULT  2026-12-26T09:54:27

````
[1]-  Done                    nohup setsid bash w/go7.sh w/P1s.par w/P1.par 10 140 300 3 0.03 71 1 63 30 60 > /dev/null 2>&1
[2]+  Done                    nohup setsid bash w/go7.sh w/P2s.par w/P2.par 10 140 300 3 0.03 72 1 63 30 60 > /dev/null 2>&1
  30 E/N -0.69173(0.00242) sign 0.6523 sd(e) 8.94 |g| 6.153 t 42
  25 E/N -0.69721(0.00366) sign 0.4850 sd(e) 10.39 |g| 9.164 t 38
````

### TOOL CALL Bash  2026-12-26T09:54:32

````
command:
cd /WORK/PC-8300012; sleep 58; tail -qn2 w/P1.par.log w/P2.par.log; date -u; python3 -I /TOOLS/list_issues.py PC-4354 | grep -i -E "H11|issue\(s\)"
````

### TOOL RESULT  2026-12-26T09:55:31

````
70 E/N -0.69563(0.00366) sign 0.6660 sd(e) 11.66 |g| 11.077 t 95
  75 E/N -0.69318(0.00285) sign 0.6503 sd(e) 9.32 |g| 7.522 t 102
  65 E/N -0.69270(0.00346) sign 0.4837 sd(e) 8.75 |g| 7.897 t 96
  70 E/N -0.69634(0.00293) sign 0.4940 sd(e) 8.43 |g| 7.168 t 103
Sat Dec 26 09:55:30 UTC 2026
20 issue(s) name PC-4354
````

### TOOL CALL Bash  2026-12-26T09:55:50

````
command:
cd /WORK/PC-8300012; cat > out/verify_core.py <<'E'
import numpy as np, itertools, math
def lattice(Lx, Ly):
    b = []
    for y in range(Ly):
        for x in range(Lx):
            i = x + Lx*y
            if x+1 < Lx: b.append((i, i+1))
            if y+1 < Ly: b.append((i, i+Lx))
    return b
class State:
    """Parameters -> matrices. Layer order: |psi> = W_n V_n ... W_1 V_1 |P>, V = exp(-sum g_i n_iu n_id), W = exp(-K)."""
    def __init__(s, text):
        t = text.split(); s.Lx, s.Ly, s.Ne = map(int, t[:3]); s.U = float(t[3]); s.n = int(t[4])
        s.N = s.Lx*s.Ly; s.bonds = lattice(s.Lx, s.Ly); nb = len(s.bonds); B = nb+3*s.N
        p = np.array(t[5:], float); assert p.size == (s.n+1)*B; p = p.reshape(s.n+1, B)
        s.H1 = np.zeros((s.N, s.N))
        for i, j in s.bonds: s.H1[i, j] = s.H1[j, i] = -1
        def K(q, sp):
            k = np.zeros((s.N, s.N))
            for (i, j), v in zip(s.bonds, q[:nb]): k[i, j] = k[j, i] = -v
            return k + np.diag(q[nb:nb+s.N] + sp*q[nb+s.N:nb+2*s.N])
        s.P = []; s.W = [[], []]; s.KM = [[], []]
        for f, sp in enumerate((1, -1)):
            e, v = np.linalg.eigh(K(p[0], sp)); s.P.append(v[:, :s.Ne])
            for l in range(1, s.n+1):
                k = K(p[l], sp); e, v = np.linalg.eigh(k); s.W[f].append((v*np.exp(-e)) @ v.T); s.KM[f].append(k)
        s.g = p[1:, nb+2*s.N:]; assert (s.g > 0).all(); s.a = np.arccosh(np.exp(s.g/2))
E
sleep 25; tail -qn1 w/P1.par.log w/P2.par.log; cat w/P?.par.res 2>/dev/null
````

### TOOL CALL Bash  2026-12-26T09:55:51

````
command:
cd /WORK/PC-8300012; sleep 58; tail -qn1 w/P1.par.log w/P2.par.log
````

### TOOL RESULT  2026-12-26T09:56:15

````
Exit code 1
 110 E/N -0.69423(0.00368) sign 0.6527 sd(e) 8.53 |g| 6.859 t 149
 100 E/N -0.69917(0.00287) sign 0.5623 sd(e) 8.87 |g| 8.855 t 147
````

### TOOL RESULT  2026-12-26T09:57:13

````
layer 8 hop 0.0080 g 0.1113
layer 8 hop 0.0122 g 0.2030
````

### TOOL CALL Bash  2026-12-26T09:57:16

````
command:
cd /WORK/PC-8300012; sleep 54; cat w/P?.par.res; grep -h "^layer" w/P1.par.log; echo; grep -h "^layer" w/P2.par.log;
````

### TOOL RESULT  2026-12-26T09:58:10

````
w/P1.par.run sign 0.6536 E -0.69676(0.00039 walkers)(0.00037 bins) S2 5.887 simple -0.69725(0.00352) bins 4311 kurt 3.1
w/P2.par.run sign 0.5422 E -0.69797(0.00026 walkers)(0.00041 bins) S2 1.936 simple -0.69866(0.00383) bins 4312 kurt 3.1
layer 1 hop 0.0639 g 1.0950
layer 2 hop 0.0714 g 1.0525
layer 3 hop 0.0736 g 0.8863
layer 4 hop 0.0849 g 0.9501
layer 5 hop 0.0753 g 0.9367
layer 6 hop 0.0444 g 0.4714
layer 7 hop 0.0236 g 0.2207
layer 8 hop 0.0080 g 0.1113

layer 1 hop 0.0815 g 1.0718
layer 2 hop 0.0905 g 1.0291
layer 3 hop 0.0940 g 0.8663
layer 4 hop 0.1060 g 0.9473
layer 5 hop 0.1068 g 0.9416
layer 6 hop 0.0673 g 0.8014
layer 7 hop 0.0388 g 0.3919
layer 8 hop 0.0122 g 0.2030
````

### TOOL CALL Bash  2026-12-26T09:58:26

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=SkylakeX
cat >> notes.md <<'E'
- P1 -0.6968(4) s .65, P2 -0.6980(4) s .54: WORSE than unoptimised starts, hops drift down. Cause: clipping |e-Eref|>25 in grad() biases the gradient (near-node samples carry finite weight). Set cut 400 (env CUT). vpq8 / go8.sh.
E
sed -i 's/s.grad(er,25.,/s.grad(er,cutE,/; s/ if(m=="opt"){/ if(m=="opt"){double cutE=getenv("CUT")?atof(getenv("CUT")):400;/' out/src/vpq.cpp
g++ -O3 -march=native -ffast-math -o w/vpq8 out/src/vpq.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep error; sed 's/vpq7 /vpq8 /g' w/go7.sh > w/go8.sh
nohup setsid bash w/go8.sh w/g2.par w/Q1.par 10 120 300 2 0.03 81 1 63 30 60 >/dev/null 2>&1 &
nohup setsid bash w/go8.sh w/P1s.par w/Q2.par 10 120 300 2 0.03 82 1 63 30 60 >/dev/null 2>&1 &
sleep 50; tail -qn1 w/Q1.par.log w/Q2.par.log
````

### TOOL RESULT  2026-12-26T09:59:20

````
[1]-  Done                    nohup setsid bash w/go8.sh w/g2.par w/Q1.par 10 120 300 2 0.03 81 1 63 30 60 > /dev/null 2>&1
[2]+  Done                    nohup setsid bash w/go8.sh w/P1s.par w/Q2.par 10 120 300 2 0.03 82 1 63 30 60 > /dev/null 2>&1
  35 E/N -0.69899(0.00406) sign 0.4847 sd(e) 9.71 |g| 9.845 t 48
  35 E/N -0.69779(0.00228) sign 0.6897 sd(e) 8.42 |g| 5.905 t 49
````

### TOOL CALL Bash  2026-12-26T09:59:29

````
command:
cd /WORK/PC-8300012; sleep 57; tail -qn2 w/Q1.par.log w/Q2.par.log
````

### TOOL CALL Bash  2026-12-26T09:59:29

````
command:
cd /WORK/PC-8300012; sleep 58; tail -qn1 w/Q1.par.log w/Q2.par.log; date -u
````

### TOOL RESULT  2026-12-26T10:00:26

````
80 E/N -0.69500(0.00312) sign 0.4397 sd(e) 8.88 |g| 11.621 t 108
  85 E/N -0.69677(0.00426) sign 0.5090 sd(e) 8.94 |g| 10.271 t 115
  75 E/N -0.69932(0.00256) sign 0.6470 sd(e) 8.74 |g| 8.490 t 104
  80 E/N -0.69830(0.00319) sign 0.6947 sd(e) 8.48 |g| 6.156 t 110
````

### TOOL RESULT  2026-12-26T10:00:27

````
85 E/N -0.69677(0.00426) sign 0.5090 sd(e) 8.94 |g| 10.271 t 115
  80 E/N -0.69830(0.00319) sign 0.6947 sd(e) 8.48 |g| 6.156 t 110
Sat Dec 26 10:00:27 UTC 2026
````

## ASSISTANT  2026-12-26T10:00:30

I am using the wait to build the independent checker, with the numpy sampler and the exact small-lattice test.

### TOOL CALL Bash  2026-12-26T10:00:47

````
command:
cd /WORK/PC-8300012; export OPENBLAS_NUM_THREADS=1
cat >> out/verify_core.py <<'E'
def fock_energy(s):
    """Exact energy of the state in the full many-body space of a small lattice. No auxiliary fields, no determinant formulas for overlaps."""
    occ = list(itertools.combinations(range(s.N), s.Ne)); D = len(occ)
    minors = lambda A: np.array([[np.linalg.det(A[np.ix_(a, b)]) for b in occ] for a in occ])
    n = np.zeros((D, s.N)); 
    for k, a in enumerate(occ): n[k, list(a)] = 1
    psi = np.outer(*[np.array([np.linalg.det(s.P[f][list(a), :]) for a in occ]) for f in (0, 1)])
    for l in range(s.n):
        psi = psi*np.exp(-np.einsum('i,ai,bi->ab', s.g[l], n, n)); psi = minors(s.W[0][l]) @ psi @ minors(s.W[1][l]).T
    # hopping in the many-body space, with fermion signs
    index = {a: k for k, a in enumerate(occ)}; T = np.zeros((D, D))
    for k, a in enumerate(occ):
        for i, j in s.bonds:
            for p, q in ((i, j), (j, i)):          # c+_p c_q
                if q in a and p not in a:
                    b = list(a); sg = (-1)**b.index(q); b.remove(q); b2 = sorted(b+[p]); sg *= (-1)**b2.index(p); T[index[tuple(b2)], k] -= sg
    Hp = T @ psi + psi @ T.T + s.U*(n @ n.T)*psi
    return float((psi*Hp).sum()/(psi*psi).sum())
class Walkers:
    """Batch of independent field configurations. Slices 0..2n-1: ket layers 1..n, then bra layers n..1."""
    def __init__(w, s, nw, seed, fields=None):
        w.s, w.nw, w.T = s, nw, 2*s.n; w.rng = np.random.default_rng(seed)
        w.lay = [l if l < s.n else 2*s.n-1-l for l in range(w.T)]
        w.x = (w.rng.integers(0, 2, (w.T, nw, s.N))*2-1).astype(float) if fields is None else fields
        w.hop = [[None]*w.T for _ in (0, 1)]
        for f in (0, 1):
            for l in range(w.T-1): w.hop[f][l] = s.W[f][s.n-1] @ s.W[f][s.n-1] if l == s.n-1 else s.W[f][l if l < s.n else 2*s.n-2-l]
        one = lambda f: np.broadcast_to(s.P[f], (nw,)+s.P[f].shape).copy()
        w.R = [[one(f) for _ in range(w.T)] for f in (0, 1)]; w.L = [[one(f) for _ in range(w.T)] for f in (0, 1)]
        for l in range(w.T-1, 0, -1): w.down(l)
    def v(w, f, l): k = w.lay[l]; return np.exp((1-2*f)*w.s.a[k]*w.x[l]-w.s.g[k]/2)[:, :, None]
    def down(w, l):
        for f in (0, 1): w.L[f][l-1] = w.hop[f][l-1] @ (w.v(f, l)*w.L[f][l])
    def up(w, l):
        for f in (0, 1): w.R[f][l+1] = w.hop[f][l] @ (w.v(f, l)*w.R[f][l])
    @staticmethod
    def green(R, L): S = np.swapaxes(L, 1, 2) @ R; sg, lg = np.linalg.slogdet(S); return (R @ np.linalg.solve(S, np.swapaxes(L, 1, 2))), sg, lg
    def update(w, l):
        s = w.s; G = [w.green(w.v(f, l)*w.R[f][l], w.L[f][l])[0] for f in (0, 1)]; a = s.a[w.lay[l]]; tmp = np.empty_like(G[0])
        for i in range(s.N):
            r = []; D = []
            for f in (0, 1): d = np.exp(-2*(1-2*f)*a[i]*w.x[l][:, i])-1; D.append(d); r.append(1+d*G[f][:, i, i])
            p = np.abs(r[0]*r[1]); acc = w.rng.random(w.nw)*(1+p) < p; w.x[l][acc, i] *= -1
            for f in (0, 1):
                c = -G[f][:, :, i]; c[:, i] += 1; c = c*np.where(acc, D[f]/np.where(acc, r[f], 1), 0)[:, None]
                np.multiply(c[:, :, None], G[f][:, i, :][:, None, :], out=tmp); G[f] += tmp
    def middle(w):
        s = w.s; n = s.n; E = 0; sg = 1; lg = 0; d = []
        for f in (0, 1):
            Wn = s.W[f][n-1]; G, a, b = w.green(Wn @ (w.v(f, n-1)*w.R[f][n-1]), Wn @ (w.v(f, n)*w.L[f][n])); sg = sg*a; lg = lg+b
            E = E+np.einsum('ij,wij->w', s.H1, G); d.append(np.einsum('wii->wi', G))
        return sg, lg, E+s.U*(d[0]*d[1]).sum(1)
    def sweep(w, meas=True):
        out = []; n = w.s.n
        for l in range(w.T):
            w.update(l)
            if l == n-1 and meas: out.append(w.middle())
            if l < w.T-1: w.up(l)
        for l in range(w.T-1, -1, -1):
            w.update(l)
            if l == n and meas: out.append(w.middle())
            if l > 0: w.down(l)
        return out
def enumerate_energy(s):
    """Sum over all auxiliary fields with the determinant formulas (the identity that the sampler relies on)."""
    nb = 2*s.n*s.N; num = den = 0
    for start in range(0, 1 << nb, 4096):
        c = np.arange(start, min(start+4096, 1 << nb)); x = (((c[:, None] >> np.arange(nb)) & 1)*2.-1).reshape(len(c), 2*s.n, s.N).transpose(1, 0, 2)
        w = Walkers(s, len(c), 0, x.copy())
        for l in range(w.T-1): w.up(l)
        sg, lg, e = w.middle(); q = sg*np.exp(lg); num += (q*e).sum(); den += q.sum()
    return num/den
E
cat > w/tc.py <<'E'
import sys,time; exec(open('out/verify_core.py').read())
for q in ('c2','c1','t1'):
    s=State(open(f'w/{q}.par').read()); t=time.time(); print(q,s.Lx,s.Ly,s.n,'fock',fock_energy(s)/s.N, 'enum', enumerate_energy(s)/s.N if 2*s.n*s.N<=16 else None,round(time.time()-t,1))
s=State(open('w/d1.par').read()); print('d1 fock',fock_energy(s)/6)
s=State(open('w/g2.par').read()); w=Walkers(s,40,1); t=time.time(); o=[]
for k in range(3): w.sweep(False)
print('sec/sweep/40 walkers',(time.time()-t)/3)
E
/TOOLS/python3 -I w/tc.py; tail -qn1 w/Q1.par.log w/Q2.par.log
````

### TOOL RESULT  2026-12-26T10:00:50

````
c2 2 3 1 fock -0.6142020638293023 enum -0.6142020638293023 0.0
c1 2 2 2 fock -0.22804686622394948 enum -0.22804686622394965 0.1
t1 3 2 1 fock 1.9450722543269678 enum 1.9450722543269634 0.0
d1 fock -0.7220944261685052
sec/sweep/40 walkers 0.7752723693847656
 100 E/N -0.68482(0.00409) sign 0.4750 sd(e) 9.22 |g| 12.723 t 135
 100 E/N -0.69537(0.00421) sign 0.6660 sd(e) 8.53 |g| 5.703 t 138
````

### TOOL CALL Bash  2026-12-26T10:00:55

````
command:
cd /WORK/PC-8300012; sleep 56; cat w/Q?.par.res; grep -h "^layer" w/Q1.par.log; echo; grep -h "^layer" w/Q2.par.log;
````

### TOOL RESULT  2026-12-26T10:01:51

````
cat: 'w/Q?.par.res': No such file or directory
layer 1 hop 0.0915 g 1.0693
layer 2 hop 0.1013 g 1.0232
layer 3 hop 0.0975 g 0.8642
layer 4 hop 0.1101 g 0.9457
layer 5 hop 0.1126 g 0.9398
layer 6 hop 0.0656 g 0.8146
layer 7 hop 0.0499 g 0.4018
layer 8 hop 0.0255 g 0.4096

layer 1 hop 0.0925 g 1.0635
layer 2 hop 0.0929 g 1.0298
layer 3 hop 0.0910 g 0.8745
layer 4 hop 0.1057 g 0.9518
layer 5 hop 0.0805 g 0.9418
layer 6 hop 0.0446 g 0.4866
layer 7 hop 0.0234 g 0.2396
layer 8 hop 0.0083 g 0.1194
````

## ASSISTANT  2026-12-26T10:01:53

The hopping values now stay put instead of collapsing, which confirms the bias diagnosis. The fresh-sample energies come next.

### TOOL CALL Bash  2026-12-26T10:01:54

````
command:
cd /WORK/PC-8300012; for i in 1 2 3 4 5 6; do [ -s w/Q1.par.res ] && [ -s w/Q2.par.res ] && break; sleep 8; done; cat w/Q?.par.res; date -u
````

### TOOL RESULT  2026-12-26T10:02:18

````
w/Q1.par.run sign 0.5114 E -0.69816(0.00047 walkers)(0.00043 bins) S2 7.060 simple -0.70036(0.00331) bins 4354 kurt 3.1
w/Q2.par.run sign 0.6699 E -0.69747(0.00038 walkers)(0.00035 bins) S2 3.814 simple -0.69587(0.00207) bins 4231 kurt 3.1
Sat Dec 26 10:02:18 UTC 2026
````

### TOOL CALL Bash  2026-12-26T10:02:37

````
command:
cd /WORK/PC-8300012
cat >> notes.md <<'E'
- 10:02 with CUT 400: Q1 (g2 optimised) -0.6982(4) s .51, Q2 (r1f+[.06,.03,.015] optimised) -0.6975(4) s .67. Hops stable now (bias confirmed) but no gain: parameters converged.
- verify_core.py: Fock space energy = field enumeration to 1e-14; numpy sampler 9.7 ms per measurement (Walkers class).
- Running curve: h1 = E+[.1,.05,.03], h2 = E+[.1x3,.05,.03], h3 = E+[.1x5,.05,.03] (Theta 1.46, 1.86, 2.26), 480 s, files w/h?.par.t1
E
python3 -I w/extg.py w/E.par w/h1.par .1,.05,.03; python3 -I w/extg.py w/E.par w/h2.par .1,.1,.1,.05,.03; python3 -I w/extg.py w/E.par w/h3.par .1,.1,.1,.1,.1,.05,.03
nohup setsid bash w/mf.sh w/h1.par 3 480 1 >/dev/null 2>&1 & nohup setsid bash w/mf.sh w/h2.par 6 480 1 >/dev/null 2>&1 & nohup setsid bash w/mf.sh w/h3.par 11 480 1 >/dev/null 2>&1 &
sleep 1; python3 -I - <<'E'
# small lattice test of the graded step idea: exact projection on 2x4, 3+3 electrons, fine or coarse last steps
import numpy as np, itertools
exec(open('/WORK/PC-8300012/out/verify_core.py').read())
class S: pass
def mk(Lx,Ly,Ne,dts,m=0.3,U=8):
    s=S(); s.Lx,s.Ly,s.Ne,s.U,s.n=Lx,Ly,Ne,U,len(dts); s.N=Lx*Ly; s.bonds=lattice(Lx,Ly); s.H1=np.zeros((s.N,)*2)
    for i,j in s.bonds: s.H1[i,j]=s.H1[j,i]=-1
    e,v=np.linalg.eigh(s.H1); ex=lambda t:(v*np.exp(-t*e))@v.T
    st=np.array([(-1)**(i%Lx+i//Lx) for i in range(s.N)]); s.P=[np.linalg.eigh(s.H1+np.diag(z*m*st))[1][:,:Ne] for z in (1,-1)]
    hop=[(dts[l]+dts[l+1])/2 for l in range(s.n-1)]+[dts[-1]/2]; s.W=[[ex(t) for t in hop]]*2; s.g=np.array([[U*d]*s.N for d in dts]); return s
for d in ([.1]*6,[.1]*10,[.1]*5+[.05,.03,.02],[.05]*12,[.2]*3,[.2]*2+[.1,.06,.04],[.02]*30,[.1]*8+[.05,.03],[.2]*4,[.02]*50):
    print(len(d),round(sum(d),2),d[0],d[-1],'%.6f'%(fock_energy(mk(2,4,3,d))/8))
E
````

### TOOL RESULT  2026-12-26T10:02:43

````
[1]   Done                    nohup setsid bash w/mf.sh w/h1.par 3 480 1 > /dev/null 2>&1
[2]-  Done                    nohup setsid bash w/mf.sh w/h2.par 6 480 1 > /dev/null 2>&1
[3]+  Done                    nohup setsid bash w/mf.sh w/h3.par 11 480 1 > /dev/null 2>&1
6 0.6 0.1 0.1 -0.702755
10 1.0 0.1 0.1 -0.709010
8 0.6 0.1 0.02 -0.703395
12 0.6 0.05 0.05 -0.704056
3 0.6 0.2 0.2 -0.692643
5 0.6 0.2 0.04 -0.701750
30 0.6 0.02 0.02 -0.704440
10 0.88 0.1 0.03 -0.708151
4 0.8 0.2 0.2 -0.697299
50 1.0 0.02 0.02 -0.710029
````

### TOOL CALL Bash  2026-12-26T10:03:01

````
command:
cd /WORK/PC-8300012; cat > w/sched.py <<'E'
import numpy as np, itertools, sys
from scipy.optimize import minimize
exec(open('out/verify_core.py').read().split('class State')[0])
class Ex:
    def __init__(s,Lx,Ly,Ne,m,U=8.):
        N=Lx*Ly;b=lattice(Lx,Ly);occ=list(itertools.combinations(range(N),Ne));ix={a:k for k,a in enumerate(occ)};D=len(occ);T=np.zeros((D,D))
        n=np.zeros((D,N))
        for k,a in enumerate(occ): n[k,list(a)]=1
        for k,a in enumerate(occ):
            for i,j in b:
                for p,q in ((i,j),(j,i)):
                    if q in a and p not in a:
                        c=list(a);sg=(-1)**c.index(q);c.remove(q);c=sorted(c+[p]);sg*=(-1)**c.index(p);T[ix[tuple(c)],k]-=sg
        s.T=T;s.e,s.v=np.linalg.eigh(T);s.d=n@n.T;s.U=U;s.N=N
        H1=np.zeros((N,N))
        for i,j in b:H1[i,j]=H1[j,i]=-1
        st=np.array([(-1)**(i%Lx+i//Lx) for i in range(N)]);P=[np.linalg.eigh(H1+np.diag(z*m*st))[1][:,:Ne] for z in (1,-1)]
        s.psi0=np.outer(*[np.array([np.linalg.det(P[f][list(a),:]) for a in occ]) for f in (0,1)])
        s.psi0=[email redacted]0@s.v
    def E(s,g,t):   # layers g_l then hop t_l; psi kept in the eigenbasis of T for hops
        psi=[email redacted]0@s.v.T
        for a,b in zip(g,t):
            psi=psi*np.exp(-a*s.d);q=s.v.T@psi@s.v;x=np.exp(-b*s.e);psi=s.v@(q*np.outer(x,x))@s.v.T;psi/=np.linalg.norm(psi)
        return ((psi*(s.T@psi+psi@s.T.T+s.U*s.d*psi)).sum())/s.N
    def exact(s,th,k=400):
        d=th/k;return s.E([s.U*d]*k,[d]*(k-1)+[d/2])
def sym(d,U=8.):return [U*x for x in d],[(d[i]+d[i+1])/2 for i in range(len(d)-1)]+[d[-1]/2]
if __name__=='__main__':
    A=Ex(2,4,3,.3);B=Ex(3,3,4,.3)
    for th in (.4,.7):
        print('Theta_half',th,'exact projection 2x4 %.6f 3x3 %.6f'%(A.exact(th),B.exact(th)))
        for n in (4,6,8,10):
            u=sym([th/n]*n)
            def f(p):
                w=np.exp(p[:n]);g=8*th*w/w.sum();return A.E(g,p[n:])
            r=minimize(f,np.r_[np.zeros(n),u[1]],method='BFGS',options=dict(maxiter=150))
            w=np.exp(r.x[:n]);g=8*th*w/w.sum();t=r.x[n:]
            print(' n',n,'uniform %.6f %.6f'%(A.E(*u),B.E(*u)),'optimised on 2x4 %.6f, same on 3x3 %.6f'%(r.fun,B.E(g,t)),'g/8',np.round(g/8,3),'t',np.round(t,3),'sum t %.3f'%t.sum(),flush=True)
E
timeout 110 /TOOLS/python3 -I w/sched.py
````

### TOOL RESULT  2026-12-26T10:03:09

````
/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py:2784: RuntimeWarning: overflow encountered in dot
  sqnorm = x.dot(x)
/WORK/PC-8300012/w/sched.py:23: RuntimeWarning: invalid value encountered in divide
  psi=psi*np.exp(-a*s.d);q=s.v.T@psi@s.v;x=np.exp(-b*s.e);psi=s.v@(q*np.outer(x,x))@s.v.T;psi/=np.linalg.norm(psi)
/PYTHON/lib/python3.12/site-packages/numpy/_core/numeric.py:990: RuntimeWarning: overflow encountered in multiply
  return multiply(a.ravel()[:, newaxis], b.ravel()[newaxis, :], out)
/WORK/PC-8300012/w/sched.py:23: RuntimeWarning: invalid value encountered in matmul
  psi=psi*np.exp(-a*s.d);q=s.v.T@psi@s.v;x=np.exp(-b*s.e);psi=s.v@(q*np.outer(x,x))@s.v.T;psi/=np.linalg.norm(psi)
/WORK/PC-8300012/w/sched.py:23: RuntimeWarning: overflow encountered in exp
  psi=psi*np.exp(-a*s.d);q=s.v.T@psi@s.v;x=np.exp(-b*s.e);psi=s.v@(q*np.outer(x,x))@s.v.T;psi/=np.linalg.norm(psi)
/PYTHON/lib/python3.12/site-packages/numpy/_core/numeric.py:990: RuntimeWarning: invalid value encountered in multiply
  return multiply(a.ravel()[:, newaxis], b.ravel()[newaxis, :], out)
/WORK/PC-8300012/w/sched.py:35: RuntimeWarning: overflow encountered in exp
  w=np.exp(p[:n]);g=8*th*w/w.sum();return A.E(g,p[n:])
/WORK/PC-8300012/w/sched.py:35: RuntimeWarning: invalid value encountered in divide
  w=np.exp(p[:n]);g=8*th*w/w.sum();return A.E(g,p[n:])
/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py:2784: RuntimeWarning: overflow encountered in dot
  sqnorm = x.dot(x)
/WORK/PC-8300012/w/sched.py:23: RuntimeWarning: invalid value encountered in divide
  psi=psi*np.exp(-a*s.d);q=s.v.T@psi@s.v;x=np.exp(-b*s.e);psi=s.v@(q*np.outer(x,x))@s.v.T;psi/=np.linalg.norm(psi)
/PYTHON/lib/python3.12/site-packages/numpy/_core/numeric.py:990: RuntimeWarning: overflow encountered in multiply
  return multiply(a.ravel()[:, newaxis], b.ravel()[newaxis, :], out)
/WORK/PC-8300012/w/sched.py:23: RuntimeWarning: invalid value encountered in matmul
  psi=psi*np.exp(-a*s.d);q=s.v.T@psi@s.v;x=np.exp(-b*s.e);psi=s.v@(q*np.outer(x,x))@s.v.T;psi/=np.linalg.norm(psi)
/WORK/PC-8300012/w/sched.py:23: RuntimeWarning: overflow encountered in exp
  psi=psi*np.exp(-a*s.d);q=s.v.T@psi@s.v;x=np.exp(-b*s.e);psi=s.v@(q*np.outer(x,x))@s.v.T;psi/=np.linalg.norm(psi)
/PYTHON/lib/python3.12/site-packages/numpy/_core/numeric.py:990: RuntimeWarning: invalid value encountered in multiply
  return multiply(a.ravel()[:, newaxis], b.ravel()[newaxis, :], out)
/WORK/PC-8300012/w/sched.py:23: RuntimeWarning: overflow encountered in exp
  psi=psi*np.exp(-a*s.d);q=s.v.T@psi@s.v;x=np.exp(-b*s.e);psi=s.v@(q*np.outer(x,x))@s.v.T;psi/=np.linalg.norm(psi)
/PYTHON/lib/python3.12/site-packages/numpy/_core/numeric.py:990: RuntimeWarning: invalid value encountered in multiply
  return multiply(a.ravel()[:, newaxis], b.ravel()[newaxis, :], out)
/WORK/PC-8300012/w/sched.py:23: RuntimeWarning: invalid value encountered in matmul
  psi=psi*np.exp(-a*s.d);q=s.v.T@psi@s.v;x=np.exp(-b*s.e);psi=s.v@(q*np.outer(x,x))@s.v.T;psi/=np.linalg.norm(psi)
Theta_half 0.4 exact projection 2x4 -0.697982 3x3 -0.536856
 n 4 uniform -0.694881 -0.534303 optimised on 2x4 nan, same on 3x3 nan g/8 [0.    0.037 0.    0.363] t [ 3.495347e+03 -3.440000e-01  1.245000e+00  1.930000e-01] sum t 3496.442
 n 6 uniform -0.696453 -0.535770 optimised on 2x4 -0.706119, same on 3x3 -0.539111 g/8 [0.    0.076 0.076 0.078 0.082 0.089] t [24.447  0.143  0.102  0.078  0.061  0.042] sum t 24.872
 n 8 uniform -0.696988 -0.536216 optimised on 2x4 -0.706194, same on 3x3 -0.539043 g/8 [0.    0.002 0.063 0.062 0.063 0.065 0.069 0.075] t [11.891  0.086  0.125  0.093  0.073  0.059  0.048  0.039] sum t 12.413
 n 10 uniform -0.697251 -0.536417 optimised on 2x4 -0.706265, same on 3x3 -0.538981 g/8 [0.    0.    0.047 0.047 0.047 0.048 0.048 0.051 0.054 0.058] t [11.507  0.062  0.104  0.08   0.065  0.055 
[... 858 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T10:04:13

````
command:
cd /WORK/PC-8300012; date -u; python3 -I w/pool.py w/h?.par.t1; pgrep -u $USER -fa 'w/fast|vpq8' | head -5; cat w/mf.sh w/go8.sh; cat w/extg.py | head -40; cat >> notes.md <<'E'

## 10:1x UTC: exact 2x4 test of step grading and of optimised schedules (w/sched.py)
Per layer strengths (g, hop) optimised on 2x4 (3+3): optimum has nearly equal g/U and hop amplitudes that GROW away from the middle
(for 8 layers, half time .7: hop .38 .23 .15 .11 .09 .08 .046 from outside to the middle, first hop large = free-electron trial).
Energy beats exact projection at the same total g (2x4: -.71178 vs -.70650, and with the same numbers 3x3 4+4: -.54542 vs -.54396).
Uniform steps of the same length give -.70532 and -.54303. So the hop schedule is worth several 1e-3 on small lattices and transfers.
E
````

### TOOL RESULT  2026-12-26T10:04:14

````
Sat Dec 26 10:04:13 UTC 2026
w/h1.par.t1 sign 0.3725 E -0.69919(0.00097 walkers)(0.00077 bins) S2 2.570 simple 0.00000(0.00000) bins 3262 kurt 3.3
w/h2.par.t1 sign 0.1357 E -0.70090(0.00210 walkers)(0.00162 bins) S2 2.597 simple 0.00000(0.00000) bins 5433 kurt 3.1
w/h3.par.t1 sign 0.0430 E -0.69957(0.00368 walkers)(0.00412 bins) S2 2.561 simple 0.00000(0.00000) bins 8503 kurt 3.2
1382639 ./w/fast w/h2.par 6 480 1 40 w/h2.par.t1 40
1382640 ./w/fast w/h1.par 3 480 1 40 w/h1.par.t1 40
1382641 ./w/fast w/h3.par 11 480 1 40 w/h3.par.t1 40
1382642 ./w/fast w/h2.par 6 480 1 40 w/h2.par.t1 40
1382643 ./w/fast w/h2.par 6 480 1 40 w/h2.par.t1 40
# mf.sh PAR np sec seed
export OPENBLAS_NUM_THREADS=1; rm -f $1.t$4; ./w/fast $1 $2 $3 $4 40 $1.t$4 40; python3 -I w/pool.py $1.t$4 > $1.r$4
export OPENBLAS_NUM_THREADS=1
./w/vpq8 opt $1 $2 $3 $4 $5 $6 $7 $8 $9 ${10} ${11} > $2.log 2>&1
rm -f $2.run; ./w/vpq8 run $2 $3 ${12} 77 50 $2.run 50; python3 -I w/pool.py $2.run > $2.res
# extg.py IN OUT dt1,dt2,...: append physical layers with the given steps (symmetric Trotter each)
import sys
L=open(sys.argv[1]).read().split('\n'); h=L[0].split(); n=int(h[4])
P=[[float(x) for x in l.split()] for l in L[1:n+2]]; NB=112;N=64
for dt in map(float,sys.argv[3].split(',')):
    P[-1][:NB]=[x+dt/2 for x in P[-1][:NB]]; P.append([dt/2]*NB+[0.]*(2*N)+[8*dt]*N); n+=1
h[4]=str(n); open(sys.argv[2],'w').write(' '.join(h)+'\n'+'\n'.join(' '.join('%.9g'%x for x in p) for p in P)+'\n')
````

### TOOL CALL Bash  2026-12-26T10:04:15

````
command:
cd /WORK/PC-8300012; python3 -I - <<'E'
import numpy as np
for f in ('w/E.par','w/g3.par','w/r1f.par'):
    L=open(f).read().split('\n');n=int(L[0].split()[4]);print(f,L[0])
    for k in range(n+1):
        x=np.array(L[k+1].split(),float);b,r,m,g=x[:112],x[112:176],x[176:240],x[240:304]
        print(k,'hop %.4f sd %.4f rho %.4f sd %.4f |m| %.4f g %.4f sd %.4f'%(b.mean(),b.std(),r.mean(),r.std(),abs(m).mean(),g.mean(),g.std()))
E
````

### TOOL RESULT  2026-12-26T10:04:15

````
w/E.par 8 8 28 8 6
0 hop 1.0422 sd 0.0663 rho -0.0890 sd 0.2009 |m| 0.2446 g 0.0000 sd 0.0000
1 hop 0.0908 sd 0.0282 rho 0.0367 sd 0.0093 |m| 0.0172 g 1.0631 sd 0.2344
2 hop 0.1022 sd 0.0268 rho 0.0361 sd 0.0105 |m| 0.0143 g 1.0194 sd 0.2540
3 hop 0.0970 sd 0.0241 rho 0.0357 sd 0.0115 |m| 0.0101 g 0.8688 sd 0.2108
4 hop 0.1116 sd 0.0289 rho 0.0350 sd 0.0093 |m| 0.0076 g 0.9411 sd 0.1413
5 hop 0.1113 sd 0.0147 rho 0.0331 sd 0.0129 |m| 0.0071 g 0.9412 sd 0.0649
6 hop 0.0417 sd 0.0063 rho 0.0114 sd 0.0065 |m| 0.0062 g 0.8057 sd 0.0196
w/g3.par 8 8 28 8 9
0 hop 1.0422 sd 0.0663 rho -0.0890 sd 0.2009 |m| 0.2446 g 0.0000 sd 0.0000
1 hop 0.0908 sd 0.0282 rho 0.0367 sd 0.0093 |m| 0.0172 g 1.0631 sd 0.2344
2 hop 0.1022 sd 0.0268 rho 0.0361 sd 0.0105 |m| 0.0143 g 1.0194 sd 0.2540
3 hop 0.0970 sd 0.0241 rho 0.0357 sd 0.0115 |m| 0.0101 g 0.8688 sd 0.2108
4 hop 0.1116 sd 0.0289 rho 0.0350 sd 0.0093 |m| 0.0076 g 0.9411 sd 0.1413
5 hop 0.1113 sd 0.0147 rho 0.0331 sd 0.0129 |m| 0.0071 g 0.9412 sd 0.0649
6 hop 0.0817 sd 0.0063 rho 0.0114 sd 0.0065 |m| 0.0062 g 0.8057 sd 0.0196
7 hop 0.0650 sd 0.0000 rho 0.0000 sd 0.0000 |m| 0.0000 g 0.6400 sd 0.0000
8 hop 0.0400 sd 0.0000 rho 0.0000 sd 0.0000 |m| 0.0000 g 0.4000 sd 0.0000
9 hop 0.0150 sd 0.0000 rho 0.0000 sd 0.0000 |m| 0.0000 g 0.2400 sd 0.0000
w/r1f.par 8 8 28 8 5
0 hop 1.0415 sd 0.0588 rho -0.0888 sd 0.1909 |m| 0.2483 g 0.0000 sd 0.0000
1 hop 0.0942 sd 0.0236 rho 0.0244 sd 0.0102 |m| 0.0070 g 1.0584 sd 0.2333
2 hop 0.1002 sd 0.0315 rho 0.0239 sd 0.0122 |m| 0.0092 g 1.0249 sd 0.2534
3 hop 0.0959 sd 0.0214 rho 0.0235 sd 0.0129 |m| 0.0095 g 0.8714 sd 0.2004
4 hop 0.1069 sd 0.0215 rho 0.0230 sd 0.0104 |m| 0.0082 g 0.9447 sd 0.1451
5 hop 0.0530 sd 0.0079 rho 0.0215 sd 0.0136 |m| 0.0077 g 0.9442 sd 0.0659
````

### TOOL CALL Bash  2026-12-26T10:04:38

````
command:
cd /WORK/PC-8300012; kill 1382641; ps -eo pid,args | grep 'w/h3.par' | grep -v grep | wc -l; grep -n -E "Q1|Q2|E\.par|mu" notes.md | head -30; ls w/*.log | tail -30 | tr '\n' ' '; head -3 w/Q1.par.log; tail -3 w/Q1.par.log; grep -n 'printf' out/src/vpq.cpp | cut -c1-220 | head -20
````

### TOOL RESULT  2026-12-26T10:04:38

````
13
24:- I (E + nnn) -0.6979(4) s .64: NNN hopping no help. Frontier exchange rate along Theta is only ~0.036 (total energy per ln sign), so mu = .15 was too big. OPENBLAS_CORETYPE=SkylakeX is ~20 % faster.
25:- J = E (vp2 format, h2.par) with mu = .03, 20 % faster cores.
26:- 09:42 Papers: 2611.16430 (MR-nVAFQMC, multi reference + discrete symmetry projection, empirical E(tau)=Einf+a tau^-3), 2612.06824 (spin projected VAFQMC). CITE BOTH.
29:- 09:41 vp3 (singlet projection by sampling) verified against enumeration on 3 small cases, but on 8x8 sign .86 -> .015 (r1f), 0 (E). DEAD END. H (bond layers) -0.6973(5) s .74: no help. J (mu .03) -0.6980(4) s .67: no help.
35:- Now: E(Theta) of E.par with +1,+2 layers of dt .2 (E_2a, E_2b) to see the slope.
39:- Now optimise graded states: P1 = r1f+[.06,.03,.015], P2 = E+[.05,.025] (go7.sh, mu .03, mask 63).
41:- 10:02 with CUT 400: Q1 (g2 optimised) -0.6982(4) s .51, Q2 (r1f+[.06,.03,.015] optimised) -0.6975(4) s .67. Hops stable now (bias confirmed) but no gain: parameters converged.
46:Per layer strengths (g, hop) optimised on 2x4 (3+3): optimum has nearly equal g/U and hop amplitudes that GROW away from the middle
w/A.par.log w/B.par.log w/C.par.log w/D.par.log w/E.par.log w/F.par.log w/H.par.log w/I.par.log w/J.par.log w/K1.par.log w/K2.par.log w/K3.par.log w/P1.par.log w/P2.par.log w/Q1.par.log w/Q2.par.log w/opt1.log w/opt2.log w/opt3.log w/p1.par.log w/p2.par.log w/p3.par.log w/r1.par.log w/r1f.par.log w/r3.par.log    0 E/N -0.69745(0.00220) sign 0.5173 sd(e) 8.50 |g| 7.831 t 1
   5 E/N -0.70414(0.00353) sign 0.5317 sd(e) 8.85 |g| 7.656 t 8
  10 E/N -0.70323(0.00331) sign 0.4930 sd(e) 8.55 |g| 7.570 t 15
layer 6 hop 0.0656 g 0.8146
layer 7 hop 0.0499 g 0.4018
layer 8 hop 0.0255 g 0.4096
33:void wr(const char*f,const Par&P){FILE*h=fopen(f,"w");fprintf(h,"%d %d %d %.10g %d\n",Lx,Ly,Ne,U,P.n);for(size_t i=0;i<P.p.size();i++)fprintf(h,"%.9g%c",P.p[i],(i+1)%P.bl()?' ':'\n');fclose(h);}
127:  M g[2];double ls;double E=ex(P,g,ls);printf("E exact enumeration %.10f per site, log sign %.6g\n",E/N,ls);double worst=0;mt19937_64 r(3);for(int t=0;t<24;t++){size_t i=r()%P.p.size();if(i<(size_t)P.bl()&&i>=(size_t
133:     double el=now()-t0;fprintf(h,"%d %ld %d %.10g %.10g %.10g %.10g %.10g %.6g %.6g %.1f\n",w,b++,cnt,a[1],a[0],a[2],a[4],a[3],sq/cnt,ma,el);nx=el/b;if(el+nx>sec)break;}fflush(h);_exit(0);}k.push_back(p);}
137:  FILE*h=fopen(v[7],"w");setvbuf(h,0,_IOLBF,1<<16);for(int t=0;t<nt;t++)for(int i=0;i<nb;i++)fprintf(h,"%.17g ",cb[i]);for(int t=0;t<nt;t++)for(int i=0;i<nb;i++)fprintf(h,"%.17g ",wb[i]/nt);fprintf(h,"\n");fflush(h);
139:     string l;char q[40];for(double x:a){snprintf(q,40,"%.8g ",x);l+=q;}l+="\n";fputs(l.c_str(),h);fflush(h);}_exit(0);}k.push_back(p);}for(auto p:k)waitpid(p,0,0);return 0;}
153:    if(t%5==0||t==it-1){printf("%4d E/N %.5f(%.5f) sign %.4f sd(e) %.2f |g| %.3f t %.0f\n",t,E/N,ve/N,S,sqrt(x[3]/x[2]),sqrt(gn),now()-t0);fflush(stdout);}}
155:  for(int k=1;k<=P.n;k++){double a=0,b=0;for(int j=0;j<NBd;j++)a+=P.b(k)[j]/NBd;for(int i=0;i<N;i++)b+=P.b(k)[NBd+2*N+i]/N;printf("layer %d hop %.4f g %.4f\n",k,a,b);}return 0;}
````

### TOOL CALL Bash  2026-12-26T10:04:42

````
command:
cd /WORK/PC-8300012; cat > w/sched2.py <<'E'
import sys;sys.argv=['x']
exec(open('w/sched.py').read().split("if __name__")[0])
# how much of the gain is the trial: weaker/better trial by free electrons (m=0) and by m
for m in (0.,.3,.6):
    A=Ex(2,4,3,m)
    print('m',m,'exact proj .7: %.6f'%A.exact(.7), 'uniform 7: %.6f'%A.E(*sym([.1]*7)),'graded .1*5,.1/.06/.04: %.6f'%A.E(*sym([.1]*5+[.1,.06,.04])), 'taper: %.6f'%A.E([.8]*7,[.377,.231,.152,.11,.094,.08,.046]),'mild: %.6f'%A.E([.8]*7,[.2,.16,.13,.11,.09,.08,.046]),'E-like: %.6f'%A.E([1.063,1.019,.869,.941,.941,.806],[.0908,.1022,.0970,.1116,.1113,.0417]),'E taper %.6f'%A.E([1.063,1.019,.869,.941,.941,.806],[.35,.22,.15,.12,.1,.045]),flush=True)
E
timeout 60 /TOOLS/python3 -I w/sched2.py
````

### TOOL RESULT  2026-12-26T10:04:43

````
m 0.0 exact proj .7: -0.711359 uniform 7: -0.710458 graded .1*5,.1/.06/.04: -0.711003 taper: -0.711703 mild: -0.711450 E-like: -0.710847 E taper -0.711623
m 0.3 exact proj .7: -0.706495 uniform 7: -0.704921 graded .1*5,.1/.06/.04: -0.705451 taper: -0.709812 mild: -0.707766 E-like: -0.703939 E taper -0.709119
m 0.6 exact proj .7: -0.697341 uniform 7: -0.694639 graded .1*5,.1/.06/.04: -0.695144 taper: -0.706098 mild: -0.700758 E-like: -0.691271 E taper -0.704282
````

### TOOL CALL Bash  2026-12-26T10:04:53

````
command:
cd /WORK/PC-8300012; cat > w/hops.py <<'E'
# hops.py IN OUT h1,h2,...[/g1,g2,..] [mscale] : set mean hop (and mean g) of each layer, keeping the pattern
import sys
L=open(sys.argv[1]).read().split('\n'); h=L[0].split(); n=int(h[4])
P=[[float(x) for x in l.split()] for l in L[1:n+2]]; NB=112;N=64
a=sys.argv[3].split('/'); H=list(map(float,a[0].split(','))); G=list(map(float,a[1].split(','))) if len(a)>1 else None
for k in range(1,n+1):
    p=P[k]; m=sum(p[:NB])/NB; p[:NB]=[x*H[k-1]/m for x in p[:NB]]
    if G: m=sum(p[-N:])/N; p[-N:]=[x*G[k-1]/m for x in p[-N:]]
if len(sys.argv)>4: P[0][NB+N:NB+2*N]=[x*float(sys.argv[4]) for x in P[0][NB+N:NB+2*N]]
open(sys.argv[2],'w').write(' '.join(h)+'\n'+'\n'.join(' '.join('%.9g'%x for x in p) for p in P)+'\n')
E
python3 -I w/hops.py w/g3.par w/T1.par .35,.24,.18,.15,.13,.1,.075,.045,.015
python3 -I w/hops.py w/g3.par w/T2.par .2,.17,.14,.13,.12,.095,.07,.042,.015
(bash w/mf.sh w/T1.par 6 75 1 & bash w/mf.sh w/T2.par 6 75 1 & wait); cat w/T?.par.r1; python3 -I w/pool.py w/h?.par.t1
````

### TOOL RESULT  2026-12-26T10:06:08

````
w/T1.par.t1 sign 0.3833 E -0.69010(0.00061 walkers)(0.00054 bins) S2 3.219 simple 0.00000(0.00000) bins 4858 kurt 3.0
w/T2.par.t1 sign 0.3757 E -0.69647(0.00056 walkers)(0.00058 bins) S2 2.904 simple 0.00000(0.00000) bins 4938 kurt 3.3
w/h1.par.t1 sign 0.3710 E -0.69928(0.00010 walkers)(0.00052 bins) S2 2.572 simple 0.00000(0.00000) bins 7122 kurt 3.3
w/h2.par.t1 sign 0.1339 E -0.70104(0.00130 walkers)(0.00111 bins) S2 2.600 simple 0.00000(0.00000) bins 11871 kurt 3.2
w/h3.par.t1 sign 0.0419 E -0.70152(0.00290 walkers)(0.00284 bins) S2 2.576 simple 0.00000(0.00000) bins 18598 kurt 3.2
````

### TOOL CALL Bash  2026-12-26T10:06:52

````
command:
cd /WORK/PC-8300012; cat >> notes.md <<'E'
10:12 Outer-hop taper on 8x8: T1 -0.6901(6), T2 -0.6965(6), sign .38: WORSE. The 2x4 optimum does not transfer (stripe trial already optimised). DEAD END.
E(Theta) family F_k = E+[.1]*k+[.05,.03]: k=1 (h1) -0.69928(52) s .371, k=3 (h2) -0.70104(111) s .134, k=5 (h3) -0.7015(28) s .042.
Exchange ~ .00056 per site per ln sign. For a 6 h x 20 core run the best k is about 3 (sigma about 8e-5).
E
cat > w/sched3.py <<'E'
import sys;sys.argv=['x']
exec(open('w/sched.py').read().split("if __name__")[0])
A=Ex(2,4,3,.3);B=Ex(3,3,4,.3)
base=[.12]*6
def E(X,a,f=None):
    g,t=sym(base+a); return X.E(g,t)
import warnings
S={'h2 .1*3,.05,.03':[.1]*3+[.05,.03]}
T=.38
def geo(n,r):
    a=np.array([r**i for i in range(n)]);return list(T*a/a.sum())
for n in (4,5,6,7,8,10):
    for r in (1.,.9,.8,.7,.6): S['geo n%d r%.1f'%(n,r)]=geo(n,r)
S['fine 38x.01']=[.01]*38
for k,a in S.items(): print('%-18s 2x4 %.6f 3x3 %.6f'%(k,E(A,a),E(B,a)))
for n in (5,7):
    a0=geo(n,.8);u=sym(base+a0)
    def f(p,X=A):
        w=np.exp(p[:n]);g=8*T*w/w.sum();return X.E(u[0][:6]+list(g),list(u[1][:5])+list(np.abs(p[n:])))
    r=minimize(f,np.r_[np.log(a0),u[1][5:]],method='BFGS',options=dict(maxiter=60));w=np.exp(r.x[:n])
    print('free n',n,'2x4 %.6f 3x3 %.6f'%(r.fun,f(r.x,B)),'dt',np.round(T*w/w.sum(),3),'hop',np.round(abs(r.x[n:]),3),flush=True)
E
timeout 60 /TOOLS/python3 -I w/sched3.py
````

### TOOL RESULT  2026-12-26T10:06:53

````
h2 .1*3,.05,.03    2x4 -0.710348 3x3 -0.545885
geo n4 r1.0        2x4 -0.709985 3x3 -0.545471
geo n4 r0.9        2x4 -0.710151 3x3 -0.545660
geo n4 r0.8        2x4 -0.710237 3x3 -0.545757
geo n4 r0.7        2x4 -0.710251 3x3 -0.545770
geo n4 r0.6        2x4 -0.710174 3x3 -0.545676
geo n5 r1.0        2x4 -0.710300 3x3 -0.545831
geo n5 r0.9        2x4 -0.710385 3x3 -0.545928
geo n5 r0.8        2x4 -0.710417 3x3 -0.545965
geo n5 r0.7        2x4 -0.710404 3x3 -0.545948
geo n5 r0.6        2x4 -0.710323 3x3 -0.545851
geo n6 r1.0        2x4 -0.710418 3x3 -0.545967
geo n6 r0.9        2x4 -0.710466 3x3 -0.546022
geo n6 r0.8        2x4 -0.710479 3x3 -0.546036
geo n6 r0.7        2x4 -0.710459 3x3 -0.546012
geo n6 r0.6        2x4 -0.710380 3x3 -0.545917
geo n7 r1.0        2x4 -0.710470 3x3 -0.546027
geo n7 r0.9        2x4 -0.710500 3x3 -0.546061
geo n7 r0.8        2x4 -0.710505 3x3 -0.546066
geo n7 r0.7        2x4 -0.710483 3x3 -0.546040
geo n7 r0.6        2x4 -0.710406 3x3 -0.545948
geo n8 r1.0        2x4 -0.710497 3x3 -0.546057
geo n8 r0.9        2x4 -0.710517 3x3 -0.546080
geo n8 r0.8        2x4 -0.710517 3x3 -0.546080
geo n8 r0.7        2x4 -0.710496 3x3 -0.546055
geo n8 r0.6        2x4 -0.710419 3x3 -0.545964
geo n10 r1.0       2x4 -0.710520 3x3 -0.546084
geo n10 r0.9       2x4 -0.710530 3x3 -0.546095
geo n10 r0.8       2x4 -0.710528 3x3 -0.546093
geo n10 r0.7       2x4 -0.710507 3x3 -0.546068
geo n10 r0.6       2x4 -0.710431 3x3 -0.545977
fine 38x.01        2x4 -0.710540 3x3 -0.546107
free n 5 2x4 -0.711602 3x3 -0.546171 dt [0.066 0.078 0.084 0.082 0.07 ] hop [0.368 0.088 0.084 0.071 0.052 0.04 ]
free n 7 2x4 -0.711640 3x3 -0.546148 dt [0.052 0.066 0.071 0.064 0.053 0.042 0.033] hop [0.36  0.078 0.077 0.063 0.047 0.033 0.023 0.031]
````

### TOOL CALL Bash  2026-12-26T10:07:12

````
command:
cd /WORK/PC-8300012; ps -eo pid,etimes,args | grep 'w/fast w/h' | grep -v grep | awk '{print $1,$2,$5}' | head -20; grep -n 'seed' out/src/fast.cpp | cut -c1-200 | head; mkdir -p out/states out/runs
cp w/E.par out/states/base.par
python3 -I w/extg.py w/E.par out/states/F1.par .04,.03,.02
python3 -I w/extg.py w/E.par out/states/F2.par .06,.05,.04,.03
python3 -I w/extg.py w/E.par out/states/F3.par .08,.07,.055,.045,.03
python3 -I w/extg.py w/E.par out/states/F4.par .1,.085,.07,.055,.04,.03
head -1 -q out/states/*.par; sha256sum out/states/*.par | tee out/states/SHA256SUMS; date -u
````

### TOOL RESULT  2026-12-26T10:07:13

````
1382639 275 6
1382640 275 3
1382642 275 6
1382643 275 6
1382644 275 6
1382645 275 6
1382646 275 6
1382647 275 6
1382648 275 11
1382649 275 11
1382650 275 3
1382651 275 11
1382652 275 3
1382653 275 11
1382654 275 3
1382655 275 11
1382656 275 11
1382657 275 11
1382658 275 11
1382659 275 11
3:// usage: fast PARAMS nproc seconds seed therm OUT sweeps_per_bin
44: void init(uint64_t seed){g.seed(seed);s.resize(T*N);for(auto&q:s)q=(g()>>40)&1?1:-1;for(int f=0;f<2;f++){R[f].resize(T);L[f].resize(T);ev[f].resize(2*T*N);hp[f].resize(T);for(int l=0;l<T;l++){Laye
73:int main(int c,char**v){if(c<8||!load(v[1]))return 1;int np=atoi(v[2]);double sec=atof(v[3]);long seed=atol(v[4]);int th=atoi(v[5]),pb=atoi(v[7]);FILE*h=fopen(v[6],"a");setvbuf(h,0,_IOLBF,1<<16);
74: for(int w=0;w<np;w++)if(!fork()){Sim*p=new Sim;Sim&s=*p;s.init(seed*1000003ULL+w);double t0=now(),err=0;for(int i=0;i<th;i++){s.sweepup(0,T);s.sweepdn(0,T);}
8 8 28 8 9
8 8 28 8 10
8 8 28 8 11
8 8 28 8 12
8 8 28 8 6
6b04924045528b565879bbdff3c48eb2440e67fd900a38c115bec0a097a6486f  out/states/F1.par
1e467eb36005e5b75a079195b464728c75fec28aee46e3649ff7ab5cc85f3915  out/states/F2.par
50034bab8880bd3d221aea50c83d3d125327990c23b1afd7d45aef257ee1bc7a  out/states/F3.par
6aa4d6cac35d73c83ccc716c9caf9d71aa85384f44e369045802ab4f7a9c9974  out/states/F4.par
1feac9dcc1583f26935885f17d525a9666812e3e60561ece001166cbc95d5689  out/states/base.par
Sat Dec 26 10:07:13 UTC 2026
````

### TOOL CALL Bash  2026-12-26T10:07:22

````
command:
cd /WORK/PC-8300012; P=$(ps -u $USER -o pid,args | awk '$2=="./w/fast" && $3 ~ /^w\/h[123].par$/{print $1}'); for p in $P; do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done; sleep 1; python3 -I w/pool.py w/h?.par.t1
export OPENBLAS_NUM_THREADS=1
for a in "4 9 4001" "3 3 3001" "2 3 2001" "1 3 1001"; do set -- $a; setsid nohup ./w/fast out/states/F$1.par $2 7300 $3 100 out/runs/A_F$1.txt 2000 > w/A_F$1.log 2>&1 & done
sleep 2; ps -u $USER -o pid,args | grep 'w/fast' | grep -v grep | wc -l; date -u
cat >> notes.md <<'E'
10:08 h runs stopped (final pooled: see w/h?.par.t1). FIXED family in out/states: F_k = E(base.par)+ graded tails T=.09,.18,.28,.38 (F4 main, 12 layers).
Phase A production started 10:08 UTC: out/runs/A_F{1,2,3,4}.txt, seeds 1001,2001,3001,4001, procs 3,3,3,9, 7300 s (ends ~12:10). No earlier data of these states exist.
Plan: at ~12:15 launch detached phase B (about 5.8 h, 20 procs, mostly F4), end with DONE WAITING. Meanwhile write verify.py, proof.md etc.
E
cat >> out/log.md <<'E'

## 2026-12-26 09:52 to 10:08 UTC
- Energy against projection time from the best optimised 6-layer state with extra layers (.1 per layer, .05, .03 at the end): total times 1.46, 1.86, 2.26 gave -0.6993(5), -0.7010(11), -0.7015(28), signs .37, .13, .04.
- Exact tests on 2x4 and 3x3: steps that shrink geometrically towards the middle lose the least energy.
- Dead end: larger hop amplitudes in the outer layers. They help on 2x4 and 3x3 but raise the 8x8 energy by .003 to .009.
- State family F1 to F4 fixed (files in states/). Production with fresh seeds started at 10:08 UTC. No data of these four states existed before.
E
````

### TOOL RESULT  2026-12-26T10:07:25

````
w/h1.par.t1 sign 0.3710 E -0.69912(0.00014 walkers)(0.00044 bins) S2 2.571 simple 0.00000(0.00000) bins 9597 kurt 3.2
w/h2.par.t1 sign 0.1343 E -0.70016(0.00093 walkers)(0.00095 bins) S2 2.595 simple 0.00000(0.00000) bins 15996 kurt 3.2
w/h3.par.t1 sign 0.0414 E -0.70151(0.00254 walkers)(0.00247 bins) S2 2.589 simple 0.00000(0.00000) bins 25070 kurt 3.2
[1]   Done                    setsid nohup ./w/fast out/states/F$1.par $2 7300 $3 100 out/runs/A_F$1.txt 2000 > w/A_F$1.log 2>&1
[2]   Done                    setsid nohup ./w/fast out/states/F$1.par $2 7300 $3 100 out/runs/A_F$1.txt 2000 > w/A_F$1.log 2>&1
[3]-  Done                    setsid nohup ./w/fast out/states/F$1.par $2 7300 $3 100 out/runs/A_F$1.txt 2000 > w/A_F$1.log 2>&1
[4]+  Done                    setsid nohup ./w/fast out/states/F$1.par $2 7300 $3 100 out/runs/A_F$1.txt 2000 > w/A_F$1.log 2>&1
22
Sat Dec 26 10:07:25 UTC 2026
````

### TOOL CALL Bash  2026-12-26T10:07:53

````
command:
cd /WORK/PC-8300012; wc out/verify_core.py; cat out/verify_core.py; tail -2 out/runs/A_F4.txt; ls out/
````

### TOOL RESULT  2026-12-26T10:07:53

````
99  840 5792 out/verify_core.py
import numpy as np, itertools, math
def lattice(Lx, Ly):
    b = []
    for y in range(Ly):
        for x in range(Lx):
            i = x + Lx*y
            if x+1 < Lx: b.append((i, i+1))
            if y+1 < Ly: b.append((i, i+Lx))
    return b
class State:
    """Parameters -> matrices. Layer order: |psi> = W_n V_n ... W_1 V_1 |P>, V = exp(-sum g_i n_iu n_id), W = exp(-K)."""
    def __init__(s, text):
        t = text.split(); s.Lx, s.Ly, s.Ne = map(int, t[:3]); s.U = float(t[3]); s.n = int(t[4])
        s.N = s.Lx*s.Ly; s.bonds = lattice(s.Lx, s.Ly); nb = len(s.bonds); B = nb+3*s.N
        p = np.array(t[5:], float); assert p.size == (s.n+1)*B; p = p.reshape(s.n+1, B)
        s.H1 = np.zeros((s.N, s.N))
        for i, j in s.bonds: s.H1[i, j] = s.H1[j, i] = -1
        def K(q, sp):
            k = np.zeros((s.N, s.N))
            for (i, j), v in zip(s.bonds, q[:nb]): k[i, j] = k[j, i] = -v
            return k + np.diag(q[nb:nb+s.N] + sp*q[nb+s.N:nb+2*s.N])
        s.P = []; s.W = [[], []]; s.KM = [[], []]
        for f, sp in enumerate((1, -1)):
            e, v = np.linalg.eigh(K(p[0], sp)); s.P.append(v[:, :s.Ne])
            for l in range(1, s.n+1):
                k = K(p[l], sp); e, v = np.linalg.eigh(k); s.W[f].append((v*np.exp(-e)) @ v.T); s.KM[f].append(k)
        s.g = p[1:, nb+2*s.N:]; assert (s.g > 0).all(); s.a = np.arccosh(np.exp(s.g/2))
def fock_energy(s):
    """Exact energy of the state in the full many-body space of a small lattice. No auxiliary fields, no determinant formulas for overlaps."""
    occ = list(itertools.combinations(range(s.N), s.Ne)); D = len(occ)
    minors = lambda A: np.array([[np.linalg.det(A[np.ix_(a, b)]) for b in occ] for a in occ])
    n = np.zeros((D, s.N)); 
    for k, a in enumerate(occ): n[k, list(a)] = 1
    psi = np.outer(*[np.array([np.linalg.det(s.P[f][list(a), :]) for a in occ]) for f in (0, 1)])
    for l in range(s.n):
        psi = psi*np.exp(-np.einsum('i,ai,bi->ab', s.g[l], n, n)); psi = minors(s.W[0][l]) @ psi @ minors(s.W[1][l]).T
    # hopping in the many-body space, with fermion signs
    index = {a: k for k, a in enumerate(occ)}; T = np.zeros((D, D))
    for k, a in enumerate(occ):
        for i, j in s.bonds:
            for p, q in ((i, j), (j, i)):          # c+_p c_q
                if q in a and p not in a:
                    b = list(a); sg = (-1)**b.index(q); b.remove(q); b2 = sorted(b+[p]); sg *= (-1)**b2.index(p); T[index[tuple(b2)], k] -= sg
    Hp = T @ psi + psi @ T.T + s.U*(n @ n.T)*psi
    return float((psi*Hp).sum()/(psi*psi).sum())
class Walkers:
    """Batch of independent field configurations. Slices 0..2n-1: ket layers 1..n, then bra layers n..1."""
    def __init__(w, s, nw, seed, fields=None):
        w.s, w.nw, w.T = s, nw, 2*s.n; w.rng = np.random.default_rng(seed)
        w.lay = [l if l < s.n else 2*s.n-1-l for l in range(w.T)]
        w.x = (w.rng.integers(0, 2, (w.T, nw, s.N))*2-1).astype(float) if fields is None else fields
        w.hop = [[None]*w.T for _ in (0, 1)]
        for f in (0, 1):
            for l in range(w.T-1): w.hop[f][l] = s.W[f][s.n-1] @ s.W[f][s.n-1] if l == s.n-1 else s.W[f][l if l < s.n else 2*s.n-2-l]
        one = lambda f: np.broadcast_to(s.P[f], (nw,)+s.P[f].shape).copy()
        w.R = [[one(f) for _ in range(w.T)] for f in (0, 1)]; w.L = [[one(f) for _ in range(w.T)] for f in (0, 1)]
        for l in range(w.T-1, 0, -1): w.down(l)
    def v(w, f, l): k = w.lay[l]; return np.exp((1-2*f)*w.s.a[k]*w.x[l]-w.s.g[k]/2)[:, :, None]
    def down(w, l):
        for f in (0, 1): w.L[f][l-1] = w.hop[f][l-1] @ (w.v(f, l)*w.L[f][l])
    def up(w, l):
        for f in (0, 1): w.R[f][l+1] = w.hop[f][l] @ (w.v(f, l)*w.R[f][l])
    @staticmethod
    def green(R, L): S = np.swapaxes(L, 1, 2) @ R; sg, lg = np.linalg.slogdet(S); return (R @ np.linalg.solve(S, np.swapaxes(L, 1, 2))), sg, lg
    def update(w, l):
        s = w.s; G = [w.green(w.v(f, l)*w.R[f][l], w.L[f][l])[0] for f in (0, 1)]; 
[... 2018 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T10:07:58

````
command:
cd /WORK/PC-8300012; cat > w/etheta.py <<'E'
# exact E(T) curves on small lattices from mean-field trial + coarse start, then fits
import sys,numpy as np;sys.argv=['x']
exec(open('w/sched.py').read().split("if __name__")[0])
from scipy.sparse.linalg import LinearOperator,eigsh
for (Lx,Ly,Ne,m) in ((3,3,4,.3),(3,4,5,.3),(3,4,4,.3),(2,6,5,.3)):
    X=Ex(Lx,Ly,Ne,m);D=X.T.shape[0]
    op=LinearOperator((D*D,D*D),matvec=lambda v:(lambda p:(X.T@p+p@X.T+8*X.d*p).ravel())(v.reshape(D,D)))
    E0=eigsh(op,k=2,which='SA')[0]/X.N
    out=[]
    for T in (0,.09,.18,.28,.38,.5,.8,1.2,2.,3.):
        r=[.1]*7;tail=[]
        if T: 
            n=max(3,int(T/.06));a=.8**np.arange(n);tail=list(T*a/a.sum()) if T<.6 else [.05]*int(T/.05-1)+[.03,.02]
        out.append((T,X.E(*sym(r+tail))-E0.min()))
    print(Lx,Ly,Ne,'E0 %.6f gap %.3f'%(E0.min(),abs(E0[1]-E0[0])*X.N),' '.join('%.2f:%.5f'%o for o in out),flush=True)
E
timeout 100 /TOOLS/python3 -I w/etheta.py
````

### TOOL RESULT  2026-12-26T10:09:38

````
Exit code 124
3 3 4 E0 -0.560139 gap 0.067 0.00:0.01751 0.09:0.01599 0.18:0.01533 0.28:0.01474 0.38:0.01417 0.50:0.01364 0.80:0.01263 1.20:0.01170 2.00:0.00988 3.00:0.00819
3 4 5 E0 -0.668990 gap 0.119 0.00:0.00945 0.09:0.00794 0.18:0.00726 0.28:0.00665 0.38:0.00605 0.50:0.00549 0.80:0.00445 1.20:0.00355 2.00:0.00212 3.00:0.00119
````

### TOOL CALL Bash  2026-12-26T10:09:59

````
command:
cd /WORK/PC-8300012; python3 -I - <<'E'
core=open('out/verify_core.py').read()
head='''#!/usr/bin/env python3
"""Checker for PC-4354, block H11: Hubbard model, 8x8 sites with open edges, t=1, U=8, 28 electrons of each spin, T=0.
Usage:  python3 -I verify.py                                      all claims (one core, under 10 minutes)
        python3 -I verify.py remeasure STATE SECONDS SEED OUT     longer independent measurement of a stored state
This file is written in numpy only. It shares no code with the C++ sampler in src/fast.cpp that produced the data."""
import os, sys
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_k] = "1"
import time, hashlib
'''
tail='''
HERE = os.path.dirname(os.path.abspath(__file__))
def ratio(rows):
    """rows: (den, num) per block. Ratio of sums with a delete-one jackknife error."""
    a = np.asarray(rows, float); S = a.sum(0); j = (S[1]-a[:, 1])/(S[0]-a[:, 0]); n = len(a)
    return S[1]/S[0], math.sqrt((n-1)/n*((j-j.mean())**2).sum())
def remeasure(s, seconds, seed, nw=20, therm=40, out=None):
    """Independent measurement. Returns blocks of (sum sign, sum sign*e), one block per batch of sweeps."""
    w = Walkers(s, nw, seed); [w.sweep(False) for _ in range(therm)]; t0 = time.time(); B = []; cur = []
    while time.time()-t0 < seconds:
        o = w.sweep(); cur.append([sum(q[0].sum() for q in o)/len(o)/nw, sum((q[0]*q[2]).sum() for q in o)/len(o)/nw/s.N])
        if len(cur) == 5:
            B.append(np.mean(cur, 0)); cur = []
            if out: open(out, 'a').write('%.10g %.10g\\n' % tuple(B[-1]))
    return np.array(B)
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'remeasure':
    remeasure(State(open(sys.argv[2]).read()), float(sys.argv[3]), int(sys.argv[4]), out=sys.argv[5]); sys.exit(0)
'''
open('out/verify.py','w').write(head+core+tail)
E
rm out/verify_core.py
cp out/verify.py w/rem1.py
for k in 1 4; do setsid nohup python3 -I w/rem1.py remeasure out/states/F$k.par 6900 77$k out/runs/numpy_F$k.txt > w/numpy_F$k.log 2>&1 & done
sleep 45; wc -l out/runs/numpy_F?.txt; cat w/numpy_F?.log; NS=64 python3 -I w/pool.py out/runs/A_F1.txt out/runs/A_F2.txt out/runs/A_F3.txt out/runs/A_F4.txt; cat w/A_F*.log; date -u
````

### TOOL RESULT  2026-12-26T10:10:44

````
[1]-  Done                    setsid nohup python3 -I w/rem1.py remeasure out/states/F$k.par 6900 77$k out/runs/numpy_F$k.txt > w/numpy_F$k.log 2>&1
[2]+  Done                    setsid nohup python3 -I w/rem1.py remeasure out/states/F$k.par 6900 77$k out/runs/numpy_F$k.txt > w/numpy_F$k.log 2>&1
  9 out/runs/numpy_F1.txt
  5 out/runs/numpy_F4.txt
 14 total
out/runs/A_F1.txt sign 0.5249 E -0.69919(0.00035 walkers)(0.00041 bins) S2 2.498 simple 0.00000(0.00000) bins 131 kurt 2.7
out/runs/A_F2.txt sign 0.3691 E -0.69904(0.00044 walkers)(0.00057 bins) S2 2.521 simple 0.00000(0.00000) bins 120 kurt 2.7
out/runs/A_F3.txt sign 0.2356 E -0.69843(0.00076 walkers)(0.00097 bins) S2 2.545 simple 0.00000(0.00000) bins 111 kurt 2.9
out/runs/A_F4.txt sign 0.1368 E -0.69896(0.00122 walkers)(0.00097 bins) S2 2.556 simple 0.00000(0.00000) bins 305 kurt 3.0
Sat Dec 26 10:10:44 UTC 2026
````

### TOOL CALL WebSearch  2026-12-26T10:10:49

````
query:
Hubbard model 8x8 open boundary U=8 28 electrons each spin 1/8 doping ground state energy per site -0.6995 variational neural quantum state PEPS DMRG benchmark

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T10:10:50

````
query:
github.io OR Zenodo Hubbard model 8x8 open boundary conditions U=8 1/8 doping energy per site auxiliary-field Monte Carlo variational data code 2026

mode:
standard
````

### TOOL CALL Bash  2026-12-26T10:10:51

````
command:
cd /WORK/PC-8300012; T=/TOOLS/read_paper.py; for q in "8 *\\\\times *8" "8x8" "0.69"; do python3 -I $T 2612.39653 --grep "$q" | cut -c1-300 | head -14; done; sed -n 1,60p notes_literature.md | cut -c1-260 | grep -n -i -E "39653|69952|zenodo|0\.69" | head -20
````

### TOOL RESULT  2026-12-26T10:10:55

````
Web search results for query: "Hubbard model 8x8 open boundary U=8 28 electrons each spin 1/8 doping ground state energy per site -0.6995 variational neural quantum state PEPS DMRG benchmark"

Links: [{"title":"Solving the Hubbard model with Neural Quantum States","url":"https://arxiv.org/pdf/2507.02644"},{"title":"Enhancing Neural Network Backflow","url":"https://arxiv.org/html/2510.26906v1"},{"title":"Solving the Hubbard model with Neural Quantum States","url":"https://arxiv.org/html/2507.02644v1"},{"title":"Comparing Symmetrized Determinant Neural Quantum States for the Hubbard Model","url":"https://arxiv.org/pdf/2510.11710"},{"title":"Solving the Hubbard model with Neural Quantum States","url":"https://arxiv.org/html/2507.02644v2"},{"title":"Unifying view of fermionic neural network quantum states: From neural network backflow to hidden fermion determinant states","url":"https://arxiv.org/pdf/2311.09450"},{"title":"Beyond Variational Bias: Resolving Intertwined Orders in the Hubbard Model","url":"https://www.alphaxiv.org/abs/2604.21978v1"},{"title":"Backflow Transformations via Neural Networks for Quantum Many-Body Wave-Functions","url":"https://arxiv.org/pdf/1807.10770"},{"title":"Beyond Variational Bias: Resolving Intertwined Orders in the Hubbard Model","url":"https://www.alphaxiv.org/abs/2604.21978.md"},{"title":"Neuralized Fermionic Tensor Networks for Quantum Many-Body Systems","url":"https://arxiv.org/html/2506.08329v3"}]

The search didn't turn up the exact -0.6995 figure, but one source gives a close DMRG value for this setup.

- **DMRG reference:** The supplementary tables of arXiv:2507.02644 (Solving the Hubbard model with Neural Quantum States) include an open-boundary benchmark table. The DMRG row lists -0.68537, -0.70550, -0.69840, -0.71250 for the systems 16×4, 16×6, 8×8, and 16×8. Read in order, the 8×8 DMRG energy is -0.69840, which differs from your -0.6995. The table extraction may be misaligned, so check the original PDF before relying on this.
- **Same paper, PEPS and NQS:** The paper says its NQS achieve new state-of-the-art results by surpassing PEPS. The snippet lists PEPS at bond dimensions D=8 and D=10 with wall-time costs, but not their energies, so I couldn't confirm the PEPS or NQS 8×8 values.
- **Setup:** The same paper includes a figure on hole and spin density distributions in the ground state for Hubbard with U = 8 and hole doping δ = 1/8, for the pure Hubbard model with size 8 × 8 under OBC.
- **Other context:** Earlier work reached highly accurate results for various geometries of the Hubbard model up to 8×8 using hidden-fermion determinant states, per the same paper's introduction. Note that a paper by Viteritti et al. (arXiv:2604.21978) uses the 8×8 case with periodic boundaries and t′ = -0.2, so it is not directly comparable to an open-boundary t′=0 benchmark.


````

### TOOL RESULT  2026-12-26T10:10:56

````
Web search results for query: "github.io OR Zenodo Hubbard model 8x8 open boundary conditions U=8 1/8 doping energy per site auxiliary-field Monte Carlo variational data code 2026"

Links: [{"title":"zenodo.org","url":"https://zenodo.org/record/11934302"},{"title":"Efficient Simulation of the 2D Hubbard Model via Hilbert Space-Filling Curve Mapping","url":"https://arxiv.org/pdf/2512.02666"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2511.18644"},{"title":"Stripe order in the doped Hubbard model on the honeycomb lattice","url":"https://arxiv.org/pdf/2104.14152"},{"title":"Stripe versus superconductivity in the doped Hubbard model on the honeycomb lattice","url":"https://arxiv.org/pdf/2104.14160"},{"title":"arxiv.org","url":"https://arxiv.org/html/2510.25022v1"},{"title":"Published November 17, 2017 | Version v2","url":"https://zenodo.org/records/1118152"},{"title":"Fermionic Wave Functions from Neural-Network Constrained Hidden States","url":"https://arxiv.org/pdf/2111.10420"},{"title":"Published April 8, 2019 | Version v1","url":"https://zenodo.org/record/2632522"},{"title":"Ground state phase diagram of the doped Hubbard model on the 4-leg cylinder","url":"https://arxiv.org/pdf/1907.11728"}]

I found no Zenodo or github.io dataset that matches all the criteria (8x8, open boundaries, U=8, 1/8 doping, auxiliary-field Monte Carlo). The closest hits are:

- **arXiv 2512.02666** studies the system at 12.5% hole doping (density n=0.875) with U/t=8 and under OBC, using tensor networks. It reports energy per site for an 8x8 lattice, but it is a paper, not a data release. It also notes that QMC methods suffer from the sign problem at this doping, so it is not an auxiliary-field Monte Carlo study.
- **arXiv 2111.10420** gives variational energy per site in the Hubbard model in rectangular geometries of dimensions 4 × L at 1/8 hole doping (n=7/8) and U=8. The geometry is 4xL rather than 8x8, so it is only a partial match.
- **Zenodo** has a dataset, "Data for: Origin and fate of the pseudogap in the doped Hubbard model", but the snippet does not show lattice size or boundary conditions, so I can't confirm it fits. Other Zenodo hits are QMC datasets for the square lattice at half filling or extended Hubbard models, which don't match.

I did not search github.io directly, so a targeted search for those hosts or for an auxiliary-field QMC data release would be the next step.


````

### TOOL RESULT  2026-12-26T10:10:56

````
2:CLOSEST: arXiv 2502.13454 (Fig. 2 and its public data and DMRG scripts) for the number, arXiv 2612.03996 (VPQMC, Eq. 1) for the method, arXiv 2612.39653 (Fig. 1b, D = 40) for the newest energy on the same lattice
8:- The number is public several times. Variational energies at or below -0.69928 already exist: -0.69928(3), -0.69952, and a December 2026
11:- No public post answers block H11. I found no public code that reaches -0.6992 on this lattice, and no estimate of E0 with an
15:## Target 1: variational upper bound at or below -0.69928, error 1e-4 or better
18:<psi|H|psi>/<psi|psi> at most -0.69928 x 64, with a sampling error of at most 1e-4 x 64, and a program that measures it.
23:| 2502.13454, fPEPS D = 20 | -0.69928(3) | Numbers for every D in LiuWenyuan-Phy/2d-hubbard-data-fpeps-PRL2025, file Fig2. The repository holds no states and no fPEPS code |
24:| 2502.13454, DMRG m = 32000 | -0.69839706 | Scripts and outputs in hczhai/2d-hubbard-dmrg-2024, folder 03-8x8-N56, run with the open code block2 |
26:| 2507.02644, Table S2 | -0.69952, no error bar | A text search of the cached paper shows no code link |
27:| 2612.39653, line 62, fPEPS D = 40 | "our 8 x 8 energy matches Transformer NQS". The value is only in Fig. 1(b), and I did not read it off | No code or data link in the text |
28:| 2507.01856, Table 1 | -0.6955, and -0.6982 with a Lanczos step | Not checked |
30:- The public leaderboard QMBL (file data/Hubbard/square_64_O_28_8.json, 28 rows) has -0.69952 as its lowest variational row. Its last
31:  coverage check is dated 2026-11-26, so it misses 2612.39653.
35:Still new: a state that a short program can measure in minutes to hours on a normal machine, at or below -0.6993. That is a
36:reproduction, not a new value. A bound clearly below -0.69952 would be a new best value, as far as this search shows.
44:- -0.6993, variance extrapolation (2507.01856, line 289). It lies above the variational -0.69952, so it is not a valid E0.
45:- Zenodo record 25645697 (2026-12-26) certifies [-1.008, -0.6478] for 8 x 8, U = 8, 28 + 28. It is for the PERIODIC lattice, so it is not
````

### TOOL CALL Bash  2026-12-26T10:11:01

````
command:
cd /WORK/PC-8300012; T=/TOOLS/read_paper.py; python3 -I $T 2512.02666 | head -8 | cut -c1-300; for q in "8 *.times *8" "0\.69" "0\.70" "0.875"; do echo "== $q"; python3 -I $T 2512.02666 --grep "$q" | cut -c1-260 | head -10; done; sed -n 36,60p notes_literature.md | cut -c1-330; tail -30 out/sources.md | cut -c1-200
````

### TOOL RESULT  2026-12-26T10:11:02

````
cache file: /PAPERS/2512.02666.txt (820 lines)
# Efficient Simulation of the 2D Hubbard Model via Hilbert Space-Filling Curve Mapping

arXiv:2512.02666 (fetched 2026-12-26)

## Abstract

We investigate tensor network simulations of the two-dimensional Hubbard model by mapping the lattice onto a one-dimensional chain using space-filling curves. In particular, we focus on the Hilbert curve, whose locality-preserving structure minimizes the range of effective interactions in the mapped
== 8 *.times *8
== 0\.69
== 0\.70
== 0.875
  260: Away from half-filling, the Hubbard model exhibits even richer physics, including stripe order and $d$-wave superconductivity. The stripe order refers to the spontaneous formation of unidirectional charge and spin density modulations, while $d$-wave sup
  264: Figure 8 : Ground-state energy per site for the doped Hubbard model ($n=0.875$, $U/t=8$) on an $8\times 8$ lattice under OBC. The Hilbert mapping (blue) consistently achieves lower energies than the snake mapping (yellow) at comparable bond dimensions, 
reproduction, not a new value. A bound clearly below -0.69952 would be a new best value, as far as this search shows.

## Target 2: estimate of the true E0 with separate statistical and systematic errors

Abstract statement: the lowest eigenvalue of the same matrix, with an error that covers the bias of the extrapolation.

Found:
- -0.70449(129), DMRG extrapolation (2502.13454). This is the only direct estimate with an error bar that I found.
- -0.6993, variance extrapolation (2507.01856, line 289). It lies above the variational -0.69952, so it is not a valid E0.
- Zenodo record 25645697 (2026-12-26) certifies [-1.008, -0.6478] for 8 x 8, U = 8, 28 + 28. It is for the PERIODIC lattice, so it is not
  this target. I read the record description only, not its PDF or its code. It must be cited, because a reviewer will find it.

Still new: an E0 with an honest error well below 1.3e-3. This is the most original part of the plan.

## Route A: short-time projector Monte Carlo as a variational state

Abstract statement: for any product of one-body and on-site two-body exponentials applied to a Slater determinant, the energy of
the resulting vector is an upper bound, and auxiliary fields sample it with a sign that stays usable at short times.

Found:
- 2612.03996, "Differentiable Variational Projector Quantum Monte Carlo". Eq. (1) and lines 55 to 64 minimise the energy AFTER projection over
  a mean-field determinant and site-dependent Gutzwiller factors. Lines 147 to 151 treat doping 1/8 at U = 8 on 16 x 4 and 16 x 16.
  A search of the cached text finds no 8 x 8 result, no open boundaries and no code link. The supplement may not be in the cache.
- 2101.07045 (Sorella, VAFQMC). A variational state built from auxiliary fields, with "rigorous and accurate upper bounds" (line 904) at U = 8.
- 2308.08594 (Levy, Morales, Zhang). Optimised projector slices. Cylinders and periodic lattices (line 139), not fully open ones.
# Sources opened

- https://arxiv.org/abs/2502.13454 : text on Fig. 2 and Table 2. PEPS energy -0.69928(3), DMRG -0.69840 at m = 32000, extrapolated -0.70449(129),
  reference energies for 6 x 6 and 4 x 16.
- https://arxiv.org/abs/2507.02644 : Table S2. Neural state energy -0.69952 for 8 x 8 with open edges, no error bar.
- https://arxiv.org/abs/2507.01856 : Table 1 and Fig. 2. Tensor backflow -0.6955, with one Lanczos step -0.6982, extrapolated -0.6993.
- https://arxiv.org/abs/2506.08329 , https://arxiv.org/abs/2407.11779 : text search only. No 8 x 8 open-edge energy found.
- https://arxiv.org/abs/2611.26604 : text search and timing tables only. The 8 x 8 entries read there are timings.
- https://openrsi.foundation/openrsi-physics/hubbard-2d/ : parameters t = 1, U = 8 and the list of accepted results.
- https://openrsi.foundation/openrsi-physics/hubbard-2d/H11/ : target of the block, known values, no accepted results.
- https://arxiv.org/abs/2612.39653 : text on Fig. 1. fPEP
[... 1007 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T10:11:06

````
command:
cd /WORK/PC-8300012; sed -i "s#exec(open('out/verify_core.py').read().split('class State')\[0\])#import math\nexec('import numpy as np, itertools, math\\\\n'+open('w/rem1.py').read().split('import numpy as np, itertools, math')[1].split('class State')[0])#" w/sched.py; sed -n 1,6p w/sched.py | cut -c1-200
cat > w/e0test.py <<'E'
import sys,numpy as np;sys.argv=['x']
exec(open('w/sched.py').read().split("if __name__")[0])
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.optimize import least_squares
Ts=(.09,.18,.28,.38)
tails=[[.04,.03,.02],[.06,.05,.04,.03],[.08,.07,.055,.045,.03],[.1,.085,.07,.055,.04,.03]]
for (Lx,Ly,Ne) in ((2,4,3),(3,3,4),(3,4,5),(2,5,4),(2,6,5)):
  for m in (0.,.2,.4):
    X=Ex(Lx,Ly,Ne,m);D=X.T.shape[0]
    op=LinearOperator((D*D,D*D),matvec=lambda v:(lambda p:(X.T@p+p@X.T+8*X.d*p).ravel())(v.reshape(D,D)))
    if m==0.: E0=eigsh(op,k=1,which='SA',tol=1e-9)[0][0]/X.N
    e=np.array([X.E(*sym([.12]*6+t)) for t in tails])
    d=e-E0; r=[(e[0]-e[3]),d[3]]
    print(Lx,Ly,Ne,'m',m,'E0 %.6f'%E0,'E-E0',np.round(d,5),'remaining/recent drop %.2f'%(r[1]/r[0]),flush=True)
E
timeout 100 /TOOLS/python3 -I w/e0test.py
````

### TOOL RESULT  2026-12-26T10:11:50

````
import numpy as np, itertools, sys
from scipy.optimize import minimize
import math
exec('import numpy as np, itertools, math\n'+open('w/rem1.py').read().split('import numpy as np, itertools, math')[1].split('class State')[0])
class Ex:
    def __init__(s,Lx,Ly,Ne,m,U=8.):
2 4 3 m 0.0 E0 -0.718758 E-E0 [0.00698 0.00622 0.00566 0.00521] remaining/recent drop 2.94
2 4 3 m 0.2 E0 -0.718758 E-E0 [0.00928 0.00822 0.00738 0.00668] remaining/recent drop 2.58
2 4 3 m 0.4 E0 -0.718758 E-E0 [0.01463 0.0129  0.01142 0.01017] remaining/recent drop 2.28
3 3 4 m 0.0 E0 -0.560139 E-E0 [0.01296 0.01138 0.01008 0.009  ] remaining/recent drop 2.27
3 3 4 m 0.2 E0 -0.560139 E-E0 [0.0138  0.01296 0.01235 0.01185] remaining/recent drop 6.10
3 3 4 m 0.4 E0 -0.560139 E-E0 [0.01691 0.01596 0.01524 0.01466] remaining/recent drop 6.50
3 4 5 m 0.0 E0 -0.668990 E-E0 [0.00357 0.00304 0.00273 0.0025 ] remaining/recent drop 2.33
3 4 5 m 0.2 E0 -0.668990 E-E0 [0.00582 0.00513 0.00466 0.00428] remaining/recent drop 2.79
3 4 5 m 0.4 E0 -0.668990 E-E0 [0.01047 0.00944 0.00862 0.00793] remaining/recent drop 3.13
2 5 4 m 0.0 E0 -0.682856 E-E0 [0.0041  0.00337 0.00286 0.00248] remaining/recent drop 1.53
2 5 4 m 0.2 E0 -0.682856 E-E0 [0.00636 0.00535 0.00458 0.00396] remaining/recent drop 1.65
2 5 4 m 0.4 E0 -0.682856 E-E0 [0.01183 0.01018 0.00877 0.0076 ] remaining/recent drop 1.79
2 6 5 m 0.0 E0 -0.650185 E-E0 [0.00812 0.00731 0.00673 0.00627] remaining/recent drop 3.39
2 6 5 m 0.2 E0 -0.650185 E-E0 [0.01125 0.01017 0.00931 0.0086 ] remaining/recent drop 3.24
2 6 5 m 0.4 E0 -0.650185 E-E0 [0.01791 0.01627 0.01484 0.01362] remaining/recent drop 3.17
````

### TOOL CALL Bash  2026-12-26T10:12:19

````
command:
cd /WORK/PC-8300012; cat >> out/verify.py <<'E'
# ---------------------------------------------------------------- small-lattice tools for claims 1 and 4
def make_state(Lx, Ly, Ne, U, dts, m=0., rho=0., seed=None):
    """Symmetric Trotter layers on a mean-field determinant. With a seed every parameter gets a random change (generic state)."""
    N = Lx*Ly; b = lattice(Lx, Ly); st = np.array([(-1)**(i % Lx+i//Lx) for i in range(N)]); rows = [np.r_[np.ones(len(b)), np.zeros(N), m*st, np.zeros(N)]]
    for l, d in enumerate(dts):
        h = (d+dts[l+1])/2 if l+1 < len(dts) else d/2; rows.append(np.r_[h*np.ones(len(b)), rho*np.ones(N), 0*st, U*d*np.ones(N)])
    p = np.array(rows)
    if seed is not None:
        r = np.random.default_rng(seed); p[:, :-N] += .1*r.normal(size=p[:, :-N].shape); p[1:, -N:] *= r.uniform(.6, 1.4, size=p[1:, -N:].shape)
    return State('%d %d %d %g %d\n' % (Lx, Ly, Ne, U, len(dts))+' '.join('%.17g' % x for x in p.ravel()))
def many_body(Lx, Ly, Ne, U):
    """Full Hamiltonian on psi(a, b): hopping matrix T in the space of Ne electrons of one spin, on-site term D."""
    N = Lx*Ly; occ = list(itertools.combinations(range(N), Ne)); index = {a: k for k, a in enumerate(occ)}; n = np.zeros((len(occ), N)); T = np.zeros((len(occ),)*2)
    for k, a in enumerate(occ):
        n[k, list(a)] = 1
        for i, j in lattice(Lx, Ly):
            for p, q in ((i, j), (j, i)):
                if q in a and p not in a:
                    b = list(a); sg = (-1)**b.index(q); b.remove(q); b = sorted(b+[p]); T[index[tuple(b)], k] -= sg*(-1)**b.index(p)
    return occ, T, n @ n.T
def ground(T, D, U, seed=1, steps=140):
    """Lowest eigenvalue by Lanczos with full reorthogonalisation. Any Lanczos value is an upper bound to E0, and it is converged here."""
    v = np.random.default_rng(seed).normal(size=D.shape); v /= np.linalg.norm(v); V = [v.ravel()]; al = []; be = []; old = 0
    for k in range(steps):
        p = V[-1].reshape(D.shape); w = (T @ p+p @ T.T+U*D*p).ravel(); al.append(w @ V[-1])
        Q = np.array(V)
        for _ in (0, 1): w = w-Q.T @ (Q @ w)
        e = np.linalg.eigvalsh(np.diag(al)+np.diag(be, 1)+np.diag(be, -1))[0]
        if k > 20 and abs(e-old) < 1e-10: break
        old = e; be.append(np.linalg.norm(w)); V.append(w/be[-1])
    return e
TAILS = {1: [.04, .03, .02], 2: [.06, .05, .04, .03], 3: [.08, .07, .055, .045, .03], 4: [.1, .085, .07, .055, .04, .03]}
def tail_curve(Lx, Ly, Ne, m, U=8.):
    """Exact energies per site of small-lattice states with the same four tails, and the exact E0."""
    occ, T, D = many_body(Lx, Ly, Ne, U); e, v = np.linalg.eigh(T); s = make_state(Lx, Ly, Ne, U, [.1], m)
    p0 = np.outer(*[np.array([np.linalg.det(s.P[f][list(a), :]) for a in occ]) for f in (0, 1)]); out = []
    for k in (1, 2, 3, 4):
        dts = [.12]*6+TAILS[k]; p = p0.copy()
        for l, d in enumerate(dts):
            h = (d+dts[l+1])/2 if l+1 < len(dts) else d/2; x = np.exp(-h*(e-e[0])); p = p*np.exp(-U*d*D); p = v @ ((v.T @ p @ v)*np.outer(x, x)) @ v.T; p /= np.linalg.norm(p)
        out.append(float((p*(T @ p+p @ T.T+U*D*p)).sum())/(Lx*Ly))
    return np.array(out), ground(T, D, U)/(Lx*Ly)
# ---------------------------------------------------------------- production data
def production(k):
    """All rows of state k: (file, walker) -> list of (den, num). Columns: walker bin count den num docc sign 0 num2 max seconds."""
    W = {}; rows = 0
    for ph in 'AB':
        f = os.path.join(HERE, 'runs', '%s_F%d.txt' % (ph, k))
        if not os.path.exists(f): continue
        for line in open(f):
            q = line.split()
            if len(q) == 11: W.setdefault((ph, int(q[0])), []).append((float(q[3]), float(q[4])/64, float(q[2]), float(q[6]))); rows += 1
    return W, rows
def summary(k):
    W, rows = production(k); bins = np.array([r for w in W.values() for r in w]); E, s1 = ratio(bins[:, :2])
    # second error: blocks of 10 consecutive bins of the same walker
    bl = [np.sum(w[i:i+10], 0)[:2] for w in W.values() for i in range(0, len(w)-9, 10)]; s2 = ratio(bl)[1]
    # third error: spread of the walkers, weighted by the denominators
    wk = np.array([np.sum(w, 0)[:2] for w in W.values()]); r = wk[:, 1]-E*wk[:, 0]; s3 = math.sqrt(len(wk)/(len(wk)-1)*(r**2).sum())/wk[:, 0].sum()
    return dict(E=E, err=max(s1, s2), s1=s1, s2=s2, s3=s3, sign=bins[:, 3].sum()/bins[:, 2].sum(), rows=rows, walkers=len(W), samples=bins[:, 2].sum())
E
cat > w/tv.py <<'E'
import sys,time;sys.argv=['x'];src=open('out/verify.py').read();__file__='out/verify.py';exec(src)
t=time.time()
for k in (1,2,3,4):
    s=summary(k);print(k,{a:(round(b,6) if isinstance(b,float) else b) for a,b in s.items()})
for a in ((2,4,3,.3),(3,3,4,.3),(2,5,4,.2),(3,4,5,.2)): 
    e,g=tail_curve(*a);print(a,np.round(e-g,5),round(g,6),'ratio %.2f'%((e[3]-g)/(e[0]-e[3])),'%.1fs'%(time.time()-t),flush=True)
for a in ((2,2,1,8.,[.15,.05],.3,0,5),(2,2,2,8.,[.15,.05],.3,0,6),(2,3,2,8.,[.1],.3,0,7),(5,1,2,8.,[.1],.3,0,8)):
    s=make_state(*a);print(a,fock_energy(s),enumerate_energy(s)-fock_energy(s),'%.1fs'%(time.time()-t),flush=True)
E
timeout 110 python3 -I w/tv.py; date -u
````

### TOOL RESULT  2026-12-26T10:12:41

````
1 {'E': np.float64(-0.699043), 'err': 0.000349, 's1': 0.000333, 's2': 0.000349, 's3': np.float64(9.9e-05), 'sign': np.float64(0.524665), 'rows': 194, 'walkers': 3, 'samples': np.float64(776000.0)}
2 {'E': np.float64(-0.699208), 'err': 0.00052, 's1': 0.000453, 's2': 0.00052, 's3': np.float64(0.000511), 'sign': np.float64(0.369737), 'rows': 177, 'walkers': 3, 'samples': np.float64(708000.0)}
3 {'E': np.float64(-0.698241), 'err': 0.000795, 's1': 0.000795, 's2': 0.000575, 's3': np.float64(0.000736), 'sign': np.float64(0.234349), 'rows': 162, 'walkers': 3, 'samples': np.float64(648000.0)}
4 {'E': np.float64(-0.699322), 'err': 0.000865, 's1': 0.00079, 's2': 0.000865, 's3': np.float64(0.000998), 'sign': np.float64(0.136137), 'rows': 449, 'walkers': 9, 'samples': np.float64(1796000.0)}
(2, 4, 3, 0.3) [0.01174 0.01038 0.00923 0.00828] -0.718758 ratio 2.39 0.1s
(3, 3, 4, 0.3) [0.01605 0.01522 0.0146  0.01411] -0.560139 ratio 7.25 0.3s
(2, 5, 4, 0.2) [0.00636 0.00535 0.00458 0.00396] -0.682856 ratio 1.65 0.8s
(3, 4, 5, 0.2) [0.00582 0.00513 0.00466 0.00428] -0.66899 ratio 2.79 21.5s
(2, 2, 1, 8.0, [0.15, 0.05], 0.3, 0, 5) -2.829419866996734 0.0 21.6s
(2, 2, 2, 8.0, [0.15, 0.05], 0.3, 0, 6) -0.23294204707741442 -3.0531133177191805e-16 21.7s
(2, 3, 2, 8.0, [0.1], 0.3, 0, 7) -3.9524972725323675 0.0 21.7s
(5, 1, 2, 8.0, [0.1], 0.3, 0, 8) -1.3868514103836178 -2.220446049250313e-16 21.7s
Sat Dec 26 10:12:41 UTC 2026
````

### TOOL CALL Bash  2026-12-26T10:13:17

````
command:
cd /WORK/PC-8300012; cat > out/proof.md <<'E'
# Variational energy of the open 8 x 8 Hubbard lattice at U = 8 with 28 + 28 electrons

## 1. Statement

Sites are $i=(x,y)$ with $x,y\in\{0,\dots,7\}$, numbered $i=x+8y$. Bonds join nearest neighbours, with open edges (112 bonds).
The Hamiltonian is
$$H=-\sum_{\langle ij\rangle,\sigma}(c^\dagger_{i\sigma}c_{j\sigma}+c^\dagger_{j\sigma}c_{i\sigma})+8\sum_i n_{i\uparrow}n_{i\downarrow},$$
restricted to 28 electrons of each spin. $E_0$ is its lowest eigenvalue divided by 64.

The states F1, F2, F3, F4 are given by the text files `states/F1.par` to `states/F4.par` (Section 2). They have 9, 10, 11 and 12 layers.

**Results.** The numbers are in the table of Section 6 and are recomputed from the raw bins by `verify.py`.

1. (Exact) For every state of the form of Section 2 the sampled quantity equals $\langle\psi|H|\psi\rangle/\langle\psi|\psi\rangle$
   with no time-step error, so its value is an upper bound of $E_0$ (Lemmas 1 to 4).
2. (Sampled) The energies per site of F1 to F4 with their standard errors.
3. (Estimate, not a theorem) A value of $E_0$ with a statistical and a separate systematic error (Section 7).

## 2. The states

A state file holds the line `8 8 28 8 n` and then $n+1$ rows of 304 numbers. Row 0 defines the determinant, row $l$ defines layer $l$.
Each row lists 112 bond numbers $b_{ij}$, 64 numbers $\rho_i$, 64 numbers $m_i$ and 64 numbers $g_i$. The bond order is: for $y$, for $x$,
first the bond to $x+1$, then the bond to $y+1$. For spin $\sigma=\pm1$ a row defines the real symmetric matrix
$$K_\sigma=-\sum_{\langle ij\rangle}b_{ij}(e_ie_j^T+e_je_i^T)+\mathrm{diag}(\rho_i+\sigma m_i).$$
$P_\sigma$ is the $64\times28$ matrix of the eigenvectors of $K^{(0)}_\sigma$ with the 28 lowest eigenvalues, and $|P\rangle$ is the
Slater determinant with these orbitals. With $W_l=\exp(-\sum_\sigma c_\sigma^\dagger K^{(l)}_\sigma c_\sigma)$ and
$V_l=\exp(-\sum_i g^{(l)}_i n_{i\uparrow}n_{i\downarrow})$, all $g>0$, the state is
$$|\psi\rangle=W_nV_n\cdots W_1V_1|P\rangle .$$
The parameters are arbitrary real numbers as far as the bound is concerned. The first 6 layers come from an energy minimisation. The
remaining layers are plain Trotter layers with steps $\tau$ that shrink towards the end: (.04,.03,.02), (.06,.05,.04,.03),
(.08,.07,.055,.045,.03) and (.1,.085,.07,.055,.04,.03), so $g=8\tau$ on every site and the hop number between two steps is their mean.

## 3. The upper bound

**Lemma 1.** If $\psi\ne0$ is real with 28 electrons of each spin, then $\langle\psi|H|\psi\rangle/\langle\psi|\psi\rangle\ge64E_0$.

*Proof.* $H$ conserves both electron numbers and is a real symmetric matrix on this finite-dimensional sector. Expand $\psi$ in an
orthonormal eigenbasis of $H$ in the sector. The quotient is a weighted mean of eigenvalues, all at least $64E_0$. ∎

$\psi\neq0$ here because $|P\rangle\ne0$ (the orbitals are orthonormal) and each $V_l$ and $W_l$ is invertible (an exponential of an operator).

## 4. The auxiliary field formula

**Lemma 2.** Let $g>0$ and $\cosh a=e^{g/2}$, $a>0$. For $n_\uparrow,n_\downarrow\in\{0,1\}$,
$$e^{-gn_\uparrow n_\downarrow}=\tfrac12\sum_{s=\pm1}e^{(as-g/2)n_\uparrow+(-as-g/2)n_\downarrow}.$$

*Proof.* For $(0,0)$ both sides are 1. For $(1,0)$ and $(0,1)$ the right side is $e^{-g/2}\cosh a=1$. For $(1,1)$ the terms $\pm as$ cancel
and the right side is $e^{-g}$. ∎

**Lemma 3.** For a real $64\times64$ matrix $A$ and a Slater determinant $|\Phi\rangle$ of the columns of a $64\times28$ matrix $\Phi$,
$\exp(\sum_{ij}c_i^\dagger A_{ij}c_j)|\Phi\rangle$ is the Slater determinant of the columns of $e^A\Phi$. For two such matrices
$\langle\Phi|\Phi'\rangle=\det(\Phi^T\Phi')$. If this is not zero,
$\langle\Phi|c_i^\dagger c_j|\Phi'\rangle/\langle\Phi|\Phi'\rangle=G_{ji}$ with $G=\Phi'(\Phi^T\Phi')^{-1}\Phi^T$.

*Proof.* Put $X=\sum_{ij} c_i^\dagger A_{ij}c_j$ and $c^\dagger(\phi)=\sum_i\phi_ic_i^\dagger$. Then $[X,c^\dagger(\phi)]=c^\dagger(A\phi)$. The function
$F(t)=e^{tX}c^\dagger(\phi)e^{-tX}$ solves $F'=[X,F]$ with $F(0)=c^\dagger(\phi)$, and so does $c^\dagger(e^{tA}\phi)$. Hence
$e^{X}c^\dagger(\phi)e^{-X}=c^\dagger(e^A\phi)$. Since $X|0\rangle=0$, applying $e^X$ to $c^\dagger(\phi_1)\cdots c^\dagger(\phi_{28})|0\rangle$ gives the
first claim. The overlap formula is the Cauchy-Binet formula, because the amplitude of $|\Phi\rangle$ on a set of 28 sites is the minor of
$\Phi$ on these rows. For the third claim take $A=\varepsilon E_{ij}$ with the matrix unit $E_{ij}$ and differentiate
$\det(\Phi^Te^{\varepsilon E_{ij}}\Phi')$ at $\varepsilon=0$. Jacobi's formula gives
$\det(\Phi^T\Phi')\,\mathrm{tr}[(\Phi^T\Phi')^{-1}\Phi^TE_{ij}\Phi']=\det(\Phi^T\Phi')\,G_{ji}$. ∎

Apply Lemma 2 to each site of each layer in the ket and in the bra. This gives $2n\cdot64$ signs $s$. For fixed $s$ the ket is a product of
one Slater determinant $\Phi'_\sigma(s)$ for each spin and the bra a product of $\Phi_\sigma(s)$. Put
$w(s)=\prod_\sigma\det(\Phi_\sigma^T\Phi'_\sigma)$ (the common factor $2^{-128n}$ cancels in all ratios).

**Lemma 4.** With $G^\sigma$ from Lemma 3 and
$e(s)=-\sum_{\langle ij\rangle,\sigma}(G^\sigma_{ij}+G^\sigma_{ji})+8\sum_iG^\uparrow_{ii}G^\downarrow_{ii}$,
$$\frac{\langle\psi|H|\psi\rangle}{\langle\psi|\psi\rangle}=\frac{\sum_sw(s)e(s)}{\sum_sw(s)}.$$

*Proof.* The numerator and the denominator on the left are finite sums over $s$ by Lemma 2. For fixed $s$ the bra and the ket factorise between
the two spins, so the expectation of $n_{i\uparrow}n_{i\downarrow}$ is the product of the two single-spin values and Lemma 3 gives each term. When
$w(s)=0$ the product $w(s)e(s)$ means the continuous extension (the unnormalised matrix element). Such configurations form a set of
zero probability in the sampling below only if their matrix elements vanish as well. The estimator of Section 5 avoids this question. ∎

No step used a small time step, so there is no Trotter error in this statement. The Trotter layers only define which state is measured.

## 5. Sampling

`src/fast.cpp` visits the slices up and down in turn and updates each sign with a heat-bath step. The weight ratio of a flip is
exact by the rank-one determinant formula. Slice $n$ next to the middle is treated in a special way. The configurations are drawn there from
$$Q(s)=|w(s)|+\sum_{i=1}^{64}|w(s^{(i)})|,$$
where $s^{(i)}$ is $s$ with sign $i$ of this slice flipped.

**Lemma 5.** Put $N(s)=[w(s)e(s)+\sum_iw(s^{(i)})e(s^{(i)})]/Q(s)$ and $D(s)=[w(s)+\sum_iw(s^{(i)})]/Q(s)$, with $we$ read as the matrix element. Then
$\langle N\rangle_Q/\langle D\rangle_Q$ equals the quotient of Lemma 4.

*Proof.* The sum over $s$ of $Q(s)N(s)$ counts each term $w(s)e(s)$ exactly $65$ times, because $s\mapsto s^{(i)}$ is a bijection
for each $i$. The same holds for $D$. Terms with $Q(s)=0$ have $w(s)=0$ and $w(s^{(i)})=0$ for all $i$. ∎
E
sed -n 60,110p out/src/fast.cpp | cut -c1-330 | head -40
````

### TOOL RESULT  2026-12-26T10:13:17

````
void sweepdn(int a,int b){for(int l=b-1;l>=a;l--){green(l);update(l);if(l>0)for(int f=0;f<2;f++)down(f,l);}}
 // neighbour averaged estimator at the middle: one random flip (or none) in slice n-1, then the sum over all single flips
 void measure(double&num,double&den,double&dnum){int l=n-1,ss=sg,j0=int(u()*(N+1)),q0=0;Fs[0]=F[0];Fs[1]=F[1];if(j0<N){double D[2];deltas(l,j0,D);double r0=1+D[0]*F[0].a[j0+j0*ND],r1=1+D[1]*F[1].a[j0+j0*ND];if(r0*r1<0)sg=-sg;q0=s[l*N+j0];flip(0,j0,D[0]/r0);flip(1,j0,D[1]/r1);s[l*N+j0]=-q0;}
  for(int f=0;f<2;f++){for(int i=0;i<ND*N;i++)tm.a[i]=-F[f].a[i];for(int i=0;i<N;i++)tm.a[i+i*ND]+=1;gemm<ND/8,N>(W1[f].a,tm.a,ND,Cc[f].a,N);gemm<ND/8,N>(F[f].a,Wi1[f].a,ND,Rr[f].a,N);gemm<ND/8,N>(W1[f].a,Rr[f].a,ND,Gm[f].a,N);
   memset(KC[f].a,0,sizeof(MG));for(int m=0;m<N;m++){double*k=KC[f].a+m*ND;const double*c=Cc[f].a+m*ND;for(auto&b:bd){k[b.first]-=c[b.second];k[b.second]-=c[b.first];}}}
  double e0=0,d0=0;alignas(64) double gd[2][ND]={{0}};for(auto&b:bd)for(int f=0;f<2;f++)e0-=Gm[f].a[b.first+b.second*ND]+Gm[f].a[b.second+b.first*ND];for(int i=0;i<N;i++){gd[0][i]=Gm[0].a[i+i*ND];gd[1][i]=Gm[1].a[i+i*ND];d0+=gd[0][i]*gd[1][i];}
  num=sg*(e0+U*d0);den=sg;dnum=sg*d0;double ab=1;static MG Rt[2];for(int f=0;f<2;f++)for(int j=0;j<N;j++)for(int i=0;i<N;i++)Rt[f].a[j+i*ND]=Rr[f].a[i+j*ND];
  for(int i=0;i<N;i++){double D[2];deltas(l,i,D);double r0=1+D[0]*F[0].a[i+i*ND],r1=1+D[1]*F[1].a[i+i*ND],p=r0*r1,x0=D[0]*r1,x1=D[1]*r0,x01=D[0]*D[1],k0=0,k1=0,du=0,dd=0,dud=0;const double*c0=Cc[0].a+i*ND,*c1=Cc[1].a+i*ND,*q0_=KC[0].a+i*ND,*q1=KC[1].a+i*ND,*t0=Rt[0].a+i*ND,*t1=Rt[1].a+i*ND;
   for(int m=0;m<N;m++){k0+=t0[m]*q0_[m];k1+=t1[m]*q1[m];double y0=t0[m]*c0[m],y1=t1[m]*c1[m];du+=y0*gd[1][m];dd+=y1*gd[0][m];dud+=y0*y1;}
   double d=p*d0+x0*du+x1*dd+x01*dud;num+=sg*(p*e0+x0*k0+x1*k1+U*d);den+=sg*p;dnum+=sg*d;ab+=fabs(p);}
  num/=ab;den/=ab;dnum/=ab;if(j0<N)s[l*N+j0]=q0;F[0]=Fs[0];F[1]=Fs[1];sg=ss;}
};
double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
int main(int c,char**v){if(c<8||!load(v[1]))return 1;int np=atoi(v[2]);double sec=atof(v[3]);long seed=atol(v[4]);int th=atoi(v[5]),pb=atoi(v[7]);FILE*h=fopen(v[6],"a");setvbuf(h,0,_IOLBF,1<<16);
 for(int w=0;w<np;w++)if(!fork()){Sim*p=new Sim;Sim&s=*p;s.init(seed*1000003ULL+w);double t0=now(),err=0;for(int i=0;i<th;i++){s.sweepup(0,T);s.sweepdn(0,T);}
  for(long b=0;;b++){double a[5]={0,0,0,0,0},ma=0;int cnt=0;for(int i=0;i<pb;i++)for(int d=0;d<2;d++){if(d)s.sweepdn(n-1,T);else s.sweepup(0,n);double x,y,z;s.measure(x,y,z);a[0]+=x;a[1]+=y;a[2]+=z;a[3]+=s.sg;a[4]+=x*x;ma=max(ma,fabs(x));cnt++;
     if(!i&&!d){MG o=s.F[0];int q=s.sg;s.green(n-1);if(q!=s.sg)err=1e9;for(int k=0;k<ND*N;k++)err=max(err,fabs(o.a[k]-s.F[0].a[k])/(1+fabs(o.a[k])));}
     if(d)s.sweepdn(0,n-1);else s.sweepup(n,T);}
   double el=now()-t0;fprintf(h,"%d %ld %d %.10g %.10g %.10g %.10g 0 %.6g %.6g %.1f\n",w,b,cnt,a[1],a[0],a[2],a[3],a[4]/cnt,ma,el);if(el+el/(b+1)>sec)break;}
  if(err>1e-4){fprintf(stderr,"walker %d update error %.1e\n",w,err);}fflush(h);_exit(0);}
 while(wait(0)>0);return 0;}
````

### TOOL CALL Bash  2026-12-26T10:13:31

````
command:
cd /WORK/PC-8300012; python3 -I - <<'E'
p='out/proof.md';t=open(p).read()
a=t.index('**Lemma 4.**');b=t.index('No step used a small time step')
t=t[:a]+r'''**Lemma 4.** Let $M(s)$ be the matrix element of $H$ between the bra and the ket of the configuration $s$ (same common factor removed). Then
$$\frac{\langle\psi|H|\psi\rangle}{\langle\psi|\psi\rangle}=\frac{\sum_sM(s)}{\sum_sw(s)},$$
and $M(s)=w(s)e(s)$ whenever $w(s)\ne0$, with $G^\sigma$ from Lemma 3 and
$$e(s)=-\sum_{\langle ij\rangle,\sigma}(G^\sigma_{ij}+G^\sigma_{ji})+8\sum_iG^\uparrow_{ii}G^\downarrow_{ii}.$$

*Proof.* The numerator and the denominator on the left are finite sums over $s$ by Lemma 2. For fixed $s$ the bra and the ket factorise between
the two spins, so the matrix element of $n_{i\uparrow}n_{i\downarrow}$ is the product of the two single-spin values, and Lemma 3 gives each term. ∎

'''+t[b:]
a=t.index('**Lemma 5.**')
t=t[:a]+r'''This is done as follows. The heat-bath chain has the stationary law $|w|/Z$. At a measurement, one of the 65 choices "no flip, flip site 1, ..., flip
site 64" is drawn uniformly and applied to a copy of the configuration. The copy has the law $Q(s)/(65Z)$, because it is reached from $s$ itself and
from each $s^{(i)}$ with probability $1/65$. The chain then continues from the original configuration.

**Lemma 5.** For $Q(s)>0$ put $N(s)=[M(s)+\sum_iM(s^{(i)})]/Q(s)$ and $D(s)=[w(s)+\sum_iw(s^{(i)})]/Q(s)$. If $M$ vanishes on every
configuration with $Q=0$, then the ratio of the means of $N$ and $D$ under $Q$ equals the quotient of Lemma 4.

*Proof.* The sum over $s$ of $Q(s)N(s)$ counts each term $M(s)$ exactly 65 times, because $s\mapsto s^{(i)}$ is a bijection
for each $i$. The same holds for $D$. ∎

The condition concerns only configurations where $w$ vanishes together with its 64 neighbours. This needs 65 exact zeros of polynomials
in the entries of the stored matrices. We did not prove that this never happens for the stored parameters, and we saw no sign of it (the largest
$|N|$ is recorded in every bin). $M(s)$ is evaluated through $w(s^{(i)})e(s^{(i)})$ as a polynomial in the flip changes, so a small $w(s^{(i)})$ does no harm.
The numpy sampler in `verify.py` uses the simpler estimator $\mathrm{sign}(w)e$ under $|w|$ and agrees.
'''
open(p,'w').write(t)
E
date -u;timeout 100 python3 -I - <<'E'
import sys;sys.argv=['x'];__file__='out/verify.py';exec(open(__file__).read())
for k in (1,2,3,4): s=summary(k);print(k,'%.5f %.5f %.5f sign %.3f rows %d'%(s['E'],s['err'],s['s3'],s['sign'],s['rows']))
for k in (1,4):
    B=np.loadtxt('out/runs/numpy_F%d.txt'%k); n=len(B)//10; print('numpy',k,ratio(B),ratio(B[:n*10].reshape(n,10,2).mean(1)),len(B))
E
````

### TOOL RESULT  2026-12-26T10:13:31

````
Sat Dec 26 10:13:31 UTC 2026
1 -0.69892 0.00029 0.00003 sign 0.524 rows 242
2 -0.69928 0.00049 0.00051 sign 0.369 rows 220
3 -0.69897 0.00074 0.00082 sign 0.232 rows 204
4 -0.69909 0.00075 0.00084 sign 0.136 rows 558
numpy 1 (np.float64(-0.6982176005033113), 0.002379250630865431) (np.float64(-0.6980501976570117), 0.0016514578063525232) 76
numpy 4 (np.float64(-0.7029522032244954), 0.00984040325234461) (np.float64(-0.7036765707672388), 0.01325410760941839) 54
````

### TOOL CALL Bash  2026-12-26T10:13:49

````
command:
cd /WORK/PC-8300012; wc -l out/src/vpq.cpp; sed -n 14,32p out/src/vpq.cpp | cut -c1-900; echo ----; sed -n 70,156p out/src/vpq.cpp | cut -c1-1200
````

### TOOL RESULT  2026-12-26T10:13:49

````
156 out/src/vpq.cpp
#include <chrono>
#include <algorithm>
#include <string>
#include <sys/mman.h>
#include <sys/wait.h>
#include <unistd.h>
#include <pthread.h>
using namespace std; typedef vector<double> M;
extern "C"{void dgemm_(const char*,const char*,const int*,const int*,const int*,const double*,const double*,const int*,const double*,const int*,const double*,double*,const int*);
void dsyev_(const char*,const char*,const int*,double*,const int*,double*,double*,const int*,int*);
void dgetrf_(const int*,const int*,double*,const int*,int*,int*);
void dgetrs_(const char*,const int*,const int*,const double*,const int*,const int*,double*,const int*,int*);}
int Lx=8,Ly=8,N=64,Ne=28,NBd=0; double U=8; vector<pair<int,int>> bd;
static inline void mm(char ta,char tb,int m,int n,int k,const double*A,int la,const double*B,int lb,double*C,double be=0,double al=1){dgemm_(&ta,&tb,&m,&n,&k,&al,A,&la,B,&lb,&be,C,&m);}
void eigh(M&v,M&e,int n){e.resize(n);M w(1<<14);int lw=1<<14,info;dsyev_("V","U",&n,v.data(),&n,e.data(),w.data(),&lw,&info);}
void lattice(){N=Lx*Ly;bd.clear();for(int y=0;y<Ly;y++)for(int x=0;x<Lx;x++){int i=x+Lx*y;if(x+1<Lx)bd.push_back({i,i+1});if(y+1<Ly)bd.push_back({i,i+Lx});}NBd=bd.size();}
// parameters: block 0 = trial (bonds, rho, m, unused g), blocks 1..n = layers (bonds, rho, m, g). Block length NBd+3N.
struct Par{int n;M p;int bl()const{return NBd+3*N;}double*b(int k){return p.data()+k*bl();}const double*b(int k)const{return p.data()+k*bl();}};
bool rd(const char*f,Par&P){FILE*h=fopen(f,"r");if(!h)return false;int r=fscanf(h,"%d %d %d %lf %d",&Lx,&Ly,&Ne,&U,&P.n);lattice();P.p.resize((P.n+1)*(size_t)P.bl());for(auto&x:P.p)r=fscanf(h,"%lf",&x);fclose(h);return r==1;}
----
    mm('N','N',Ne,N,N,q1.data(),Ne,A.data(),N,q2.data());for(int i=0;i<Ne*N;i++)q2[i]+=(e-Eref)*q1[i];
    for(int k=n-1;k>=0;k--){int l=side?T-1-k:k;const double*B=side?L[f][l].data():R[f][l].data();for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=B[i+j*N]*v(f,l,i);
      size_t w0=2*Ne*N+(size_t)(k*2+f)*N*N,g0=2*Ne*N+(size_t)o->n*2*N*N+k*N;const double*w=o->W[f][k].data();
      mm('N','N',N,N,Ne,VR[f].data(),N,q1.data(),Ne,z.data());for(int i=0;i<N*N;i++){a2[w0+i]+=zz*z[i];a3[w0+i]+=z[i];}
      mm('N','N',N,N,Ne,VR[f].data(),N,q2.data(),Ne,a1+w0,1.,zz*cl);
      mm('N','N',Ne,N,N,q1.data(),Ne,w,N,t1.data());mm('N','N',Ne,N,N,q2.data(),Ne,w,N,t2.data());
      for(int i=0;i<N;i++){double x1=0,x2=0;for(int j=0;j<Ne;j++){x1+=VR[f][i+j*N]*t1[j+i*Ne];x2+=VR[f][i+j*N]*t2[j+i*Ne];}double d=-0.5+(f?-1:1)*s[l*N+i]*o->ap[k*N+i];a1[g0+i]+=zz*cl*d*x2;a2[g0+i]+=zz*d*x1;a3[g0+i]+=d*x1;}
      for(int i=0;i<N;i++){double y=v(f,l,i);for(int j=0;j<Ne;j++){q1[j+i*Ne]=t1[j+i*Ne]*y;q2[j+i*Ne]=t2[j+i*Ne]*y;}}}
    size_t p0=(size_t)f*Ne*N;for(int i=0;i<Ne*N;i++){a1[p0+i]+=zz*cl*q2[i];a2[p0+i]+=zz*q1[i];a3[p0+i]+=q1[i];}}
  return e;}
 // improved estimator: sample from Q(s)=|w(s)|+sum_i|w(s^i)|, flips in slice n-1. F must hold G after V_{n-1}. returns sums/Q. dnum: total spin S^2 = Ne - tr(G_d G_u) (valid for Sz=0)
 void improved(double&num,double&den,double&dnum,double&ab){static M G[2],C[2],Rr[2],KC[2],Gm[2],t;static M Wi[2];static const Ops*last=nullptr;int l=n-1,k=n-1;
  if(last!=o){last=o;for(int f=0;f<2;f++){Wi[f].resize(N*N);M q=o->KV[f][k];for(int j=0;j<N;j++)for(int i=0;i<N;i++)q[i+j*N]*=exp(o->KE[f][k][j]);mm('N','T',N,N,N,q.data(),N,o->KV[f][k].data(),N,Wi[f].data());C[f].resize(N*N);Rr[f].resize(N*N);KC[f].resize(N*N);Gm[f].resize(N*N);}t.resize(N*N);}
  M sv[2]={F[0],F[1]};int ss=sg,j0=int(u(g)*(N+1));int q0=0;if(j0<N){q0=s[l*N+j0];double A=2*o->a[k*N+j0]*q0,D[2]={exp(-A)-1,exp(A)-1};double r[2];for(int f=0;f<2;f++)r[f]=1+D[f]*F[f][j0+j0*N];if(r[0]*r[1]<0)sg=-sg;for(int f=0;f<2;f++)flip(f,j0,D[f],r[f]);s[l*N+j0]=-q0;}
  for(int f=0;f<2;f++){for(int j=0;j<N;j++)for(int i=0;i<N;i++)t[i+j*N]=(i==j)-F[f][i+j*N];mm('N','N',N,N,N,o->W[f][k].data(),N,t.data(),N,C[f].data());mm('N','N',N,N,N,F[f].data(),N,Wi[f].data(),N,Rr[f].data());mm('N','N',N,N,N,o
[... 14520 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T10:14:06

````
command:
cd /WORK/PC-8300012; sed -n 33,69p out/src/vpq.cpp | cut -c1-700
````

### TOOL RESULT  2026-12-26T10:14:06

````
void wr(const char*f,const Par&P){FILE*h=fopen(f,"w");fprintf(h,"%d %d %d %.10g %d\n",Lx,Ly,Ne,U,P.n);for(size_t i=0;i<P.p.size();i++)fprintf(h,"%.9g%c",P.p[i],(i+1)%P.bl()?' ':'\n');fclose(h);}
M onebody(const double*b,int f){M K(N*N,0.);for(int q=0;q<NBd;q++){int i=bd[q].first,j=bd[q].second;K[i+j*N]=K[j+i*N]=-b[q];}for(int i=0;i<N;i++)K[i+i*N]=b[NBd+i]+(f?-1:1)*b[NBd+N+i];return K;}
struct Ops{int n;M P[2],EV[2],EE[2];vector<M>W[2],KV[2],KE[2],Wm;M a,ap,eg;
 void build(const Par&p){n=p.n;a.resize(n*N);ap=eg=a;for(int f=0;f<2;f++){EV[f]=onebody(p.b(0),f);eigh(EV[f],EE[f],N);P[f].assign(EV[f].begin(),EV[f].begin()+N*Ne);W[f].resize(n);KV[f].resize(n);KE[f].resize(n);
   for(int l=0;l<n;l++){M v=onebody(p.b(l+1),f),e;eigh(v,e,N);M t=v;for(int j=0;j<N;j++)for(int i=0;i<N;i++)t[i+j*N]*=exp(-e[j]);W[f][l].resize(N*N);mm('N','T',N,N,N,t.data(),N,v.data(),N,W[f][l].data());KV[f][l]=v;KE[f][l]=e;}}
  Wm.resize(2);for(int f=0;f<2;f++){Wm[f].resize(N*N);mm('N','N',N,N,N,W[f][n-1].data(),N,W[f][n-1].data(),N,Wm[f].data());}
  for(int l=0;l<n;l++)for(int i=0;i<N;i++){double g=p.b(l+1)[NBd+2*N+i],x=exp(g/2);a[l*N+i]=acosh(x);ap[l*N+i]=0.5*x/sqrt(x*x-1);eg[l*N+i]=1/x;}}};
struct Acc{ // sums for the gradient; layout per kind: trial Q (Ne*N*2), layers W (n*2*N*N), g (n*N)
 static size_t len(int n){return (size_t)2*Ne*N+(size_t)n*2*N*N+(size_t)n*N;}};
struct Sim{const Ops*o;int n,T;mt19937_64 g;uniform_real_distribution<double>u{0,1};vector<signed char>s;vector<M>R[2],L[2];M F[2],VR[2],S,X,Wk;int sg;long acc=0,tot=0;
 int lay(int l){return l<n?l:2*n-1-l;}
 const double*hop(int f,int l){return l==n-1?o->Wm[f].data():o->W[f][l<n?l:2*n-2-l].data();}
 double v(int f,int l,int i){int k=lay(l);double q=exp((f?-1:1)*o->a[k*N+i]*s[l*N+i]);return q*o->eg[k*N+i];}
 void init(const Ops*op,uint64_t seed){o=op;n=o->n;T=2*n;g.seed(seed);s.resize(T*N);for(auto&q:s)q=u(g)<.5?1:-1;for(int f=0;f<2;f++){R[f].assign(T+1,o->P[f]);L[f].assign(T+1,o->P[f]);F[f].resize(N*N);VR[f].resize(N*Ne);}S.resize(Ne*Ne);X.resize(Ne*N);Wk.resize(N*N);rebuild();}
 void rebuild(){for(int f=0;f<2;f++){R[f][0]=o->P[f];L[f][T-1]=o->P[f];for(int l=T-1;l>0;l--)down(f,l);}
  M r(N*Ne);sg=1;for(int f=0;f<2;f++){for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)r[i+j*N]=R[f][0][i+j*N]*v(f,0,i);sg*=gf(r.data(),L[f][0].data(),F[f].data(),nullptr);}}
 // G = R (L^T R)^-1 L^T, returns sign of det
 int gf(const double*r,const double*l,double*G,double*Q){mm('T','N',Ne,Ne,N,l,N,r,N,S.data());int p[256],info;dgetrf_(&Ne,&Ne,S.data(),&Ne,p,&info);int z=1;for(int i=0;i<Ne;i++){if(p[i]!=i+1)z=-z;if(S[i+i*Ne]<0)z=-z;}
  for(int i=0;i<N;i++)for(int j=0;j<Ne;j++)X[j+i*Ne]=l[i+j*N];dgetrs_("N",&Ne,&N,S.data(),&Ne,p,X.data(),&Ne,&info);if(Q)memcpy(Q,X.data(),8*Ne*N);if(G)mm('N','N',N,N,Ne,r,N,X.data(),Ne,G);return z;}
 void down(int f,int l){M&A=L[f][l];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=A[i+j*N]*v(f,l,i);mm('N','N',N,Ne,N,hop(f,l-1),N,VR[f].data(),N,L[f][l-1].data());}
 void up(int f,int l){M&A=R[f][l];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=A[i+j*N]*v(f,l,i);mm('N','N',N,Ne,N,hop(f,l),N,VR[f].data(),N,R[f][l+1].data());}
 void green(int l){int z=1;for(int f=0;f<2;f++){M&A=R[f][l];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=A[i+j*N]*v(f,l,i);z*=gf(VR[f].data(),L[f][l].data(),F[f].data(),nullptr);}sg=z;}
 void flip(int f,int i,double D,double r){double col[256],row[256],x=D/r;double*G=F[f].data();for(int j=0;j<N;j++){col[j]=-G[j+i*N];row[j]=x*G[i+j*N];}col[i]+=1;for(int j=0;j<N;j++){double y=row[j];double*c=G+j*N;for(int m=0;m<N;m++)c[m]+=col[m]*y;}}
 void update(int l){int k=lay(l);for(int i=0;i<N;i++){int q=s[l*N+i];double A=2*o->a[k*N+i]*q,D[2]={exp(-A)-1,exp(A)-1},r[2];for(int f=0;f<2;f++)r[f]=1+D[f]*F[f][i+i*N];double p=r[0]*r[1];tot++;if(u(g)*(1+fabs(p))<fabs(p)){acc++;if(p<0)sg=-sg;s[l*N+i]=-q;for(int f=0;f<2;f++)flip(f,i,D[f],r[f]);}}}
 void sweepup(int a,int b){for(int l=a;l<b;l++){green(l);update(l);if(l<T-1)for(int f=0;f<2;f++)up(f,l);}}
 void sweepdn(int a
[... 1944 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T10:14:49

````
command:
cd /WORK/PC-8300012; python3 -I - <<'E'
t=open('out/src/vpq.cpp').read()
t=t.replace("struct Sim{const Ops*o;","int gside=-1; // -1: both sides of the gradient, 0 or 1: one side\nstruct Sim{const Ops*o;",1)
assert "for(int side=0;side<2;side++){q1=side?Qb[f]:Q[f];" in t
t=t.replace("for(int side=0;side<2;side++){q1=side?Qb[f]:Q[f];","for(int side=0;side<2;side++){if(gside>=0&&side!=gside)continue;q1=side?Qb[f]:Q[f];",1)
sr=r'''
 if(m=="sr"){// natural gradient: sr IN OUT nproc iters sweeps tau mu seed sym mask lambda every
  int np=atoi(v[4]),it=atoi(v[5]),sw=atoi(v[6]);double tau=atof(v[7]),mu=atof(v[8]);long seed=atol(v[9]);int sym=atoi(v[10]),mask=atoi(v[11]);double lam=atof(v[12]);int ev=atoi(v[13]);
  symm(P.p,P.n,sym);size_t len=Acc::len(P.n),np0=P.p.size();int B=P.bl();
  // orthonormal basis of the symmetric parameter space
  vector<vector<pair<int,double>>> bs;{vector<char>dn(np0,0);for(size_t i=0;i<np0;i++){int k=i/B,j=i%B;bool on=k==0?(j<NBd?mask&1:(j<NBd+2*N?mask&2:0)):(j<NBd?mask&16:(j<NBd+2*N?mask&32:mask&4));if(!on||dn[i])continue;M x(np0,0.);x[i]=1;symm(x,P.n,sym);double q=0;for(double y:x)q+=y*y;q=sqrt(q);dn[i]=1;if(q<1e-9)continue;vector<pair<int,double>>b;for(size_t a=0;a<np0;a++)if(fabs(x[a])>1e-12){b.push_back({(int)a,x[a]/q});dn[a]=1;}bs.push_back(b);}}
  int nb=bs.size();printf("reduced parameters %d\n",nb);auto red=[&](const M&g,double*y){for(int a=0;a<nb;a++){double q=0;for(auto&p:bs[a])q+=p.second*g[p.first];y[a]=q;}};
  size_t rec=3*len+16+(size_t)nb*nb;auto sh=[&](size_t q){return(double*)mmap(0,q*8,PROT_READ|PROT_WRITE,MAP_SHARED|MAP_ANONYMOUS,-1,0);};double*sp=sh(np0+8),*sa=sh(rec*np);
  struct BB{pthread_barrier_t b;};BB*bb=(BB*)mmap(0,sizeof(BB),PROT_READ|PROT_WRITE,MAP_SHARED|MAP_ANONYMOUS,-1,0);pthread_barrierattr_t at;pthread_barrierattr_init(&at);pthread_barrierattr_setpshared(&at,PTHREAD_PROCESS_SHARED);pthread_barrier_init(&bb->b,&at,np+1);
  memcpy(sp,P.p.data(),8*np0);sp[np0]=-0.698*N;vector<pid_t>kid;const int BS=32;
  for(int w=0;w<np;w++){pid_t p=fork();if(!p){Par q=P;Ops o;Sim s;double*r=sa+rec*w,*SS=r+3*len+16;M YL(nb*BS),YR(nb*BS),d1(len),d2(len),o3(len);int fill_=0;for(int t=0;t<it;t++){pthread_barrier_wait(&bb->b);memcpy(q.p.data(),sp,8*np0);o.build(q);if(!t)s.init(&o,seed*1000003ULL+w);else{s.o=&o;s.rebuild();}memset(r,0,8*rec);double er=sp[np0];int th=t?3:60;for(int i=0;i<th;i++){s.sweepup(0,s.T);s.sweepdn(0,s.T);}long c=0;
      auto fl=[&](){if(!fill_)return;mm('N','T',nb,nb,fill_,YL.data(),nb,YR.data(),nb,SS,1.);fill_=0;};
      for(int i=0;i<sw;i++)for(int d=0;d<2;d++){if(!d)s.sweepup(0,s.n);else s.sweepdn(s.n-1,s.T);double sg;double e=s.grad(er,400,r,r+len,r+2*len,sg);double*x=r+3*len;x[0]+=sg;x[1]+=sg*e;x[2]+=1;x[3]+=(e-er)*(e-er);
        if(c++%ev==0){for(int sd=0;sd<2;sd++){gside=sd;fill(o3.begin(),o3.end(),0.);double z;s.grad(er,400,d1.data(),d2.data(),o3.data(),z);M g=chain(o,o3.data());double*y=(sd?YR:YL).data()+(size_t)fill_*nb;red(g,y);if(sd)for(int a=0;a<nb;a++)y[a]*=sg;}gside=-1;x[4]+=sg;fill_++;if(fill_==BS)fl();}
        if(!d){for(int f=0;f<2;f++)s.up(f,s.n-1);s.sweepup(s.n,s.T);}else s.sweepdn(0,s.n-1);}
      fl();pthread_barrier_wait(&bb->b);}_exit(0);}kid.push_back(p);}
  M Sa(nb*nb,0.),av(np0,0.);double wa=0,sw_=0,t0=now();for(int t=0;t<it;t++){pthread_barrier_wait(&bb->b);Ops o;o.build(P);pthread_barrier_wait(&bb->b);double x[5]={0,0,0,0,0};for(int w=0;w<np;w++)for(int j=0;j<5;j++)x[j]+=sa[rec*w+3*len+j];double E=x[1]/x[0],S=x[0]/x[2],ve=0;for(int w=0;w<np;w++){double*y=sa+rec*w+3*len;double z=(x[1]-y[1])/(x[0]-y[0])-E;ve+=z*z;}ve=sqrt(ve*(np-1.)/np);
    M F[2],Ob(nb);{M C(len,0.);for(int w=0;w<np;w++){double*r=sa+rec*w;for(size_t i=0;i<len;i++)C[i]+=r[len+i]/x[0]/2;}M g=chain(o,C.data());red(g,Ob.data());}
    for(int h=0;h<2;h++){M A(len,0.);double z0=0,z2=0;for(int w=h;w<np;w+=2){z0+=sa[rec*w+3*len];z2+=sa[rec*w+3*len+2];}for(int w=h;w<np;w+=2){double*r=sa+rec*w;for(size_t i=0;i<len;i++)A[i]+=((r[i]-(E-sp[np0])*r[len+i])/z0-mu*(r[len+i]/z0-r[2*len+i]/z2))/2;}M g=chain(o,A.data());F[h].resize(nb);red(g,F[h].data());}
    M St(nb*nb,0.);for(int w=0;w<np;w++){double*q=sa+rec*w+3*len+16;for(size_t i=0;i<St.size();i++)St[i]+=q[i]/x[4];}
    double mix=1/(1+sw_);sw_=min(sw_+1,4.);for(int a=0;a<nb;a++)for(int b=0;b<nb;b++)Sa[a+b*nb]=(1-mix)*Sa[a+b*nb]+mix*(.5*(St[a+b*nb]+St[b+a*nb])-Ob[a]*Ob[b]);
    // scale to unit diagonal, solve in the eigenbasis with a shift
    M D(nb),Q(nb*nb),ee(nb);double tr=0;for(int a=0;a<nb;a++)tr+=max(0.,Sa[a+a*nb])/nb;for(int a=0;a<nb;a++)D[a]=1/sqrt(max(Sa[a+a*nb],0.)+1e-4*tr);for(int a=0;a<nb;a++)for(int b=0;b<nb;b++)Q[a+b*nb]=D[a]*Sa[a+b*nb]*D[b];{int info,lw=1<<20;M w(lw);dsyev_("V","U",&nb,Q.data(),&nb,ee.data(),w.data(),&lw,&info);}
    M y(nb,0.);double G0=0,Gn=0,tt=t<it*0.6?tau:tau*max(0.2,(it-t)/(it*0.4));int neg=0;double top[4]={0,0,0,0};for(int k=0;k<nb;k++){double f0=0,f1=0;for(int a=0;a<nb;a++){f0+=Q[a+k*nb]*D[a]*F[0][a];f1+=Q[a+k*nb]*D[a]*F[1][a];}double e=max(ee[k],0.)+lam;if(ee[k]<0)neg++;G0+=f0*f1/e;Gn+=.25*(f0-f1)*(f0-f1)/e;if(k>=nb-20)top[0]+=f0*f1/e;double c=.5*(f0+f1)/e;for(int a=0;a<nb;a++)y[a]+=D[a]*Q[a+k*nb]*c;}
    M dp(np0,0.);for(int a=0;a<nb;a++)for(auto&p:bs[a])dp[p.first]+=p.second*y[a];double mx=0;for(double z:dp)mx=max(mx,fabs(z)*tt);double sc=mx>.06?.06/mx:1;for(size_t i=0;i<np0;i++){P.p[i]-=tt*sc*dp[i];int k=i/B,j=i%B;if(k&&j>=NBd+2*N)P.p[i]=max(P.p[i],0.01);}
    if(t>=it*0.6){wa+=1;for(size_t i=0;i<np0;i++)av[i]+=P.p[i];}sp[np0]=.7*sp[np0]+.3*max(-.71*N,min(-.68*N,E));memcpy(sp,P.p.data(),8*np0);
    printf("%3d E/N %.5f(%.5f) sign %.4f  gain rate/N %.6f (top20 %.6f) noise/N %.6f maxstep %.4f scale %.2f neg %d emin %.1e emax %.1f t %.0f\n",t,E/N,ve/N,S,G0/N,top[0]/N,Gn/N,mx,sc,neg,ee[0],ee[nb-1],now()-t0);fflush(stdout);}
  for(auto p:kid)waitpid(p,0,0);if(wa>0)for(size_t i=0;i<np0;i++)P.p[i]=av[i]/wa;wr(v[3],P);
  for(int k=1;k<=P.n;k++){double a=0,b=0;for(int j=0;j<NBd;j++)a+=P.b(k)[j]/NBd;for(int i=0;i<N;i++)b+=P.b(k)[NBd+2*N+i]/N;printf("layer %d hop %.4f g %.4f\n",k,a,b);}return 0;}
 return 1;}'''
i=t.rindex(' return 1;}');t=t[:i].rstrip('\n')+sr+'\n'
open('out/src/vsr.cpp','w').write(t)
E
grep -n 'g++' notes.md | head -5
g++ -O3 -march=native -mprefer-vector-width=512 -ffast-math -o w/vsr out/src/vsr.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | head; export OPENBLAS_NUM_THREADS=1
( time ./w/vsr sr out/states/F1.par w/x.par 2 2 200 .1 0 5 1 63 .02 3 ) 2>&1 | head -20; date -u
````

### TOOL RESULT  2026-12-26T10:14:57

````
reduced parameters 784
  0 E/N -0.68936(0.00779) sign 0.4950  gain rate/N -2263255.288908 (top20 -0.112475) noise/N 3730954.921993 maxstep 245845.7470 scale 0.00 neg 393 emin -1.4e+06 emax 542280.6 t 2
  1 E/N -0.68384(0.00403) sign 0.4875  gain rate/N -334479.056777 (top20 -0.018158) noise/N 837149.015029 maxstep 110138.6301 scale 0.00 neg 385 emin -6.0e+05 emax 233694.7 t 4
layer 1 hop 0.0883 g 1.0643
layer 2 hop 0.0996 g 1.0197
layer 3 hop 0.0934 g 0.8708
layer 4 hop 0.1067 g 0.9472
layer 5 hop 0.1086 g 0.9434
layer 6 hop 0.0608 g 0.8098
layer 7 hop 0.0317 g 0.3180
layer 8 hop 0.0211 g 0.2411
layer 9 hop 0.0055 g 0.1619

real	0m4.387s
user	0m8.224s
sys	0m0.053s
Sat Dec 26 10:14:57 UTC 2026
````

### TOOL CALL Bash  2026-12-26T10:15:29

````
command:
cd /WORK/PC-8300012; python3 -I - <<'E'
p='out/src/vsr.cpp';t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)>=1,a; t=t.replace(a,b)
r("rec=3*len+16+(size_t)nb*nb;","rec=3*len+16+2*(size_t)nb*nb;")
r("*SS=r+3*len+16;","*SS=r+3*len+16,*CC=SS+(size_t)nb*nb;M YS(nb*BS);")
r("mm('N','T',nb,nb,fill_,YL.data(),nb,YR.data(),nb,SS,1.);","mm('N','T',nb,nb,fill_,YL.data(),nb,YL.data(),nb,CC,1.,.5);mm('N','T',nb,nb,fill_,YR.data(),nb,YR.data(),nb,CC,1.,.5);mm('N','T',nb,nb,fill_,YL.data(),nb,YR.data(),nb,SS,1.);")
r("for(int i=0;i<sw;i++)for(int d=0;d<2;d++){if(!d)s.sweepup(0,s.n);else s.sweepdn(s.n-1,s.T);double sg;double e=s.grad(er,400","for(int i=0;i<(t?sw:8*sw);i++)for(int d=0;d<2;d++){if(!d)s.sweepup(0,s.n);else s.sweepdn(s.n-1,s.T);double sg;double e=s.grad(er,400")
r("if(c++%ev==0)","if(!t||c++%ev==0)")
a=t.index("    M St(nb*nb,0.);");b=t.index("    M dp(np0,0.);")
t=t[:a]+r'''    M Oa(nb);{M A(len,0.);for(int w=0;w<np;w++){double*q=sa+rec*w+2*len;for(size_t i=0;i<len;i++)A[i]+=q[i]/x[2]/2;}M g=chain(o,A.data());red(g,Oa.data());}
    // cumulative metric S (signed) and noise matrix C (absolute weights), both centred
    double nm=0;for(int w=0;w<np;w++)nm+=sa[rec*w+3*len+5];double mS=x[4]/(wS+x[4]),mC=nm/(wC+nm);wS+=x[4];wC+=nm;M St(nb*nb,0.),Ct(nb*nb,0.);for(int w=0;w<np;w++){double*q=sa+rec*w+3*len+16,*q2=q+(size_t)nb*nb;for(size_t i=0;i<St.size();i++){St[i]+=q[i]/x[4];Ct[i]+=q2[i]/nm;}}
    for(int a=0;a<nb;a++)for(int b=0;b<nb;b++){size_t i=a+b*(size_t)nb;Sa[i]=(1-mS)*Sa[i]+mS*(.5*(St[i]+St[b+a*nb])-Ob[a]*Ob[b]);Ca[i]=(1-mC)*Ca[i]+mC*(Ct[i]-Oa[a]*Oa[b]);}
    M D(nb),Q(nb*nb),ee(nb),H(nb*nb),q1(nb*nb),q2(nb*nb);auto eig=[&](M&A,M&e){int info,lw=1<<20;M w(lw);dsyev_("V","U",&nb,A.data(),&nb,e.data(),w.data(),&lw,&info);};
    double tr=0;for(int a=0;a<nb;a++)tr+=Ca[a+a*nb]/nb;for(int a=0;a<nb;a++)D[a]=1/sqrt(Ca[a+a*nb]+1e-8*tr);for(int a=0;a<nb;a++)for(int b=0;b<nb;b++)q1[a+b*nb]=D[a]*Ca[a+b*nb]*D[b];M ec(nb);eig(q1,ec);
    for(int k=0;k<nb;k++){double z=1/sqrt(max(ec[k],0.)+1e-6);for(int a=0;a<nb;a++)q1[a+k*nb]*=D[a]*z;} // columns: whitening vectors
    mm('N','N',nb,nb,nb,Sa.data(),nb,q1.data(),nb,q2.data());mm('T','N',nb,nb,nb,q1.data(),nb,q2.data(),nb,H.data());for(int a=0;a<nb;a++)for(int b=0;b<a;b++)H[a+b*nb]=H[b+a*nb]=.5*(H[a+b*nb]+H[b+a*nb]);eig(H,ee);mm('N','N',nb,nb,nb,q1.data(),nb,H.data(),nb,Q.data());
    M y(nb,0.);double G0=0,Gn=0,tt=t<it*0.6?tau:tau*max(0.2,(it-t)/(it*0.4)),chi=0,chn=0;int neg=0;double top[4]={0,0,0,0};for(int k=0;k<nb;k++){double f0=0,f1=0;for(int a=0;a<nb;a++){f0+=Q[a+k*nb]*F[0][a];f1+=Q[a+k*nb]*F[1][a];}double e=max(ee[k],0.)+lam;if(ee[k]<0)neg++;chi+=f0*f1;chn+=.25*(f0-f1)*(f0-f1);G0+=f0*f1/e;Gn+=.25*(f0-f1)*(f0-f1)/e;if(k>=nb-40)top[0]+=f0*f1/e;double c=.5*(f0+f1)/e;for(int a=0;a<nb;a++)y[a]+=Q[a+k*nb]*c;}
    printf("   metric eigenvalues %.3f %.3f %.3f .. %.3f %.3f %.3f  signal^2/noise^2 %.3f\n",ee[0],ee[nb/4],ee[nb/2],ee[nb-40],ee[nb-10],ee[nb-1],chi/chn);
'''+t[b:]
r("M Sa(nb*nb,0.),av(np0,0.);","M Sa(nb*nb,0.),Ca(nb*nb,0.),av(np0,0.);double wS=0,wC=0;")
r("sw_=0,t0=now()","t0=now()")
r("x[4]+=sg;fill_++;","x[4]+=sg;x[5]+=1;fill_++;")
open(p,'w').write(t)
E
g++ -O3 -march=native -mprefer-vector-width=512 -ffast-math -o w/vsr out/src/vsr.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep -E error | head
P=$(ps -u $USER -o pid,args | awk '$2=="./w/fast" && $3 ~ /^out\/states\/F[234].par$/{print $1}'); echo $P > w/paused.pids; kill -STOP $P
export OPENBLAS_NUM_THREADS=1; timeout 100 ./w/vsr sr out/states/F1.par w/x.par 15 3 160 .1 0 5 1 63 .2 4 2>&1 | cut -c1-230 | head -12;date -u
````

### TOOL RESULT  2026-12-26T10:15:57

````
reduced parameters 784
   metric eigenvalues -1.728 -0.185 0.017 .. 0.921 1.083 1.721  signal^2/noise^2 -0.995
  0 E/N -0.70010(0.00114) sign 0.5367  gain rate/N -10794621.343918 (top20 -0.047387) noise/N 10850889.515612 maxstep 79143.6541 scale 0.00 neg 370 emin -1.7e+00 emax 1.7 t 20
   metric eigenvalues -493342.166 -0.182 0.017 .. 0.926 1.085 8.453  signal^2/noise^2 -0.998
  1 E/N -0.71007(0.00418) sign 0.5246  gain rate/N -41208859.830800 (top20 -15.983812) noise/N 41271662.532823 maxstep 122658.2620 scale 0.00 neg 370 emin -4.9e+05 emax 8.5 t 22
   metric eigenvalues -750517.260 -0.179 0.020 .. 0.916 1.097 10.284  signal^2/noise^2 -0.993
  2 E/N -0.70027(0.00430) sign 0.5429  gain rate/N -59914721.677647 (top20 -15.461371) noise/N 60348614.154944 maxstep 247177.2484 scale 0.00 neg 371 emin -7.5e+05 emax 10.3 t 24
layer 1 hop 0.0909 g 1.0610
layer 2 hop 0.1016 g 1.0221
layer 3 hop 0.0971 g 0.8678
layer 4 hop 0.1117 g 0.9405
layer 5 hop 0.1115 g 0.9394
Sat Dec 26 10:15:57 UTC 2026
````

### TOOL CALL Bash  2026-12-26T10:16:10

````
command:
cd /WORK/PC-8300012; python3 -I - <<'E'
p='out/src/vsr.cpp';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
r("double z=1/sqrt(max(ec[k],0.)+1e-6);","double z=ec[k]>1e-5?1/sqrt(ec[k]):0;")
r("double z0=0,z2=0;for(int w=h;w<np;w+=2){z0+=sa[rec*w+3*len];z2+=sa[rec*w+3*len+2];}","double z0=0,z1=0,z2=0;for(int w=h;w<np;w+=2){z0+=sa[rec*w+3*len];z1+=sa[rec*w+3*len+1];z2+=sa[rec*w+3*len+2];}double Eh=z1/z0;")
r("(r[i]-(E-sp[np0])*r[len+i])/z0","(r[i]-(Eh-sp[np0])*r[len+i])/z0")
open(p,'w').write(t)
E
g++ -O3 -march=native -mprefer-vector-width=512 -ffast-math -o w/vsr out/src/vsr.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep -E error | head
export OPENBLAS_NUM_THREADS=1; timeout 118 ./w/vsr sr out/states/F1.par w/x.par 15 2 700 .0 0 6 1 63 .3 4 2>&1 | cut -c1-230 | head -12;date -u
````

### TOOL RESULT  2026-12-26T10:17:58

````
reduced parameters 784
   metric eigenvalues -1.665 -0.109 0.012 .. 0.880 1.062 1.686  signal^2/noise^2 0.054
  0 E/N -0.69817(0.00063) sign 0.5261  gain rate/N 0.002102 (top20 0.000221) noise/N 0.028985 maxstep 0.0000 scale 1.00 neg 358 emin -1.7e+00 emax 1.7 t 97
   metric eigenvalues -1.660 -0.107 0.013 .. 0.881 1.074 1.680  signal^2/noise^2 0.017
  1 E/N -0.70161(0.00221) sign 0.5205  gain rate/N -0.004027 (top20 -0.000510) noise/N 0.241236 maxstep 0.0000 scale 1.00 neg 359 emin -1.7e+00 emax 1.7 t 104
layer 1 hop 0.0908 g 1.0631
layer 2 hop 0.1022 g 1.0194
layer 3 hop 0.0970 g 0.8688
layer 4 hop 0.1116 g 0.9411
layer 5 hop 0.1113 g 0.9412
layer 6 hop 0.0617 g 0.8057
layer 7 hop 0.0350 g 0.3200
Sat Dec 26 10:17:58 UTC 2026
````

### TOOL CALL Bash  2026-12-26T10:18:15

````
command:
cd /WORK/PC-8300012; kill -CONT $(cat w/paused.pids); cat >> notes.md <<'E'
10:18 Natural gradient code out/src/vsr.cpp (metric S=<O_L O_R>, noise matrix C). On F1 with 168k measurements: whitened gradient signal^2/noise^2 = .054 (chance level +-.05),
so the gradient of F1 is zero within noise, possible gain at most ~.001 per site, not resolvable cheaper than production. DEAD END, stop optimising. Phase A F2-F4 were paused 10:15 to 10:18 only.
E
cat >> out/log.md <<'E'

## 2026-12-26 10:13 to 10:18 UTC
- Test of a full natural-gradient optimiser (src/vsr.cpp) on state F1. The gradient over 784 symmetric parameters is zero within its noise (signal to noise ratio of the squared norm .05, chance level .05). No further optimisation. The production of F2 to F4 was paused for about two minutes during this test.
E
rm -f w/x.par; cat > w/st.py <<'E'
import sys;sys.argv=['x'];__file__='out/verify.py';exec(open(__file__).read())
for k in (1,2,3,4): s=summary(k);print(k,'%.5f %.5f %.5f sign %.3f rows %d'%(s['E'],s['err'],s['s3'],s['sign'],s['rows']))
for k in (1,4):
    B=np.loadtxt('out/runs/numpy_F%d.txt'%k); n=len(B)//10; print('numpy',k,'%.5f %.5f'%ratio(B),'%.5f %.5f'%ratio(B[:n*10].reshape(n,10,2).mean(1)),len(B))
E
python3 -I w/st.py; sed -n 1,40p out/log.md | cut -c1-160
````

### TOOL RESULT  2026-12-26T10:18:15

````
1 -0.69884 0.00023 0.00014 sign 0.524 rows 430
2 -0.69949 0.00040 0.00044 sign 0.370 rows 294
3 -0.69897 0.00064 0.00065 sign 0.231 rows 270
4 -0.69942 0.00064 0.00075 sign 0.136 rows 746
numpy 1 -0.69723 0.00146 -0.69666 0.00111 189
numpy 4 -0.70056 0.00600 -0.70056 0.00547 140
# Log (times from `date -u`)

## 2026-12-26 08:21 UTC. Reading
Read the entry for PC-4354, block H11, the collection page and the block page. Public issue search: 20 issues name PC-4354, none names H11.
Opened the two cited papers. Both known values are energies of variational states. The first paper also gives a DMRG extrapolation of -0.70449(129).

## 2026-12-26 08:21 to 08:25 UTC. Program and first scan
Wrote a projector determinant Monte Carlo program in C++. It measures the energy of a Trotter-projected free Fermi sea, which is an upper bound.
Checked on 2 x 3 sites against exact projection. On 8 x 8 the average sign is 0.96 at Theta = 1.0, 0.42 at 1.6, 0.14 at 2.0 and zero within error
at 3.0. Staggered trial fields raise the energy at short times. Dead end for now.

## 2026-12-26 08:25 to 08:28 UTC. Energy against projection time
Flat profile, dt = 0.1: -0.68912(21) at 1.0, -0.69183(26) at 1.2, -0.69550(57) at 1.6, -0.69655(88) at 1.8.

## 2026-12-26 08:28 to 08:31 UTC. Interaction profile
Stronger interaction on the outer slices lowers the energy at equal sign. Factor 0.4 is the best of the values tried at Theta = 1.0.
Weaker outer interaction is worse. Factors 0.8 and 1.2 lose too much sign.

## 2026-12-26 08:31 to 08:33 UTC. Repeat with fresh seeds
A four-seed value of -0.70088(78) at Theta = 1.6 was not confirmed. Twenty fresh seeds gave -0.69791(154). Pooled value -0.69836(132).
Theta = 1.4 gives -0.69675(51) from 24 seeds. No point is below -0.69928 with significance so far.

## 2026-12-26 08:36 to 08:39 UTC. Prior-work search
Public issue search repeated: no post names H11. Two December 2026 papers matter. arXiv 2612.39653 reports a D = 40 tensor network energy on the
same lattice that matches the neural value -0.69952. arXiv 2612.03996 publishes a variational projector Monte Carlo method close to ours.
The DMRG scripts and outputs behind -0.69840 and -0.70449(129) are public. No public code found that reaches -0.6992 on this lattice.
A Zenodo record of the same day certifies [-1.008, -0.6478] for the periodic 8 x 8 lattice, which is a different problem.
Result: the number and the method are public in part. Own runnable code and a tighter ground-state estimate would still be new.

## 2026-12-26 08:54 to 09:52 UTC. Variational projector program and dead ends
Wrote `src/vpq.cpp`: layers of site dependent Gutzwiller factors and hopping on a mean-field determinant, optimised after projection. Gradients
agree with finite differences of an exact enumeration. Best optimised states so far: -0.6973(3) at total time 1.0 and -0.6980(4) at 1.2.
Dead ends: second-neighbour hopping, bond singlet layers, Neel or two-wall or random patterns, singlet projection (sign goes to zero with the
rotation angle), charge-channel fields (phase averages to zero). Finding: coarse steps next to the middle slice raise the energy
(-0.6893(3) and -0.6883(6) with steps of 0.2). Steps must become finer towards the middle.

## 2026-12-26 09:52 to 10:08 UTC
- Energy against projection time from the best optimised 6-layer state with extra layers (.1 per layer, .05, .03 at the end): total times 1.46, 1.86, 2.26 gave 
- Exact tests on 2x4 and 3x3: steps that shrink geometrically towards the middle lose the least energy.
- Dead end: larger hop amplitudes in the outer layers. They help on 2x4 and 3x3 but raise the 8x8 energy by .003 to .009.
````

### TOOL CALL Bash  2026-12-26T10:18:35

````
command:
cd /WORK/PC-8300012; python3 -I - <<'E'
p='out/verify.py';t=open(p).read()
a=t.index("def tail_curve(");b=t.index("# ---------------------------------------------------------------- production data")
t=t[:a]+'''def tail_ratios(Lx, Ly, Ne, ms, U=8.):
    """Small-lattice states with the same four tails after six steps of .12. Exact energies per site, exact E0, and the ratio
    (E(tail 4) - E0) / (E(tail 1) - E(tail 4)): what is still missing divided by what the longer tail has gained."""
    occ, T, D = many_body(Lx, Ly, Ne, U); e, v = np.linalg.eigh(T); N = Lx*Ly; E0 = ground(T, D, U)/N; out = []
    for m in ms:
        s = make_state(Lx, Ly, Ne, U, [.1], m); p0 = np.outer(*[np.array([np.linalg.det(s.P[f][list(a), :]) for a in occ]) for f in (0, 1)]); r = []
        for k in (1, 4):
            dts = [.12]*6+TAILS[k]; p = p0.copy()
            for l, d in enumerate(dts):
                h = (d+dts[l+1])/2 if l+1 < len(dts) else d/2; x = np.exp(-h*(e-e[0])); p = p*np.exp(-U*d*D); p = v @ ((v.T @ p @ v)*np.outer(x, x)) @ v.T; p /= np.linalg.norm(p)
            r.append(float((p*(T @ p+p @ T.T+U*D*p)).sum())/N)
        out.append((m, r[0], r[1], (r[1]-E0)/(r[0]-r[1])))
    return E0, out
'''+t[b:]
open(p,'w').write(t)
E
cat > w/rat.py <<'E'
import sys;sys.argv=['x'];__file__='out/verify.py';exec(open(__file__).read())
t=time.time()
for a in ((2,4,3),(3,3,4),(2,5,4),(2,5,3),(3,3,3),(2,6,5),(3,4,5)):
    e,o=tail_ratios(*a,(0.,.2,.4)); print(a,'%.6f'%e,' '.join('m%.1f %.5f %.5f r %.2f'%q for q in o),'%.0fs'%(time.time()-t),flush=True)
E
timeout 118 python3 -I w/rat.py;python3 -I w/st.py
````

### TOOL RESULT  2026-12-26T10:19:17

````
(2, 4, 3) -0.718758 m0.0 -0.71178 -0.71355 r 2.94 m0.2 -0.70948 -0.71207 r 2.58 m0.4 -0.70413 -0.70859 r 2.28 0s
(3, 3, 4) -0.560139 m0.0 -0.54718 -0.55114 r 2.27 m0.2 -0.54634 -0.54829 r 6.10 m0.4 -0.54322 -0.54548 r 6.50 0s
(2, 5, 4) -0.682856 m0.0 -0.67876 -0.68038 r 1.53 m0.2 -0.67650 -0.67890 r 1.65 m0.4 -0.67102 -0.67526 r 1.79 1s
(2, 5, 3) -0.840382 m0.0 -0.83906 -0.83972 r 1.01 m0.2 -0.83856 -0.83947 r 0.99 m0.4 -0.83720 -0.83881 r 0.97 1s
(3, 3, 3) -0.841340 m0.0 -0.84005 -0.84093 r 0.47 m0.2 -0.83965 -0.84078 r 0.49 m0.4 -0.83848 -0.84036 r 0.52 1s
(2, 6, 5) -0.650185 m0.0 -0.64207 -0.64392 r 3.39 m0.2 -0.63893 -0.64159 r 3.24 m0.4 -0.63227 -0.63657 r 3.17 20s
(3, 4, 5) -0.668990 m0.0 -0.66542 -0.66649 r 2.33 m0.2 -0.66317 -0.66471 r 2.79 m0.4 -0.65852 -0.66106 r 3.13 42s
1 -0.69875 0.00022 0.00010 sign 0.525 rows 472
2 -0.69947 0.00035 0.00041 sign 0.370 rows 332
3 -0.69884 0.00061 0.00063 sign 0.231 rows 306
4 -0.69953 0.00060 0.00075 sign 0.136 rows 845
numpy 1 -0.69770 0.00136 -0.69776 0.00122 214
numpy 4 -0.70025 0.00566 -0.69926 0.00526 158
````

### TOOL CALL Bash  2026-12-26T10:19:37

````
command:
cd /WORK/PC-8300012; python3 -I - <<'E'
p='out/src/vsr.cpp';t=open(p).read()
a='  int nb=bs.size();printf("reduced parameters %d\\n",nb);'
assert t.count(a)==1
t=t.replace(a,r'''  if(mask&64){// few collective directions per block: x hops, y hops, trial hop pattern, trial rho pattern, trial m pattern, uniform g, pattern of g in layer 1
    bs.clear();auto add=[&](int k,int off,const M&z){double q=0;for(double y:z)q+=y*y;q=sqrt(q);vector<pair<int,double>>b;for(size_t j=0;j<z.size();j++)if(fabs(z[j])>1e-12)b.push_back({k*B+off+(int)j,z[j]/q});bs.push_back(b);};
    auto ctr=[&](const double*x,int n0){M z(x,x+n0);double q=0;for(double y:z)q+=y/n0;for(double&y:z)y-=q;return z;};const double*p0=P.b(0),*p1=P.b(1);
    for(int k=0;k<=P.n;k++){M hx(NBd,0.),hy(NBd,0.);for(int j=0;j<NBd;j++)(bd[j].second==bd[j].first+1?hx:hy)[j]=1;add(k,0,hx);add(k,0,hy);add(k,0,ctr(p0,NBd));add(k,NBd,ctr(p0+NBd,N));add(k,NBd+N,M(p0+NBd+N,p0+NBd+2*N));if(k){add(k,NBd+2*N,M(N,1.));add(k,NBd+2*N,ctr(p1+NBd+2*N,N));}}}
'''+a)
a='    printf("%3d E/N'
i=t.index(a)
t=t[:i]+'''    if(getenv("SHOW"))for(int k=nb-1;k>=0;k--){double f0=0,f1=0;for(int a=0;a<nb;a++){f0+=Q[a+k*nb]*F[0][a];f1+=Q[a+k*nb]*F[1][a];}printf("  mode %d s %.3f f %.4f %.4f\\n",k,ee[k],f0,f1);}
'''+t[i:]
open(p,'w').write(t)
E
g++ -O3 -march=native -mprefer-vector-width=512 -ffast-math -o w/vsr out/src/vsr.cpp /lib/x86_64-linux-gnu/libopenblas.so 2>&1 | grep -E error | head
export OPENBLAS_NUM_THREADS=1; kill -STOP $(cat w/paused.pids); SHOW=1 timeout 118 ./w/vsr sr out/states/F1.par w/x.par 16 1 850 .0 0 8 1 127 .1 4 > w/coll.log 2>&1; kill -CONT $(cat w/paused.pids); grep -v mode w/coll.log | cut -c1-230 | head -4; grep mode w/coll.log | awk '{print $2,$4,$6,$7}' | head -69 | column -c 150;date -u
````

### TOOL RESULT  2026-12-26T10:21:23

````
reduced parameters 68
   metric eigenvalues -1.415 -0.035 0.006 .. -0.004 0.306 1.293  signal^2/noise^2 0.013
  0 E/N -0.69878(0.00062) sign 0.5231  gain rate/N 0.000913 (top20 0.000232) noise/N 0.005382 maxstep 0.0000 scale 1.00 neg 30 emin -1.4e+00 emax 1.3 t 103
layer 1 hop 0.0908 g 1.0631
67 1.293 -0.0093 -0.0364	50 0.074 0.0227 -0.0126		33 0.005 0.0405 -0.0009		16 -0.036 0.0590 -0.0486
66 1.047 0.0532 -0.0717		49 0.069 0.0539 0.0287		32 0.002 0.0481 0.0089		15 -0.041 0.0270 -0.0291
65 0.939 -0.0106 0.0659		48 0.065 0.0178 -0.0199		31 0.000 -0.0033 -0.0344	14 -0.048 -0.0041 -0.0517
64 0.880 -0.0641 -0.0368	47 0.058 -0.0487 -0.0507	30 0.000 0.0000 0.0000		13 -0.057 0.0377 0.0455
63 0.720 0.0756 -0.0563		46 0.050 0.0353 0.0511		29 -0.001 -0.0194 0.0836	12 -0.060 -0.0318 0.0010
62 0.554 -0.0575 0.0458		45 0.049 -0.0814 0.0332		28 -0.004 0.0266 0.0434		11 -0.065 0.0303 0.0280
61 0.488 -0.0476 0.0152		44 0.040 0.0068 0.0486		27 -0.007 -0.0069 -0.0619	10 -0.076 0.0113 0.0123
60 0.422 0.0057 0.0549		43 0.037 -0.0480 0.0431		26 -0.009 -0.0009 0.0378	9 -0.120 -0.0163 -0.0128
59 0.374 0.0419 0.0039		42 0.031 -0.0171 0.0385		25 -0.013 -0.0224 0.0853	8 -0.142 0.0192 0.0780
58 0.306 0.0308 -0.0299		41 0.028 -0.0225 0.0021		24 -0.014 0.0092 0.0560		7 -0.207 -0.0037 0.0177
57 0.294 0.0983 0.0269		40 0.026 0.0054 -0.0057		23 -0.016 0.0024 -0.0338	6 -0.260 -0.0122 -0.0214
56 0.232 0.0695 0.0180		39 0.024 -0.0109 0.0571		22 -0.020 0.0352 0.0117		5 -0.367 -0.0384 -0.0311
55 0.187 0.0216 0.0589		38 0.019 0.0175 0.0011		21 -0.021 -0.0316 0.0099	4 -0.506 0.0248 -0.0126
54 0.134 0.0272 -0.0459		37 0.015 -0.0162 0.0006		20 -0.022 -0.0957 0.0293	3 -0.583 0.0118 0.0591
53 0.127 -0.0056 -0.0024	36 0.013 -0.0223 0.0018		19 -0.030 -0.0432 0.0633	2 -0.710 -0.0009 0.0517
52 0.103 0.0036 0.0177		35 0.011 -0.0333 -0.0139	18 -0.031 0.0672 0.1134		1 -0.889 0.0196 -0.0191
51 0.088 -0.0039 0.0137		34 0.006 0.0666 0.0362		17 -0.035 -0.0253 -0.0454	0 -1.415 -0.0221 0.0085
Sat Dec 26 10:21:23 UTC 2026
````

### TOOL CALL Bash  2026-12-26T10:22:13

````
command:
cd /WORK/PC-8300012; mkdir -p w/old; mv out/src/vsr.cpp w/old/; rm -f w/x.par
cat >> notes.md <<'E'
10:22 CORRECTION: vsr.cpp metric S lacks the connected part d_L d_R ln w, so its metric is wrong (moved to w/old, not public). The gradient and its noise matrix C are right.
Collective test (68 directions, 16 procs 100 s): |f|^2/noise^2 = .013 (chance +-.17). F1 is stationary within noise. No more optimisation.
PLAN phase B (detached, 20400 s): fast F4 x13 seed 4002, F2 x3 seed 2002, F1 x2 seed 1002, numpy remeasure F1 x2 (seeds 881, 882). Then re-run verify.py, fill numbers.
E0 rule: ratio r=(E4-E0)/(E1-E4) exact on 7 small lattices x 3 trial fields = .47 to 6.50, median 2.3.
E
python3 -I - <<'E'
import re
p='out/log.md';t=open(p).read()
t=t.replace("- Test of a full natural-gradient optimiser (src/vsr.cpp) on state F1. The gradient over 784 symmetric parameters is zero within its noise (signal to noise ratio of the squared norm .05, chance level .05). No further optimisation.","- Attempt at a full natural-gradient optimiser. Its metric estimator lacked the connected part of the second derivative, so the step was wrong and the program was dropped. The gradient part was correct. For F1 the gradient over all 784 symmetric parameters, and over 68 collective directions, is zero within its noise. No further optimisation.")
open(p,'w').write(t)
E
cat >> out/verify.py <<'E'
# ---------------------------------------------------------------- the claims
SHA = {1: '6b04924045528b56', 2: '1e467eb36005e5b7', 3: '50034bab8880bd3d', 4: '6aa4d6cac35d73c8'}
def load(k):
    t = open(os.path.join(HERE, 'states', 'F%d.par' % k), 'rb').read(); assert hashlib.sha256(t).hexdigest().startswith(SHA[k]), 'state file changed'; return State(t.decode())
ok = {}
def claim(n, good, text): ok[n] = bool(good); print('CLAIM %d: %s  %s' % (n, 'PASS' if good else 'FAIL', text), flush=True)
def main():
    t0 = time.time(); tick = lambda: print('   [%.0f s]' % (time.time()-t0), flush=True)
    print('Claim 1. The auxiliary-field formula gives the exact energy of the stored state (no time-step error).')
    worst = 0
    for a in ((2, 2, 1, 8., [.15, .05], .3, 0, 5), (2, 2, 2, 8., [.15, .05], .3, 0, 6), (2, 3, 2, 8., [.1], .3, 0, 7), (5, 1, 2, 8., [.1], .3, 0, 8), (2, 3, 3, 8., [.1], .3, 0, 9)):
        s = make_state(*a); x = fock_energy(s); y = enumerate_energy(s); occ, T, D = many_body(*a[:3], 8.); H = np.kron(T, np.eye(len(T)))+np.kron(np.eye(len(T)), T)+8*np.diag(D.ravel()); e0 = np.linalg.eigvalsh(H)[0]
        worst = max(worst, abs(x-y)); good = x >= e0-1e-10; worst = worst if good else 9.
        print('   %dx%d, %d+%d electrons, random parameters: full Fock space %.12f, sum over all fields %.12f, exact ground state %.6f' % (a[0], a[1], a[2], a[2], x, y, e0))
    zs = []
    for a, sec in (((2, 3, 2, 8., [.12]*3+TAILS[1], .3, 0, 11), 12), ((2, 4, 3, 8., [.12]*6+TAILS[4], .3, 0, 12), 25)):
        s = make_state(*a); x = fock_energy(s)/s.N; B = remeasure(s, sec, 5, nw=100); E, d = ratio(B); zs.append((E-x)/d)
        print('   %dx%d, %d layers: Fock space %.6f, numpy sampler %.6f(%.6f), %.1f sigma, per site' % (a[0], a[1], s.n, x, E, d, zs[-1]))
    claim(1, worst < 1e-9 and max(map(abs, zs)) < 4, 'largest difference between the two exact evaluations %.1e, sampler within 4 sigma' % worst); tick()
    print('Claim 2. Energies per site of the four stored states from the raw bins.')
    S = {}
    for k in (1, 2, 3, 4):
        s = load(k); ev = np.linalg.eigvalsh(sum(np.outer(np.eye(64)[i], np.eye(64)[j])*0 for i, j in [(0, 0)])+s.KT[0]); S[k] = q = summary(k)
        print('   F%d: %2d layers, E = %.5f +- %.5f  (single bins %.5f, blocks of 10 bins %.5f, spread of walkers %.5f), sign %.4f, %d walkers, %.3g samples, orbital gap of the determinant %.3f'
              % (k, s.n, q['E'], q['err'], q['s1'], q['s2'], q['s3'], q['sign'], q['walkers'], q['samples'], ev[28]-ev[27]))
    top = {k: S[k]['E']+2*S[k]['err'] for k in S}; kb = min(top, key=top.get)
    claim(2, all(S[k]['err'] <= ERRMAX[k] and abs(S[k]['E']-EREP[k]) < 2e-6 for k in S) and top[4] <= BOUND and all(q['s3'] < 2.2*q['err'] for q in S.values()),
          'F4: E + 2 sigma = %.5f <= %.5f. Smallest E + 2 sigma of the family: %.5f (F%d)' % (top[4], BOUND, top[kb], kb)); tick()
    print('Claim 3. Independent measurement of the stored states with the numpy sampler of this file.')
    good = True
    for k, sec in ((1, 130), (4, 90)):
        E, d = ratio(remeasure(load(k), sec, 20261226+k)); z = (E-S[k]['E'])/math.hypot(d, S[k]['err']); good &= abs(z) < 4
        print('   F%d in this run: %.4f(%.4f) against %.5f, %.1f sigma' % (k, E, d, S[k]['E'], z), flush=True)
    for k in (1, 4):
        fs = sorted(f for f in os.listdir(os.path.join(HERE, 'runs')) if f.startswith('numpy_F%d' % k)); B = [np.loadtxt(os.path.join(HERE, 'runs', f)) for f in fs]
        bl = np.concatenate([b[:len(b)//10*10].reshape(-1, 10, 2).mean(1) for b in B]); E, d = ratio(bl); z = (E-S[k]['E'])/math.hypot(d, S[k]['err']); good &= abs(z) < 4
        print('   F%d stored longer numpy run: %.5f(%.5f) against %.5f, %.1f sigma' % (k, E, d, S[k]['E'], z))
    claim(3, good, 'all four comparisons within 4 sigma'); tick()
    print('Claim 4. Estimate of E0 from the gain between F1 and F4 and exact small-lattice ratios.')
    R = []
    for a in ((2, 4, 3), (3, 3, 4), (2, 5, 4), (2, 5, 3), (3, 3, 3), (3, 4, 5)):
        e0, o = tail_ratios(*a, (0., .2, .4)); R += [q[3] for q in o]; print('   %dx%d, %d+%d: E0 = %.6f, ratios ' % (a[0], a[1], a[2], a[2], e0)+' '.join('%.2f' % q[3] for q in o), flush=True)
    r0 = float(np.median(R)); r1, r2 = min(R), max(R); gain = S[1]['E']-S[4]['E']; est = S[4]['E']-r0*gain
    stat = math.hypot((1+r0)*S[4]['err'], r0*S[1]['err']); lo = S[4]['E']-r2*gain; hi = S[4]['E']-r1*gain
    print('   gain F1 to F4 %.5f, ratio median %.2f, range %.2f to %.2f' % (gain, r0, r1, r2))
    claim(4, abs(est-E0REP[0]) < 1e-4 and stat <= E0REP[1] and lo >= E0REP[2] and hi <= E0REP[3], 'E0 = %.4f, statistical error %.4f, systematic range %.4f to %.4f' % (est, stat, lo, hi)); tick()
    print('Claim 5. Negative controls. Wrong inputs must be rejected.')
    s = make_state(2, 2, 2, 8., [.15, .05], .3, 0, 6); x = fock_energy(s); s.a = s.a*1.02; c1 = abs(enumerate_energy(s)-x) > 1e-4
    t = open(os.path.join(HERE, 'states', 'F1.par')).read().split('\n'); h = t[0].split(); h[4] = '8'; w = State(' '.join(h)+'\n'+'\n'.join(t[1:9]+[t[10]])); w.g[-1] *= 6; w.a = np.arccosh(np.exp(w.g/2))
    E, d = ratio(remeasure(w, 45, 99)); z = (E-S[1]['E'])/math.hypot(d, S[1]['err']); c2 = abs(z) > 5
    print('   field strength wrong by 2 percent: exact check rejects it: %s' % c1); print('   F1 with a damaged last layer: %.4f(%.4f), %.1f sigma away from F1, rejected: %s' % (E, d, z, c2))
    claim(5, c1 and c2, 'both wrong inputs are rejected'); tick()
    print('ALL CLAIMS PASS' if all(ok.values()) else 'SOME CLAIM FAILS'); return 0 if all(ok.values()) else 1
# reported numbers (rounded outward), compared with what the raw bins give
EREP = {1: 0, 2: 0, 3: 0, 4: 0}; ERRMAX = {1: 1, 2: 1, 3: 1, 4: 1}; BOUND = 0; E0REP = (-.7, 1, -1, 1)
if __name__ == '__main__': sys.exit(main())
E
python3 -I - <<'E'
p='out/verify.py';t=open(p).read()
t=t.replace("s.P = []; s.W","s.P = []; s.KT = [K(p[0], 1), K(p[0], -1)]; s.W",1).replace("ev = np.linalg.eigvalsh(sum(np.outer(np.eye(64)[i], np.eye(64)[j])*0 for i, j in [(0, 0)])+s.KT[0])","ev = np.linalg.eigvalsh(s.KT[0])")
t=t.replace("if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'remeasure':\n    remeasure(State(open(sys.argv[2]).read()), float(sys.argv[3]), int(sys.argv[4]), out=sys.argv[5]); sys.exit(0)\n","")
t=t.replace("if __name__ == '__main__': sys.exit(main())","""if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'remeasure': remeasure(State(open(sys.argv[2]).read()), float(sys.argv[3]), int(sys.argv[4]), out=sys.argv[5])
    else: sys.exit(main())""")
open(p,'w').write(t)
E
cd out; (time python3 -I verify.py) > ../w/v1.log 2>&1 &
sleep 100; cat /WORK/PC-8300012/w/v1.log | cut -c1-260
````

### TOOL RESULT  2026-12-26T10:23:53

````
Claim 1. The auxiliary-field formula gives the exact energy of the stored state (no time-step error).
   2x2, 1+1 electrons, random parameters: full Fock space -2.829419866997, sum over all fields -2.829419866997, exact ground state -3.207751
   2x2, 2+2 electrons, random parameters: full Fock space -0.232942047077, sum over all fields -0.232942047077, exact ground state -1.320235
   2x3, 2+2 electrons, random parameters: full Fock space -3.952497272532, sum over all fields -3.952497272532, exact ground state -4.580883
   5x1, 2+2 electrons, random parameters: full Fock space -1.386851410384, sum over all fields -1.386851410384, exact ground state -2.725713
   2x3, 3+3 electrons, random parameters: full Fock space 1.107170483933, sum over all fields 1.107170483933, exact ground state -2.177794
   2x3, 6 layers: Fock space -0.574855, numpy sampler -0.571317(0.002610), 1.4 sigma, per site
   2x4, 12 layers: Fock space -0.512831, numpy sampler -0.505219(0.003498), 2.2 sigma, per site
CLAIM 1: PASS  largest difference between the two exact evaluations 3.1e-16, sampler within 4 sigma
   [40 s]
Claim 2. Energies per site of the four stored states from the raw bins.
   F1:  9 layers, E = -0.69873 +- 0.00018  (single bins 0.00018, blocks of 10 bins 0.00018, spread of walkers 0.00006), sign 0.5243, 3 walkers, 2.45e+06 samples, orbital gap of the determinant 0.283
   F2: 10 layers, E = -0.69958 +- 0.00034  (single bins 0.00032, blocks of 10 bins 0.00034, spread of walkers 0.00036), sign 0.3703, 3 walkers, 1.6e+06 samples, orbital gap of the determinant 0.283
   F3: 11 layers, E = -0.69863 +- 0.00056  (single bins 0.00056, blocks of 10 bins 0.00048, spread of walkers 0.00088), sign 0.2311, 3 walkers, 1.47e+06 samples, orbital gap of the determinant 0.283
   F4: 12 layers, E = -0.69948 +- 0.00054  (single bins 0.00052, blocks of 10 bins 0.00054, spread of walkers 0.00060), sign 0.1368, 9 walkers, 4.06e+06 samples, orbital gap of the determinant 0.283
CLAIM 2: FAIL  F4: E + 2 sigma = -0.69840 <= 0.00000. Smallest E + 2 sigma of the family: -0.69889 (F2)
   [40 s]
````

### TOOL CALL Bash  2026-12-26T10:24:01

````
command:
cd /WORK/PC-8300012; cat > w/nt.py <<'E'
import sys;sd=int(sys.argv[1]);sys.argv=['x'];__file__='out/verify.py';exec(open(__file__).read())
s=make_state(2,4,3,8.,[.12]*6+TAILS[4],.3,0,12);x=fock_energy(s)/8
w=Walkers(s,100,sd);[w.sweep(False) for _ in range(40)];r=[];t=time.time();mx=0
while time.time()-t<75:
    o=w.sweep();mx=max(mx,max(abs(q[2]).max() for q in o));r.append([np.mean([q[0].mean() for q in o]),np.mean([(q[0]*q[2]).mean() for q in o])/8])
B=np.array(r);n=len(B)//20*20;E,d=ratio(B[:n].reshape(-1,20,2).mean(1));print(sd,'%.6f %.6f(%.6f) z %.2f single-sweep err %.6f max|e| %.0f sweeps %d'%(x,E,d,(E-x)/d,ratio(B)[1],mx,len(B)))
E
P4=$(ps -u $USER -o pid,args | awk '$2=="./w/fast" && $3 ~ /F4.par$/{print $1}'); kill -STOP $P4
for s in 1 2 3 4 5 6 7 8; do timeout 110 python3 -I w/nt.py $s & done; wait; kill -CONT $P4; tail -n +16 w/v1.log | cut -c1-200;date -u
````

### TOOL RESULT  2026-12-26T10:25:51

````
Claim 1. The auxiliary-field formula gives the exact energy of the stored state (no time-step error).
   2x2, 1+1 electrons, random parameters: full Fock space -2.829419866997, sum over all fields -2.829419866997, exact ground state -3.207751
   2x2, 2+2 electrons, random parameters: full Fock space -0.232942047077, sum over all fields -0.232942047077, exact ground state -1.320235
   2x3, 2+2 electrons, random parameters: full Fock space -3.952497272532, sum over all fields -3.952497272532, exact ground state -4.580883
   5x1, 2+2 electrons, random parameters: full Fock space -1.386851410384, sum over all fields -1.386851410384, exact ground state -2.725713
   2x3, 3+3 electrons, random parameters: full Fock space 1.107170483933, sum over all fields 1.107170483933, exact ground state -2.177794
   2x3, 6 layers: Fock space -0.574855, numpy sampler -0.571263(0.002634), 1.4 sigma, per site
   2x4, 12 layers: Fock space -0.512831, numpy sampler -0.505363(0.003518), 2.1 sigma, per site
CLAIM 1: PASS  largest difference between the two exact evaluations 3.1e-16, sampler within 4 sigma
   [40 s]
Claim 1. The auxiliary-field formula gives the exact energy of the stored state (no time-step error).
   2x2, 1+1 electrons, random parameters: full Fock space -2.829419866997, sum over all fields -2.829419866997, exact ground state -3.207751
   2x2, 2+2 electrons, random parameters: full Fock space -0.232942047077, sum over all fields -0.232942047077, exact ground state -1.320235
   2x3, 2+2 electrons, random parameters: full Fock space -3.952497272532, sum over all fields -3.952497272532, exact ground state -4.580883
   5x1, 2+2 electrons, random parameters: full Fock space -1.386851410384, sum over all fields -1.386851410384, exact ground state -2.725713
   2x3, 3+3 electrons, random parameters: full Fock space 1.107170483933, sum over all fields 1.107170483933, exact ground state -2.177794
   2x3, 6 layers: Fock space -0.574855, numpy sampler -0.571300(0.002657), 1.3 sigma, per site
   2x4, 12 layers: Fock space -0.512831, numpy sampler -0.505462(0.003540), 2.1 sigma, per site
CLAIM 1: PASS  largest difference between the two exact evaluations 3.1e-16, sampler within 4 sigma
   [40 s]
Claim 1. The auxiliary-field formula gives the exact energy of the stored state (no time-step error).
   2x2, 1+1 electrons, random parameters: full Fock space -2.829419866997, sum over all fields -2.829419866997, exact ground state -3.207751
   2x2, 2+2 electrons, random parameters: full Fock space -0.232942047077, sum over all fields -0.232942047077, exact ground state -1.320235
   2x3, 2+2 electrons, random parameters: full Fock space -3.952497272532, sum over all fields -3.952497272532, exact ground state -4.580883
   5x1, 2+2 electrons, random parameters: full Fock space -1.386851410384, sum over all fields -1.386851410384, exact ground state -2.725713
   2x3, 3+3 electrons, random parameters: full Fock space 1.107170483933, sum over all fields 1.107170483933, exact ground state -2.177794
   2x3, 6 layers: Fock space -0.574855, numpy sampler -0.571263(0.002634), 1.4 sigma, per site
   2x4, 12 layers: Fock space -0.512831, numpy sampler -0.505462(0.003540), 2.1 sigma, per site
CLAIM 1: PASS  largest difference between the two exact evaluations 3.1e-16, sampler within 4 sigma
   [40 s]
Claim 1. The auxiliary-field formula gives the exact energy of the stored state (no time-step error).
   2x2, 1+1 electrons, random parameters: full Fock space -2.829419866997, sum over all fields -2.829419866997, exact ground state -3.207751
   2x2, 2+2 electrons, random parameters: full Fock space -0.232942047077, sum over all fields -0.232942047077, exact ground state -1.320235
   2x3, 2+2 electrons, random parameters: full Fock space -3.952497272532, sum over all fields -3.952497272532, exact ground state -4.580883
   5x1, 2+2 electrons, random parameters: full Fock space -1.386851410384, sum over all fields -1.386851410384, exact ground state -2.725713
   2x3, 3+3 elec
[... 13512 more characters cut ...]
````

## ASSISTANT  2026-12-26T10:25:55

That printout was my own mistake: the test helper ran the whole checker eight times instead of only its functions. Fixed, and now I run the intended test of the numpy sampler with 8 different seeds.

### TOOL CALL Bash  2026-12-26T10:25:56

````
command:
cd /WORK/PC-8300012; sed -i "s/sys.argv=\['x'\];__file__='out\/verify.py'/sys.argv=['x'];__name__='v';__file__='out\/verify.py'/" w/nt.py w/st.py w/rat.py
P4=$(ps -u $USER -o pid,args | awk '$2=="./w/fast" && $3 ~ /F4.par$/{print $1}'); kill -STOP $P4
for s in 1 2 3 4 5 6 7 8; do timeout 110 python3 -I w/nt.py $s > w/nt.$s & done; wait; kill -CONT $P4; cat w/nt.? | cut -c1-200;date -u; tail -n +16 w/v1.log | cut -c1-220
````

### TOOL RESULT  2026-12-26T10:27:13

````
[1]   Done                    timeout 110 python3 -I w/nt.py $s > w/nt.$s
[2]   Done                    timeout 110 python3 -I w/nt.py $s > w/nt.$s
[3]   Done                    timeout 110 python3 -I w/nt.py $s > w/nt.$s
[6]   Done                    timeout 110 python3 -I w/nt.py $s > w/nt.$s
[7]-  Done                    timeout 110 python3 -I w/nt.py $s > w/nt.$s
[8]+  Done                    timeout 110 python3 -I w/nt.py $s > w/nt.$s
[4]-  Done                    timeout 110 python3 -I w/nt.py $s > w/nt.$s
[5]+  Done                    timeout 110 python3 -I w/nt.py $s > w/nt.$s
1 -0.512831 -0.511510(0.002343) z 0.56 single-sweep err 0.002314 max|e| 1525 sweeps 2260
2 -0.512831 -0.511919(0.002120) z 0.43 single-sweep err 0.001962 max|e| 552 sweeps 2300
3 -0.512831 -0.515097(0.001966) z -1.15 single-sweep err 0.002054 max|e| 792 sweeps 2275
4 -0.512831 -0.514633(0.002347) z -0.77 single-sweep err 0.002281 max|e| 1526 sweeps 2260
5 -0.512831 -0.509432(0.002237) z 1.52 single-sweep err 0.001983 max|e| 802 sweeps 2265
6 -0.512831 -0.514396(0.002295) z -0.68 single-sweep err 0.002085 max|e| 1162 sweeps 2312
7 -0.512831 -0.511610(0.002128) z 0.57 single-sweep err 0.001977 max|e| 720 sweeps 2333
8 -0.512831 -0.512309(0.002446) z 0.21 single-sweep err 0.002358 max|e| 1744 sweeps 2296
Sat Dec 26 10:27:13 UTC 2026
CLAIM 2: FAIL  F4: E + 2 sigma = -0.69840 <= 0.00000. Smallest E + 2 sigma of the family: -0.69889 (F2)
   [40 s]
Claim 3. Independent measurement of the stored states with the numpy sampler of this file.
   F1 in this run: -0.6963(0.0030) against -0.69873, 0.8 sigma
````

### TOOL CALL Bash  2026-12-26T10:27:23

````
command:
cd /WORK/PC-8300012; cat > w/phaseB.sh <<'E'
#!/bin/sh
# phase B: 20 processes, 20400 s, then job.done
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
D=/WORK/PC-8300012; cd $D; S=20400
./w/fast out/states/F4.par 12 $S 4002 100 out/runs/B_F4.txt 2000 &
./w/fast out/states/F2.par 4 $S 2002 100 out/runs/B_F2.txt 2000 &
./w/fast out/states/F1.par 2 $S 1002 100 out/runs/B_F1.txt 2000 &
python3 -I w/rem1.py remeasure out/states/F1.par $S 881 out/runs/numpy_F1_b.txt &
python3 -I w/rem1.py remeasure out/states/F1.par $S 882 out/runs/numpy_F1_c.txt &
wait
date -u > out/runs/B_end.txt
touch job.done
E
grep -c . w/v1.log; tail -5 w/v1.log | cut -c1-200; python3 -I /TOOLS/list_issues.py PC-4354 | grep -i -E "H11|issue\(s\)" | cut -c1-200; sleep 50; tail -3 w/v1.log | cut -c1-200; python3 -I w/st.py
````

### TOOL RESULT  2026-12-26T10:28:14

````
30
   2x4, 3+3: E0 = -0.718758, ratios 2.94 2.58 2.28
   3x3, 4+4: E0 = -0.560139, ratios 2.27 6.10 6.50
   2x5, 4+4: E0 = -0.682856, ratios 1.53 1.65 1.79
   2x5, 3+3: E0 = -0.840382, ratios 1.01 0.99 0.97
   3x3, 3+3: E0 = -0.841340, ratios 0.47 0.49 0.52
20 issue(s) name PC-4354
   gain F1 to F4 0.00075, ratio median 2.03, range 0.47 to 6.50
CLAIM 4: FAIL  E0 = -0.7010, statistical error 0.0017, systematic range -0.7043 to -0.6998
   [330 s]
1 -0.69878 0.00017 0.00007 sign 0.525 rows 826
2 -0.69938 0.00027 0.00027 sign 0.370 rows 594
3 -0.69864 0.00045 0.00037 sign 0.231 rows 546
4 -0.69965 0.00049 0.00060 sign 0.137 rows 1223
numpy 1 -0.69874 0.00101 -0.69883 0.00099 427
numpy 4 -0.70278 0.00428 -0.70301 0.00334 321
````

### TOOL CALL Bash  2026-12-26T10:28:21

````
command:
cd /WORK/PC-8300012; sleep 45; tail -5 w/v1.log | cut -c1-200
P=$(ps -u $USER -o pid,args | awk '($2=="./w/fast" && $3 ~ /^out\/states/) || ($4=="w/rem1.py") {print $1}'); echo $P | wc -w; kill $P; sleep 1; ps -u $USER -o pid,args | grep -E 'w/fast|rem1.py|verify.py' | grep -v grep | wc -l
tail -c 200 out/runs/A_F4.txt; awk 'NF!=11' out/runs/A_F?.txt | wc -l; rm -f job.done job.pid
setsid nohup sh -c 'echo $$ > job.pid; exec sh w/phaseB.sh' > out/runs/job.log 2>&1 &
sleep 3; cat job.pid; ps -u $USER -o pid,args | grep -E 'w/fast|rem1.py' | grep -v grep | wc -l; date -u; date -u -d '+20600 sec'
````

### TOOL RESULT  2026-12-26T10:29:10

````
SOME CLAIM FAILS

real	6m31.816s
user	6m25.526s
sys	0m6.012s
24
0
92.97944 1402.53809 558 0 2143.55 137.81 1300.6
0 144 4000 443.9775471 -19134.76554 1092.667118 442 0 2176.5 142.387 1301.7
2 144 4000 518.3603874 -24288.50812 1413.36537 524 0 2185.25 111.245 1302.8
0
[1]+  Done                    setsid nohup sh -c 'echo $$ > job.pid; exec sh w/phaseB.sh' > out/runs/job.log 2>&1
1395569
23
Sat Dec 26 10:29:10 UTC 2026
Sat Dec 26 16:12:30 UTC 2026
````

### TOOL CALL Bash  2026-12-26T10:29:23

````
command:
cd /WORK/PC-8300012; grep -A4 'Claim 5' w/v1.log | cut -c1-200
cat > wait.json <<'E'
{"pid": 1395569, "done_file": "job.done", "what": "Phase B production of the fixed states F1, F2, F4 (20 processes, 20400 s, ends about 16:12 UTC on 2026-12-26)", "next": "1. python3 -I w/st.py for the pooled energies (phases A and B). 2. Put the numbers into the constants EREP, ERRMAX, BOUND, E0REP at the end of out/verify.py, rounded outward. 3. Run cd out && python3 -I verify.py > check_output.txt. 4. Fill sections 6 and 7 of out/proof.md, README.md, summary.json, log.md, sources.md. 5. Repeat the prior-work search and the public issue search. 6. Verdict and final line. Details in notes.md, section FINISH."}
E
python3 -I - <<'E'
p='out/log.md';t=open(p).read()
t+='''
## 2026-12-26 10:18 to 10:30 UTC
- Wrote `verify.py`: exact small-lattice checks, analysis of the raw bins, an independent numpy sampler, the E0 estimate and negative controls.
  First full run 6 min 32 s. The numpy sampler gave -0.6988(10) for F1, the C++ sampler -0.6988(2). Eight seeds on a 2x4 lattice agree with the exact value.
- Phase A stopped at 10:29 UTC (all complete bins kept). Energies so far: F1 -0.69878(17), F2 -0.69938(27), F3 -0.69864(45), F4 -0.69965(49).
- Phase B started at 10:29 UTC, detached, 20400 s: F4 with 12 walkers, F2 with 4, F1 with 2, numpy sampler on F1 with 2 processes. New seeds.
  The states and the length of the run were fixed before the start.
'''
open(p,'w').write(t)
p='notes.md';t=open(p).read()
t+='''
## FINISH (after phase B, job pid in job.pid, started 10:29 UTC, ends ~16:12 UTC)
- Data: out/runs/A_F*.txt (phase A) and B_F*.txt (phase B), numpy_F*.txt. w/st.py pools them (verify.summary).
- Phase A result: F1 -0.69878(17), F2 -0.69938(27), F3 -0.69864(45), F4 -0.69965(49). E0 rule gave -0.7010, stat .0017, syst -0.7043 to -0.6998.
- verify.py needs EREP (values to 1e-6), ERRMAX, BOUND, E0REP. Full run about 6.5 min. Claims: 1 exactness, 2 energies and bound, 3 numpy remeasurement, 4 E0, 5 negative controls.
- Pre-registered choice: main bound = F4. If F2 gives a smaller E+2sigma, name both and say that the minimum of the family was taken (correct for 4 looks).
- The state is a REPRODUCTION if E+2sigma > -0.69952. Claim a new best value only if E+2sigma < -0.69952 clearly.
- Still to do: README, proof.md sections 6 and 7 (skeleton there), sources (add 2612.03996 read parts, 2611.16430, 2612.06824, 2512.02666), summary.json, remove vp2/vp3/vpc from out/src or mark as dead ends.
'''
open(p,'w').write(t)
E
date -u
````

### TOOL RESULT  2026-12-26T10:29:23

````
Claim 5. Negative controls. Wrong inputs must be rejected.
   field strength wrong by 2 percent: exact check rejects it: True
   F1 with a damaged last layer: -0.6176(0.0069), 11.7 sigma away from F1, rejected: True
CLAIM 5: PASS  both wrong inputs are rejected
   [392 s]
Sat Dec 26 10:29:23 UTC 2026
````

### TOOL CALL Bash  2026-12-26T10:29:25

````
command:
cd /WORK/PC-8300012; ls -la out/src out/runs | awk '{print $5,$9}'; grep -n -i -E "PC-8300012|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|user" -r out | cut -c1-160 | head; for id in 2611.16430 2612.06824; do python3 -I /TOOLS/read_paper.py $id | head -10 | cut -c1-700; done
````

### TOOL RESULT  2026-12-26T10:29:25

````
4096 .
4096 ..
65630 A_F1.txt
47590 A_F2.txt
43338 A_F3.txt
97383 A_F4.txt
437 B_F1.txt
881 B_F2.txt
1727 B_F4.txt
0 job.log
8432 numpy_F1.txt
6543 numpy_F4.txt
 
 
 
4096 .
4096 ..
10842 fast.cpp
29894 vp2.cpp
25778 vp3.cpp
9024 vpc.cpp
25315 vpq.cpp
cache file: /PAPERS/2611.16430.txt (368 lines)
# Multi-reference variational states resolve stripe selection and local $d$-wave pairing in the Hubbard model

arXiv:2611.16430 (fetched 2026-12-26)

## Abstract

Whether stripes compete with $d$-wave superconductivity or promote pairing through fluctuations remains unsettled in the two-dimensional Hubbard model. Using multi-reference neural variational auxiliary-field quantum Monte Carlo (MR-nVAFQMC) at $U/t=8$, we superpose unpaired Slater determinants across stripe periods and domain-wall positions, reaching variational energies competitive with leading benchmarks on periodic lattices up to $32\times32$ sites. For cuprate next-nearest-neighbor hopping ($t'/t=-0.2$), diagonal hopping preserves electron-doped antiferromagnetism while kinetically frustrating hole motion into Yamada stripes with a dome of short-range connected $d$-wave pairing. At $1/8

Full text source: arxiv html
cache file: /PAPERS/2612.06824.txt (1306 lines)
# Spin-Projected Variational Auxiliary-Field Quantum Monte Carlo for Strongly Correlated Molecules

arXiv:2612.06824 (fetched 2026-12-26)

## Abstract

Low-lying states of different total spin can be nearly degenerate in strongly correlated molecules, which makes total-spin symmetry important for accurately describing the electronic structure of such systems. By exploiting the feature of imaginary-time evolution, the recently developed variational auxiliary-field quantum Monte Carlo (VAFQMC) method provides a new way of representing the wavefunction compactly, but it does not enforce total-spin symmetry by construction. In this work, we introduce spin-projected VAFQMC (SP-VAFQMC) by applying a spin projector to the VAFQMC ansatz, eliminating spin contamination while retaining the ansatz's expressive power. After being simplified by restrict

Full text source: arxiv html
````

### TOOL CALL Bash  2026-12-26T10:29:39

````
command:
cd /WORK/PC-8300012; mv out/src/vp2.cpp out/src/vp3.cpp out/src/vpc.cpp w/old/; cp w/extg.py out/src/add_tail.py
python3 -I - <<'E'
p='out/src/add_tail.py';t=open(p).read()
t=t.replace("# extg.py IN OUT dt1,dt2,...: append physical layers with the given steps (symmetric Trotter each)","# add_tail.py IN OUT dt1,dt2,... : appends plain Trotter layers with these steps to a state file.\n# F1 = base + .04,.03,.02   F2 = base + .06,.05,.04,.03   F3 = base + .08,.07,.055,.045,.03   F4 = base + .1,.085,.07,.055,.04,.03")
open(p,'w').write(t)
E
python3 -I out/src/add_tail.py out/states/base.par w/chk.par .1,.085,.07,.055,.04,.03 && cmp w/chk.par out/states/F4.par && echo same
sed -i 's#  out/states/#  #' out/states/SHA256SUMS; (cd out/states && sha256sum -c SHA256SUMS | tail -2)
cat >> out/sources.md <<'E'
- https://arxiv.org/abs/2611.16430 : abstract and the part on the energy against projection time. Neural variational auxiliary field Monte Carlo with several
  reference determinants, periodic lattices. Closest neural relative of the method. No open 8 x 8 energy found in the text.
- https://arxiv.org/abs/2612.06824 : abstract only. Spin-projected variational auxiliary field Monte Carlo for molecules.
- https://arxiv.org/abs/2512.02666 : abstract and Fig. 8 caption, text search. Tensor networks on a Hilbert curve for the same open 8 x 8 lattice at n = 0.875,
  U = 8. The energies are only in a figure. A text search finds no value near -0.69 or -0.70.
E
cat >> out/proof.md <<'E'

Rounding: all operations are in double precision. The program compares the updated Green function with a fresh one once per bin and reports a relative
difference above $10^{-4}$. No run reported one. `verify.py` repeats the measurement with other code.

**Errors.** Bins of 4000 consecutive measurements of one walker are stored. The standard error is the larger of two delete-one jackknife errors of
the ratio, one over single bins and one over blocks of 10 bins of the same walker. The spread between independent walkers is a third
estimate and must agree. These are standard errors of a sampled quantity, so the bound is a statement at a stated confidence level and not a
certified inequality.

## 6. Measured energies

@@TABLE@@

## 7. Estimate of $E_0$ (not a theorem)

Let $E_1$ and $E_4$ be the energies of F1 and F4. The two states differ only in the length of the last stage (.09 and .38). Put
$$r=\frac{E_4-E_0}{E_1-E_4}.$$
On small lattices everything is computed exactly, with six plain steps of .12 on a mean-field determinant (staggered field 0, .2 or .4) followed by the same
last stages. The six lattices of the checker and 2 x 6 with 5 + 5 electrons give 21 values of $r$ from .47 to 6.50. For 8 x 8 we take
$E_0=E_4-r(E_1-E_4)$ with the median of the 18 values of the checker, the whole range of $r$ as the systematic range, and the error of $E_1$ and $E_4$ as the
statistical error. The assumption is that $r$ for 8 x 8 lies in the range seen on the small lattices. This is not proved. The gaps of a larger
lattice are smaller, which favours large $r$, so the lower end of the range is the less safe one.

@@E0@@
E
sleep 20; cat out/runs/job.log; wc -l out/runs/B_F*.txt | tail -4; NS=64 python3 -I w/pool.py out/runs/B_F4.txt; date -u
cat >> notes.md <<'E'
10:32 vp2, vp3, vpc moved to w/old. out/src: fast.cpp, vpq.cpp, add_tail.py. proof.md has placeholders @@TABLE@@ and @@E0@@. sources.md updated. Still missing: README.md, summary.json.
E
````

### TOOL RESULT  2026-12-26T10:29:59

````
same
F4.par: OK
base.par: OK
   22 out/runs/B_F1.txt
   40 out/runs/B_F2.txt
   96 out/runs/B_F4.txt
  158 total
out/runs/B_F4.txt sign 0.1342 E -0.70101(0.00174 walkers)(0.00187 bins) S2 2.532 simple 0.00000(0.00000) bins 96 kurt 3.3
Sat Dec 26 10:29:59 UTC 2026
````

## ASSISTANT  2026-12-26T10:30:02

Done.

## USER  2026-12-26T18:21:02

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T18:21:07

````
command:
cd /WORK/PC-8300012; date -u; ls job.done; cat out/runs/B_end.txt out/runs/job.log; wc -l out/runs/*F*.txt | tail -12; awk 'NF!=11' out/runs/[AB]_F?.txt | wc -l; python3 -I w/st.py; NS=64 python3 -I w/pool.py out/runs/B_F?.txt; python3 -I - <<'E'
import sys;sys.argv=['x'];__name__='v';__file__='out/verify.py';exec(open(__file__).read())
import glob
for k in (1,4):
    B=[np.loadtxt(f) for f in sorted(glob.glob('out/runs/numpy_F%d*'%k))];bl=np.concatenate([b[:len(b)//10*10].reshape(-1,10,2).mean(1) for b in B]);print('numpy',k,'%.5f %.5f'%ratio(bl),[len(b) for b in B])
E
python3 -I /TOOLS/list_issues.py PC-4354 | grep -i -E "H11|issue\(s\)" | cut -c1-200
````

### TOOL CALL Bash  2026-12-26T18:21:09

````
command:
cd /WORK; for id in 2502.13454 2507.02644 2612.03996; do echo "== $id"; python3 -I /TOOLS/list_citing.py $id --grep "8x8,open bound,Hubbard" 2>&1 | cut -c1-170 | head -25; done; python3 -c "
import json;d=json.load(open('/WORK/PC-8300012/input/problem.json'));print([(k,str(v)[:80]) for k,v in d.items() if 'issue' in k])"
````

### TOOL RESULT  2026-12-26T18:21:09

````
Sat Dec 26 18:21:08 UTC 2026
Sat Dec 26 16:09:28 UTC 2026
    861 out/runs/A_F1.txt
    625 out/runs/A_F2.txt
    576 out/runs/A_F3.txt
   1304 out/runs/A_F4.txt
   9014 out/runs/B_F1.txt
  16414 out/runs/B_F2.txt
  41681 out/runs/B_F4.txt
    448 out/runs/numpy_F1.txt
   8148 out/runs/numpy_F1_b.txt
   8074 out/runs/numpy_F1_c.txt
    337 out/runs/numpy_F4.txt
  87482 total
0
1 -0.69867 0.00005 0.00006 sign 0.525 rows 9875
2 -0.69910 0.00005 0.00001 sign 0.369 rows 17039
3 -0.69867 0.00043 0.00027 sign 0.231 rows 576
4 -0.69967 0.00008 0.00011 sign 0.136 rows 42985
numpy 1 -0.69840 0.00100 -0.69850 0.00098 448
numpy 4 -0.70067 0.00419 -0.70104 0.00379 337
out/runs/B_F1.txt sign 0.5254 E -0.69866(0.00007 walkers)(0.00005 bins) S2 2.499 simple 0.00000(0.00000) bins 9014 kurt 3.1
out/runs/B_F2.txt sign 0.3689 E -0.69909(0.00001 walkers)(0.00005 bins) S2 2.524 simple 0.00000(0.00000) bins 16414 kurt 3.0
out/runs/B_F4.txt sign 0.1355 E -0.69967(0.00011 walkers)(0.00008 bins) S2 2.553 simple 0.00000(0.00000) bins 41681 kurt 3.0
numpy 1 -0.69855 0.00017 [448, 8148, 8074]
numpy 4 -0.70104 0.00379 [337]
  [PC-4354] Solution: H11, reproducible 8×8 OBC Hubbard VMC+Lanczos energy −0.68517(64) and certified lower bound ≥ −0.954529 (partial result)
29 issue(s) name PC-4354
````

### TOOL RESULT  2026-12-26T18:22:56

````
== 2502.13454
== public issues that name 2502.13454: 1
  #9295 2026-12-26  [PC-4354] Solution: H11, reproducible 8×8 OBC Hubbard VMC+Lanczos energy −0.68517(64) and certified lower bound ≥ −0.954529 (parti  type:soluti
== papers that cite 2502.13454 (INSPIRE only, the list can be incomplete, so add a web search for the title): 41, 11 with 8x8/open bound/hubbard
  2026-10-21  Extreme competition between stripes and superconductivity in the hole-doped Hubbard model  2610.30321
  2026-09-04  Compiling the 2D Fermi-Hubbard ground-state energy estimation algorithm for active volume quantum architectures  2609.05316
  2026-08-12  Superconductivity in the $t$-$t'$ Hubbard Model from Symmetry-Preserving Neural-Network Quantum States  2608.12465
  2026-07-26  Flow-Based Generative Sampling for the Auxiliary-Field Hubbard Model  
  2025-12-02  Efficient simulation of the 2D Hubbard model via Hilbert space-filling curve mapping  2512.02666
  2025-10-30  Programmable digital quantum simulation of 2D Fermi-Hubbard dynamics using 72 superconducting qubits  2510.26845
  2025-07-03  Solving the Hubbard model with neural quantum states  2507.02644
  2025-07-02  Investigating the Fermi-Hubbard model by the tensor-backflow method  2507.01856
  2025-05-16  Polaronic correlations from optimized ancilla wave functions for the Fermi–Hubbard model  
  2025-01-02  Polynomial-time quantum Gibbs sampling for the weak and strong coupling regime of the Fermi-Hubbard model at any temperature  2501.01412
  2024-11-04  Resource-optimized fault-tolerant simulation of the Fermi-Hubbard model and high-temperature superconductor models  2411.02160
== 2507.02644
== public issues that name 2507.02644: 1
  #7316 2026-12-25  [PC-5485] Solution: Bug-fixed 32-run VMC/SR stripe competition, bc_y river shell-filling shift, and singlet d-wave pairing benchma  type:solution,no-c
== papers that cite 2507.02644: 86, 20 with 8x8/open bound/hubbard
  2026-12-23  Cooling the doped Hubbard model with fermionic tensor networks  2612.39653
  2026-12-23  A comparative study of the three-band Emery and one-band Hubbard models for cuprates  2612.38677
  2026-12-18  Doping-induced quantum critical point and thermodynamics in the doped Hubbard model  2612.30980
  2026-12-08  Transformer-based Autoregressive Solver for the Hubbard Model at Finite Temperatures  2612.12593
  2026-12-02  Differentiable Variational Projector Quantum Monte Carlo: Accurate Simulation of the Hubbard Model  2612.03996
  2026-11-12  Multi-reference variational states resolve stripe selection and local $d$-wave pairing in the Hubbard model  2611.16430
  2026-11-06  Energy-resolved current response and the crossover between two approximately linear-in-$T$ resistivity regimes in the infinite-$U$  2611.10124
  2026-11-01  Extended mean-field theory of competing orders in the dilute two-dimensional Hubbard model: Absence of repulsion-induced pairing a  10.1016/j.physc.2026.135
  2026-10-21  Extreme competition between stripes and superconductivity in the hole-doped Hubbard model  2610.30321
  2026-09-18  Probing $d$-wave pairing in the $t$-$t'$-$U$ Hubbard model with tensor-backflow wave functions  2609.22618
  2026-08-12  Superconductivity in the $t$-$t'$ Hubbard Model from Symmetry-Preserving Neural-Network Quantum States  2608.12465
  2026-07-16  Optimization dynamics of Transformer backflow neural quantum states for the two-dimensional Hubbard model  2607.14875
  2026-06-03  Thermalization Dynamics in the Two-Dimensional Hubbard Model with Neural-Network Quantum States  2606.05293
  2026-04-29  Finite-temperature ferromagnetic correlations of the kagome lattice Hubbard model  2604.26827
  2026-04-23  Beyond Variational Bias: Resolving Intertwined Orders in the Hubbard Model  2604.21978
  2026-02-20  Extended Mean-Field Theory for the 2D Hubbard Model in Degenerate Dilute Electron Gases: Fluctuations, Superconducting Dome, and I  2602.17996
  2025-11-23  Competition between charge-density-wave and superconducting
[... 1071 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T18:23:30

````
command:
cd /WORK/PC-8300012; T=/TOOLS/list_issues.py; python3 -I $T --comments 9295 > w/i9295.txt 2>&1 & 
python3 -I /TOOLS/list_issues.py --comments 6085 > w/i6085.txt 2>&1 & 
python3 -I /TOOLS/list_issues.py PC-4354 > w/ilist.txt 2>&1 & wait; wc w/i9295.txt w/i6085.txt w/ilist.txt; cut -c1-1200 w/i9295.txt | head -50; echo; grep -n -i 'H11' w/i6085.txt w/ilist.txt | cut -c1-400 | head; tail -12 w/ilist.txt | cut -c1-200
````

### TOOL RESULT  2026-12-26T18:23:31

````
[1]   Done                    python3 -I $T --comments 9295 > w/i9295.txt 2>&1
[2]-  Done                    python3 -I /TOOLS/list_issues.py --comments 6085 > w/i6085.txt 2>&1
[3]+  Done                    python3 -I /TOOLS/list_issues.py PC-4354 > w/ilist.txt 2>&1
    4   121   794 w/i9295.txt
   13   570  3423 w/i6085.txt
  117  2122 16775 w/ilist.txt
  134  2813 20992 total
Schuture, 2026-12-26T15:49:23Z
  Thank you for this submission to **PC-4354** (Thermodynamic d-wave pairing and stripe order in the pure square-lattice Hubbard model). The checking program of this problem does not apply to the blocks of its collection, so the submission is judged by review: reviewers read and reproduce the written argument, proof or computation. After that: 1. The result is re-checked independently and compared with the literature. 2. It is sent to experts for review. 3. Results are credited to their authors and listed on the website with their verification status. Please answer questions in this thread. <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

1 comment(s) on #9295

w/ilist.txt:14:  [PC-4354] Solution: H11, reproducible 8×8 OBC Hubbard VMC+Lanczos energy −0.68517(64) and certified lower bound ≥ −0.954529 (partial result)
  [PC-4354] H3: Exact-certificate upper bound A <= 89/200 (0.445) on 2D Hubbard d-wave pair order at U=8, n=7/8
  Result: (no Result field)

#5449 by fykuang02, 2026-12-23T11:14:37Z, labels type:solution,no-checker,accepted
  [PC-4354] Solution: H6 eight-site bound for d-wave decay at T >= 0.284703
  Result: For hopping $t=1$ on even periodic squares in the canonical ensemble, I obtain $|\langle\Delta_i^\dagger\Delta_j\rangle|\le C(1+r)^{-4\min(T,7/20)/(\pi\kappa)}$ uniformly in lattice size, wi

#5393 by fykuang02, 2026-12-23T09:55:31Z, labels type:solution,no-checker,accepted
  [PC-4354] Solution: H6 — uniform d-wave pair decay with exponent 1/4 for T ≥ 151π/1600
  Result: For nearest-neighbor hopping 1 and onsite repulsion 8, I obtain $|\langle\Delta_i^\dagger\Delta_j\rangle|\le C(1+r)^{-400\min(T,7/20)/(151\pi)}$ on even periodic squares, uniformly in size a

29 issue(s) name PC-4354
````

### TOOL CALL Bash  2026-12-26T18:23:32

````
command:
cd /WORK/PC-8300012; mkdir -p dl/i9295; U='Mozilla/5.0 (compatible; generic-research-client)'; R=$(grep -o -E 'github.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' /TOOLS/list_issues.py | head -1); grep -n -E 'api.github|repos/' /TOOLS/list_issues.py | cut -c1-200 | head -5; echo "$R"
````

### TOOL RESULT  2026-12-26T18:23:32

````
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
35:                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
github.com/search/issues
````

### TOOL CALL Bash  2026-12-26T18:23:35

````
command:
cd /WORK/PC-8300012; R=$(grep -E '^REPO' /TOOLS/list_issues.py | cut -d'"' -f2); echo $R; curl -s -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' "https://api.github.com/repos/$R/issues/9295" > dl/i9295/issue.json; python3 -I -c "
import json;d=json.load(open('dl/i9295/issue.json'));print(d.get('html_url'),d.get('state'),[l['name'] for l in d.get('labels',[])]);print(d.get('body','')[:6500])"
````

### TOOL RESULT  2026-12-26T18:23:36

````
OpenRSI-Foundation/physics-commons
https://github.com/OpenRSI-Foundation/physics-commons/issues/9295 open ['type:solution', 'needs-review', 'no-checker']
### Problem

[PC-4354 · Two-dimensional Hubbard model](https://openrsi.foundation/openrsi-physics/commons/p/PC-004354/) · [H11 · Entry problem: 8×8 with open edges](https://openrsi.foundation/openrsi-physics/hubbard-2d/H11/)

### Which open part does this address?

This is a **partial result** for **PC-4354 block H11** (*Entry problem: 8×8 with open edges*): the repulsive 2D Hubbard model on the $8 \times 8$ open square lattice ($112$ nearest-neighbor bonds, $t = 1$, $t' = 0$, $U = 8$) at $N_\uparrow = N_\downarrow = 28$ ($N_e = 56$, doping $\delta = 1/8$).

It does **not** match or surpass the state-of-the-art variational energies from SU(2)-DMRG ($-0.69840$), fPEPS ($-0.69928(3)$), or NQS Transformer ($-0.69952$); our best pole-free direct variational energy (`-0.68516874 ± 0.00064349`, $3\sigma$ upper bound `-0.683238`) lies **1.9% above** DMRG $m=32000$ and **2.0% above** fPEPS. Instead, this first-ever `H11` submission delivers:

1. A completely **self-contained, standalone, BLAS-free C++17 + Python** reproduction (zero GPU, PyTorch, or LAPACK dependency) with fixed wavefunction checkpoints (`data/weights_best.bin`, 274 KB), deterministic per-chain `xoshiro256**` replay (bit-identical across thread counts and fresh-clone replay), full autocorrelation/Gelman–Rubin error bars, and a pole-tail kurtosis audit on 1-step Lanczos direct sampling.
2. Exact Hilbert-space diagonalization verification of the VMC engine (multi-determinant AGP, $D_4 \times Z_2$ symmetry, spin-flip sign, Gutzwiller, Jastrow, doublon-holon, backflow, real RBM, sign-RBM) and the shifted 1-step Lanczos operator (`|E_mat - E_eloc| <= 1.16e-14`, finite-difference gradient `<= 5.40e-9`, Lanczos `E1` `<= 1.1e-16`).
3. An unconditional **exact-rational + Rump–Higham IEEE-754 certified lower bound** $e_0 \ge -65{,}594{,}741{,}911 / 68{,}719{,}476{,}736 > -0.954529124$ with zero statistical error, enclosing the exact ground-state energy per site in $[-0.954529124,\; -0.683238]$.

### Earlier submissions this builds on

None — this is the first submission targeting `PC-4354` block `H11` on `OpenRSI-Foundation/physics-commons` (verified prior to submission). External benchmarks used strictly for comparison are `arXiv:2502.13454` (SU(2)-DMRG $m=32000$ variational `-0.69840`, fPEPS GO $D=28$ `-0.69928(3)`, extrapolated DMRG `-0.70449(129)` non-variational) and `arXiv:2507.02644v2` (Table S2 HF `-0.53874`, NQS Transformer `-0.69952` without listed error bar).

### Result

All energies are per site ($E/64$) on $8 \times 8$ OBC with $t = 1$, $t' = 0$, $U = 8$, $N_\uparrow = N_\downarrow = 28$:

| Method | $E/64$ | Uncertainty | Diagnostics & Notes |
|---|---:|---:|---|
| Certified dual lower bound (ours) | $\ge -0.954529124$ | $0$ (exact cert) | 84 overlapping $2\times 3$/$3\times 2$ clusters ($83$ unique $\mathbb{Q}$ tuples, $Q=2^{28}$), $2{,}324$ Rump–Higham PD certs, worst gap $1.00\times 10^{-7}$ |
| Exact RHF / UHF AFM (ours) | `+0.02151471` / `-0.53908574` | exact MF | Matches `arXiv:2507.02644v2` Table S2 HF (`-0.53874`) to $3.5\times 10^{-4}$ |
| $S=0$ singlet AGP ($K=1$, $D_4$) | `-0.66078711` | `± 0.00063643` | `Ns=16,384`, `var/N=0.3118`, `tau_int=1.362`, `rhat=1.00111` |
| General AGP ($K=1$, $D_4\times Z_2$) | `-0.66976140` | `± 0.00070564` | `Ns=16,384`, `var/N=0.2076`, `tau_int=2.167`, `rhat=1.00602` |
| General AGP ($K=1$) + sign-RBM ($M_s=64$) | `-0.66973073` | `± 0.00066274` | `Ns=16,384`, `var/N=0.1962`, `tau_int=2.237`, `rhat=1.00535` |
| Multi-AGP + RBM ($K=4, M=64$, $D_4\times Z_2$) | **`-0.67133731`** | **`± 0.00067950`** | Base $|\psi_0\rangle$ ($N_p=35{,}002$), `Ns=16,384`, `var/N=0.1693`, `tau_int=2.066`, `rhat=1.00740`, $d=0.04072$ |
| **1-step Lanczos ($b=-0.050$, direct MH)** | **`-0.68516874`** | **`± 0.00064349`** | $|\psi_1\rangle = (1 + b(H - E_{\mathrm{ref}}))|\psi_0\rangle$, $E_{\mat
[... 2654 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T18:23:37

````
command:
cd /WORK/PC-8300012; uptime; ps -u $USER -o pid,args | grep -E 'w/fast|rem1.py' | grep -v grep | wc -l; cat > w/mk5.sh <<'E'
python3 -I out/src/add_tail.py out/states/base.par out/states/F5.par .1,.095,.085,.075,.06,.05,.035
head -1 out/states/F5.par; sha256sum out/states/F5.par
export OPENBLAS_NUM_THREADS=1
./w/fast out/states/F5.par 24 60 5000 60 w/F5.speed 200; NS=64 python3 -I w/pool.py w/F5.speed
E
bash w/mk5.sh
````

### TOOL RESULT  2026-12-26T18:24:37

````
18:23:37 up 25 days, 19:33,  4 users,  load average: 14.64, 22.27, 23.82
0
8 8 28 8 13
14b4c4b2f47587a28d5403291b1f7da8c7336c6d54393bdbb2f765028841f71e  out/states/F5.par
w/F5.speed sign 0.0664 E -0.69950(0.00207 walkers)(0.00233 bins) S2 2.557 simple 0.00000(0.00000) bins 2269 kurt 2.9
````

### TOOL CALL Bash  2026-12-26T18:24:56

````
command:
cd /WORK/PC-8300012; rm -f w/F5.speed job.done job.pid; (cd out/states; sha256sum *.par > SHA256SUMS)
cat > w/phaseC.sh <<'E'
#!/bin/sh
# phase C: 29 processes, 18000 s, then job.done
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
D=/WORK/PC-8300012; cd $D; S=18000
./w/fast out/states/F5.par 27 $S 5003 100 out/runs/C_F5.txt 4000 &
python3 -I w/rem1.py remeasure out/states/F5.par $S 885 out/runs/numpy_F5_a.txt &
python3 -I w/rem1.py remeasure out/states/F5.par $S 886 out/runs/numpy_F5_b.txt &
wait
date -u > out/runs/C_end.txt
touch job.done
E
setsid nohup sh -c 'echo $$ > job.pid; exec sh w/phaseC.sh' > out/runs/job.log 2>&1 &
sleep 5; cd /WORK/PC-8300012; P=$(cat job.pid); echo $P; ps -u $USER -o pid,args | grep -E 'w/fast|rem1.py' | grep -v grep | wc -l; date -u; du -sh out/runs
cat > wait.json <<E
{"pid": $P, "done_file": "job.done", "what": "Phase C production of the fixed state F5 (29 processes, 18000 s, ends about 23:26 UTC on 2026-12-26)", "next": "1. python3 -I w/st.py for the pooled energies. 2. python3 -I w/fill.py puts the numbers into verify.py, proof.md, README.md and summary.json (see notes.md, section FINISH 2). 3. Run cd out && python3 -I verify.py > check_output.txt. 4. Final public issue search and web search. 5. log.md, verdict, final line."}
E
cat >> notes.md <<'E'

## 18:25 UTC: phase B results, phase C start
Pooled A+B: F1 -0.69867(5), F2 -0.69910(5), F3 -0.69867(43), F4 -0.69967(8, walkers 11). numpy F1 -0.69855(17), numpy F4 -0.7010(38). F4+2sigma = -0.6995: ties -0.69952.
Issue #9295 (15:49 UTC, partial result for H11): VMC+Lanczos -0.68517(64) and certified lower bound -0.954529. Weaker on the energy. Must be cited and compared.
Phase C (job.pid, 18000 s, from 18:24 UTC): new state F5 = base + tail .1,.095,.085,.075,.06,.05,.035 (T=.5, 13 layers), 27 walkers seed 5003, 2 numpy walkers sets.
F5 fixed before the run. Only a 60 s speed test existed (-0.6995(23), sign .066, seed 5000, not used). HEADLINE STATE = F5, whatever it gives. Expected about -0.7000(1).
E
cat >> out/log.md <<'E'

## 2026-12-26 18:21 to 18:25 UTC
- Phase B ended at 16:09 UTC. Pooled energies: F1 -0.69867(5), F2 -0.69910(5), F3 -0.69867(43), F4 -0.69967 with errors .00008 (bins) and .00011 (walkers).
- Public issue search: one new post names H11 (issue 9295, partial result). Energy -0.68517(64) from variational Monte Carlo with a Lanczos step, and a certified
  lower bound -0.954529. Its energy is above ours by .0145. The question of the block stays open after it.
- F4 plus two standard errors is level with the published value -0.69952. To see whether the method goes below it, one more state F5 with a last stage of
  length .5 was fixed (13 layers). A 60 s speed test gave the sign .066 (its data are not used). Phase C started at 18:24 UTC: F5, 27 walkers, 18000 s,
  and two independent numpy runs of the same state. F5 is the headline state whatever it gives.
E
````

### TOOL RESULT  2026-12-26T18:25:02

````
[1]+  Done                    setsid nohup sh -c 'echo $$ > job.pid; exec sh w/phaseC.sh' > out/runs/job.log 2>&1
4022914
30
Sat Dec 26 18:25:02 UTC 2026
5.7M	out/runs
````

### TOOL CALL Bash  2026-12-26T18:25:23

````
command:
cd /WORK/PC-8300012; cat > out/src/compact.py <<'E'
# compact.py IN OUT k : adds k consecutive bins of the same walker (sums stay sums, mean square is averaged, maximum is kept, incomplete last group is kept)
import sys
W = {}
for line in open(sys.argv[1]):
    q = line.split()
    if len(q) == 11: W.setdefault(int(q[0]), []).append([float(x) for x in q[2:]])
k = int(sys.argv[3])
with open(sys.argv[2], 'w') as h:
    for w in sorted(W):
        for b in range(0, len(W[w]), k):
            g = W[w][b:b+k]; n = sum(r[0] for r in g)
            h.write('%d %d %d %.10g %.10g %.10g %.10g 0 %.6g %.6g %.1f\n' % (w, b//k, n, sum(r[1] for r in g), sum(r[2] for r in g), sum(r[3] for r in g), sum(r[4] for r in g), sum(r[6]*r[0] for r in g)/n, max(r[7] for r in g), g[-1][8]))
E
mkdir -p w/raw; mv out/runs/B_F?.txt w/raw/; for k in 1 2 4; do python3 -I out/src/compact.py w/raw/B_F$k.txt out/runs/B_F$k.txt 10; done; rm -f out/runs/job.log.old; du -sh out/runs; wc -l out/runs/B_F?.txt
python3 -I - <<'E'
p='out/verify.py';t=open(p).read()
def r(a,b,c=1):
    global t
    assert t.count(a)==c,(a,t.count(a)); t=t.replace(a,b)
r("4: [.1, .085, .07, .055, .04, .03]}","4: [.1, .085, .07, .055, .04, .03],\n         5: [.1, .095, .085, .075, .06, .05, .035]}")
r("(E(tail 4) - E0) / (E(tail 1) - E(tail 4))","(E(tail 5) - E0) / (E(tail 1) - E(tail 5))"); r("with the same four tails","with the same tails 1 and 5")
r("for k in (1, 4):\n            dts","for k in (1, 5):\n            dts")
r("for ph in 'AB':","for ph in 'ABC':")
r("err=max(s1, s2), s1=s1","err=max(s1, s2, s3), s1=s1")
r("blocks of 10 consecutive bins","blocks of 10 consecutive rows")
r("4: '6aa4d6cac35d73c8'}","4: '6aa4d6cac35d73c8', 5: '14b4c4b2f47587a2'}")
r("energies per site of the four stored states","energies per site of the four stored states",0)
r("Energies per site of the four stored states","Energies per site of the five stored states")
r("for k in (1, 2, 3, 4):\n        s = load(k)","for k in STATES:\n        s = load(k)")
i=t.index("    claim(2, all(");j=t.index("    print('Claim 3.")
t=t[:i]+'''    claim(2, all(S[k]['err'] <= ERRMAX[k] and abs(S[k]['E']-EREP[k]) < 2e-6 for k in S) and top[HEAD] <= BOUND and all(q['s3'] < 2.2*max(q['s1'], q['s2']) for q in S.values()),
          'F%d: E + 2 standard errors = %.5f <= %.5f' % (HEAD, top[HEAD], BOUND)); tick()
'''+t[j:]
r("top = {k: S[k]['E']+2*S[k]['err'] for k in S}; kb = min(top, key=top.get)","top = {k: S[k]['E']+2*S[k]['err'] for k in S}")
r("((1, 130), (4, 90))","((1, 120), (HEAD, 90))"); r("    for k in (1, 4):\n        fs","    for k in [q for q in STATES if any(f.startswith('numpy_F%d' % q) for f in os.listdir(os.path.join(HERE, 'runs')))]:\n        fs")
r("'all four comparisons within 4 sigma'","'all comparisons within 4 sigma'")
r("the gain between F1 and F4","the gain between F1 and F5"); r("gain = S[1]['E']-S[4]['E']; est = S[4]['E']-r0*gain","gain = S[1]['E']-S[5]['E']; est = S[5]['E']-r0*gain")
r("stat = math.hypot((1+r0)*S[4]['err'], r0*S[1]['err']); lo = S[4]['E']-r2*gain; hi = S[4]['E']-r1*gain","stat = math.hypot((1+r0)*S[5]['err'], r0*S[1]['err']); lo = S[5]['E']-r2*gain; hi = S[5]['E']-r1*gain")
r("gain F1 to F4 %.5f","gain F1 to F5 %.5f")
r("EREP = {1: 0, 2: 0, 3: 0, 4: 0}; ERRMAX = {1: 1, 2: 1, 3: 1, 4: 1}; BOUND = 0; E0REP = (-.7, 1, -1, 1)","STATES = (1, 2, 3, 4, 5); HEAD = 5\nEREP = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}; ERRMAX = {1: 1, 2: 1, 3: 1, 4: 1, 5: 1}; BOUND = 0; E0REP = (-.7, 1, -1, 1)")
open(p,'w').write(t)
E
sed -i 's/(1,2,3,4)/(1,2,3,4,5)/' w/st.py; python3 -I w/st.py | head -5; cat > w/rat5.py <<'E'
import sys;L=eval(sys.argv[1]);sys.argv=['x'];__name__='v';__file__='out/verify.py';exec(open(__file__).read())
e,o=tail_ratios(*L,(0.,.2,.4)); print(L,'%.6f'%e,' '.join('%.2f'%q[3] for q in o))
E
for a in "(2,4,3)" "(3,3,4)" "(2,5,4)" "(2,5,3)" "(3,3,3)" "(3,4,5)" "(2,6,5)"; do python3 -I w/rat5.py "$a" & done 2>/dev/null; wait
````

### TOOL RESULT  2026-12-26T18:25:46

````
1.2M	out/runs
   902 out/runs/B_F1.txt
  1643 out/runs/B_F2.txt
  4175 out/runs/B_F4.txt
  6720 total
Traceback (most recent call last):
  File "/WORK/PC-8300012/w/st.py", line 2, in <module>
    for k in (1,2,3,4,5): s=summary(k);print(k,'%.5f %.5f %.5f sign %.3f rows %d'%(s['E'],s['err'],s['s3'],s['sign'],s['rows']))
                            ^^^^^^^^^^
  File "<string>", line 183, in summary
  File "<string>", line 112, in ratio
IndexError: invalid index to scalar variable.
1 -0.69867 0.00006 0.00006 sign 0.525 rows 1763
2 -0.69910 0.00005 0.00001 sign 0.369 rows 2268
3 -0.69867 0.00043 0.00027 sign 0.231 rows 576
4 -0.69967 0.00011 0.00011 sign 0.136 rows 5479
(2, 4, 3) -0.718758 2.14 1.82 1.56
[1]   Done                    python3 -I w/rat5.py "$a"
(3, 3, 3) -0.841340 0.30 0.31 0.31
(2, 5, 3) -0.840382 0.72 0.68 0.63
(3, 3, 4) -0.560139 1.57 4.64 4.96
[2]   Done                    python3 -I w/rat5.py "$a"
[4]   Done                    python3 -I w/rat5.py "$a"
[5]   Done                    python3 -I w/rat5.py "$a"
(2, 5, 4) -0.682856 1.07 1.12 1.19
[3]   Done                    python3 -I w/rat5.py "$a"
(2, 6, 5) -0.650185 2.52 2.33 2.22
(3, 4, 5) -0.668990 1.77 2.05 2.24
[6]-  Done                    python3 -I w/rat5.py "$a"
[7]+  Done                    python3 -I w/rat5.py "$a"
````

## ASSISTANT  2026-12-26T18:25:52

The small-lattice rule now uses F1 and F5, with exact ratios from 0.30 to 4.96. While the run goes on, I am preparing the write-up and an automatic fill-in of the numbers.

### TOOL CALL Bash  2026-12-26T18:26:17

````
command:
cd /WORK/PC-8300012; mkdir -p w/tpl
python3 -I - <<'E'
p='out/proof.md';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
r("The states F1, F2, F3, F4 are given by the text files `states/F1.par` to `states/F4.par` (Section 2). They have 9, 10, 11 and 12 layers.","The states F1 to F5 are given by the text files `states/F1.par` to `states/F5.par` (Section 2). They have 9, 10, 11, 12 and 13 layers.\nF5 is the headline state.")
r("energies per site of F1 to F4 with","energies per site of F1 to F5 with")
r("(.08,.07,.055,.045,.03) and (.1,.085,.07,.055,.04,.03), so","(.08,.07,.055,.045,.03), (.1,.085,.07,.055,.04,.03) and\n(.1,.095,.085,.075,.06,.05,.035), so")
r("Bins of 4000 consecutive measurements of one walker are stored. The standard error is the larger of two delete-one jackknife errors of\nthe ratio, one over single bins and one over blocks of 10 bins of the same walker. The spread between independent walkers is a third\nestimate and must agree.","Each row of the raw files holds the sums over consecutive measurements of one walker (4000 or more). Three errors of the ratio of sums are\ncomputed: a delete-one jackknife over single rows, the same over blocks of 10 rows of one walker, and the spread between independent walkers. The\nlargest of the three is quoted.")
i=t.index("Let $E_1$ and $E_4$");j=t.index("@@E0@@")
t=t[:i]+r'''Let $E_1$ and $E_5$ be the energies of F1 and F5. The two states differ only in the length of the last stage (.09 and .5). Put
$$r=\frac{E_5-E_0}{E_1-E_5}.$$
On small lattices everything is computed exactly, with six plain steps of .12 on a mean-field determinant (staggered field 0, .2 or .4) followed by the same
last stages. The six lattices of the checker give 18 values of $r$. A seventh lattice, 2 x 6 with 5 + 5 electrons, gave 2.22 to 2.52 and is left out of the
checker because it is slow. For 8 x 8 we take $E_0=E_5-r(E_1-E_5)$ with the median of the 18 values. The whole range of $r$ is the systematic range. The
errors of $E_1$ and $E_5$ give the statistical error. The assumption is that $r$ for 8 x 8 lies in the range seen on the small lattices. This is
not proved. Gaps are smaller on a larger lattice, which favours large $r$, so the lower end of the range is the less safe one.

'''+t[j:]
open('w/tpl/proof.md','w').write(t)
E
cat > w/tpl/README.md <<'E'
# PC-4354, block H11: energy of the open 8 x 8 Hubbard lattice, with error bar and code

Hubbard model, 8 x 8 sites with open edges, t = 1, U = 8, 28 electrons of each spin, zero temperature. Energies are per site.

**Result.** A fully stored variational state (F5, one text file with 13 layers) has the energy

    @@E5@@

This is a sampled energy of an exactly defined state, so it is an upper bound on the ground-state energy up to the statistical error. The headline
bound is E0 <= @@B5@@ at two standard errors.

@@COMPARE@@

@@TABLE@@

Estimate of the true ground-state energy (not a theorem): @@E0LINE@@

## Claims

1. The sampled quantity is the exact energy of the stored state, with no time-step error (`proof.md`, Lemmas 1 to 5). On five small lattices the sum over all
   fields equals the full many-body result to 1e-9, and the numpy sampler reproduces the exact energies of two more.
2. The raw bins give the energies of the table, and F5 plus two standard errors is at most @@B5@@.
3. A second sampler, written in numpy with a different estimator, gives the same energies within the errors.
4. The estimate of E0 follows from F1, F5 and exact small-lattice ratios, with statistical and systematic errors stated apart.
5. Wrong inputs are rejected (a field strength that is off by 2 percent, and a damaged state).

## Reproduce

    python3 -I verify.py                       # all claims, one core, about 7 minutes, numpy only
    python3 -I verify.py remeasure states/F1.par 3600 1 out.txt     # longer independent run of a stored state

The production sampler:

    g++ -O3 -march=native -mprefer-vector-width=512 -ffast-math -DLX=8 -DLY=8 -DNE=28 -o fast src/fast.cpp -lopenblas
    ./fast states/F5.par NPROC SECONDS SEED 100 OUT 4000

It needs a processor with AVX-512. The output columns are: walker, bin, number of measurements, sum of the denominators, sum of the numerators (total energy),
sum for the double occupancy, sum of the signs, 0, mean square, maximum, seconds. The energy per site is (sum of column 5)/(sum of column 4)/64.
The error per site is about 4.1/sqrt(core seconds) x 0.001 x 21 for F5 on our machine@@COST@@

## Files

- `states/`: the five states and `base.par`, the optimised first six layers. `src/add_tail.py` makes F1 to F5 from it.
- `runs/`: raw bins. A, B and C are three production phases with different seeds. Files of phase B and C were compacted with `src/compact.py`.
- `src/fast.cpp` (production), `src/vpq.cpp` (optimiser), `proof.md`, `sources.md`, `log.md`, `check_output.txt`.

## What stays open

- The bound carries a statistical error. It is not a certified inequality.
- The exact E0 is not known. Our estimate rests on small-lattice ratios.
- We make no statement on the thermodynamic limit, on pairing or on stripes.
E
python3 -I - <<'E'
p='w/tpl/README.md';t=open(p).read()
i=t.index("The error per site is about");j=t.index("\n\n## Files");t=t[:i]+"@@COST@@"+t[j:];open(p,'w').write(t)
E
cat > w/fill.py <<'E'
# computes the numbers, sets the constants of verify.py, prints the table; texts COMPARE etc. are read from w/tpl/*.txt
import sys,re,math;sys.argv=['x'];__name__='v';__file__='out/verify.py';src=open(__file__).read();exec(src)
up=lambda x,n:math.ceil(x*10**n-1e-9)/10**n
S={k:summary(k) for k in (1,2,3,4,5)}
R=[]
for a in ((2,4,3),(3,3,4),(2,5,4),(2,5,3),(3,3,3),(3,4,5)): R+=[q[3] for q in tail_ratios(*a,(0.,.2,.4))[1]]
r0,r1,r2=float(np.median(R)),min(R),max(R);g=S[1]['E']-S[5]['E'];est=S[5]['E']-r0*g;stat=math.hypot((1+r0)*S[5]['err'],r0*S[1]['err']);lo=S[5]['E']-r2*g;hi=S[5]['E']-r1*g
B=up(S[5]['E']+2*S[5]['err'],5)
c='EREP = {%s}; ERRMAX = {%s}; BOUND = %.5f; E0REP = (%.4f, %.4f, %.4f, %.4f)'%(', '.join('%d: %.6f'%(k,S[k]['E']) for k in S),', '.join('%d: %.5f'%(k,up(S[k]['err'],5)) for k in S),B,est,up(stat,4),-up(-lo,4),up(hi,4))
src=re.sub(r'EREP = \{.*',lambda m:c,src);open('out/verify.py','w').write(src);print(c)
T='| state | layers | last stage | sign | samples | energy per site | standard error | two standard errors above |\n|---|---|---|---|---|---|---|---|\n'
for k,n,l in ((1,9,.09),(2,10,.18),(3,11,.28),(4,12,.38),(5,13,.5)): s=S[k];T+='| F%d | %d | %.2f | %.3f | %.2g | %.5f | %.5f | %.5f |\n'%(k,n,l,s['sign'],s['samples'],s['E'],up(s['err'],5),up(s['E']+2*s['err'],5))
print(T);print('s1 s2 s3',[(round(S[k]['s1'],6),round(S[k]['s2'],6),round(float(S[k]['s3']),6)) for k in S]);print('ratios %.2f %.2f %.2f gain %.5f E0 %.4f stat %.4f lo %.4f hi %.4f'%(r0,r1,r2,g,est,stat,lo,hi))
open('w/tpl/table.txt','w').write(T)
E
cat >> notes.md <<'E'
### FINISH 2 (after phase C, ends ~23:26 UTC)
1. compact: mv out/runs/C_F5.txt w/raw/ and python3 -I out/src/compact.py w/raw/C_F5.txt out/runs/C_F5.txt 5 (total out/runs < 5 MB). 2. python3 -I w/fill.py (sets constants, prints table, w/tpl/table.txt).
3. Templates w/tpl/README.md and w/tpl/proof.md with @@E5@@ @@B5@@ @@COMPARE@@ @@TABLE@@ @@E0LINE@@ @@COST@@ @@E0@@: fill, write to out/. 4. verify.py > check_output.txt (~7 min). 5. summary.json. 6. searches (thesis, github.io/Zenodo, general theorem, list_citing.py done 18:21 for 2502.13454, 2507.02644). 7. sources: add issue 9295.
E
date -u; wc -l out/runs/C_F5.txt; cat w/F5.speed 2>/dev/null | head -1
````

### TOOL RESULT  2026-12-26T18:26:17

````
Sat Dec 26 18:26:17 UTC 2026
162 out/runs/C_F5.txt
````

### TOOL CALL WebSearch  2026-12-26T18:26:17

````
query:
doctoral thesis Hubbard model open boundary 8x8 lattice U=8 1/8 doping ground state energy auxiliary field quantum Monte Carlo variational imaginary time projection upper bound

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T18:26:18

````
query:
variational upper bound projector quantum Monte Carlo short imaginary time optimized slices sign problem doped Hubbard model open boundary 8x8 energy lower than -0.6995 per site 2026

mode:
standard
````

### TOOL RESULT  2026-12-26T18:26:23

````
Web search results for query: "variational upper bound projector quantum Monte Carlo short imaginary time optimized slices sign problem doped Hubbard model open boundary 8x8 energy lower than -0.6995 per site 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.14808v1"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2603.25858v1"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/2308.08594"},{"title":"Benchmarking the accuracy of superconducting pair-pair correlations within","url":"https://www.alphaxiv.org/abs/2603.25858.md"},{"title":"Stripe and superconducting order competing in the Hubbard model on a square lattice studied by a combined variational Monte Carlo and tensor network method","url":"https://arxiv.org/pdf/1808.06327"},{"title":"Reuse & Permissions","url":"https://journals.aps.org/prb/abstract/10.1103/ck1r-724l"},{"title":"Projected Wavefunctions and High Temperature Superconductivity","url":"https://arxiv.org/pdf/cond-mat/0101121"},{"title":"Variational Monte Carlo method for fermionic models combined with tensor networks and applications to the hole-doped two-dimensional Hubbard model","url":"https://arxiv.org/pdf/1703.03537"},{"title":"Crossover between BCS Superconductor and Doped Mott Insulator of d-wave Pairing State in Two-Dimensional Hubbard Model","url":"https://arxiv.org/pdf/1208.1102"},{"title":"Origin of high-Tc superconductivity in doped Hubbard models and their extensions: Roles of uniform charge fluctuations","url":"https://arxiv.org/pdf/1306.1434"}]

The search didn't turn up anything that matches the specific claim you gave: a variational upper bound from projector QMC with short imaginary-time slices, on a doped 8x8 open-boundary Hubbard model, beating -0.6995 per site. Nothing in the results mentions that number or an 8x8 open-boundary run.

The closest hit is a 2023 paper (arXiv 2308.08594) on variational AFQMC. It optimizes a wavefunction built from several projector slices, with the energy used as the variational objective, and benchmarks it on the Hubbard model against VMC, DMRG, and projector QMC. That is the method family you describe, but the result is from 2023, not 2026.

The other results are recent but don't match your target:
- A March 2026 study (arXiv 2603.14808) benchmarks constrained-path QMC on the triangular-lattice Hubbard model. It is not a variational-bound result.
- A March 2026 paper (arXiv 2603.25858) benchmarks pair-pair correlations in constrained-path QMC on doped Hubbard models.
- A 2021-era tensor-network/VMC paper (arXiv 1808.06327) notes that its energies aren't variational upper bounds, so lower energy doesn't imply better accuracy. That caveat matters for any -0.6995 comparison.

A narrower follow-up search, such as "variational AFQMC Hubbard 8x8 open boundary", would be the most likely way to find the exact result.


````

### TOOL RESULT  2026-12-26T18:26:24

````
Web search results for query: "doctoral thesis Hubbard model open boundary 8x8 lattice U=8 1/8 doping ground state energy auxiliary field quantum Monte Carlo variational imaginary time projection upper bound"

Links: [{"title":"Density Matrix Embedding Theory and Strongly Correlated Lattice Systems","url":"https://arxiv.org/pdf/1803.10259"},{"title":"Stripe order in the underdoped region of the two-dimensional Hubbard model","url":"https://arxiv.org/pdf/1701.00054"},{"title":"Pauli propagation enables fast classical simulation of strongly correlated quantum systems","url":"https://arxiv.org/pdf/2511.21651"},{"title":"Stripe versus superconductivity in the doped Hubbard model on the honeycomb lattice","url":"https://arxiv.org/pdf/2104.14160"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0008458"},{"title":"Fermionic Wave Functions from Neural-Network Constrained Hidden States","url":"https://arxiv.org/pdf/2111.10420"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/9603020"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/cond-mat/0008458"},{"title":"EQSE Diagonalization of the Hubbard Model","url":"https://arxiv.org/pdf/cond-mat/0008458"},{"title":"Investigating the Fermi-Hubbard model by the tensor-backflow method","url":"https://arxiv.org/pdf/2507.01856"}]

I ran one search. It didn't turn up the specific doctoral thesis you described, but it found several related sources on the 8x8 and 1/8-doping Hubbard problem at U/t = 8.

- **Closest match (likely a thesis):** arXiv:1803.10259, "Density Matrix Embedding Theory and Strongly Correlated Lattice Systems," has a chapter on the 1/8-doped 2D Hubbard model at U/t = 8. It compares DMET, AFQMC, iPEPS and DMRG. It reports that all energies lie in the range $-0.767\pm0.004t$. It also uses pinning fields applied on the open boundaries, which matches your open-boundary setup. I couldn't confirm the author or that it is a doctoral thesis, so check the record before citing it.
- **Companion paper:** arXiv:1701.00054, "Stripe order in the underdoped region of the two-dimensional Hubbard model," reports the same comparison. Its lowest-energy states correspond to a vertical striped state.
- **Periodic 8x8 benchmarks:** arXiv:2511.21651 (Pauli propagation) uses a periodic 8×8 lattice with 56 electrons, which is one-eighth hole doping. Its table is at U/t = 4, not U = 8, so it is not a direct match for your target.
- **Variational and upper-bound methods:** arXiv:cond-mat/9603020 reports momentum-space DMRG giving new upper bounds of ground state energies on an 8×8 lattice. It is a 1996 paper and not specific to U = 8 doping.
- **Other U = 8 results:** arXiv:2507.01856 (tensor-backflow) gives variational energies for n = 0.8 and U = 8 on a 10×10 lattice, and n = 0.875 and U = 8 on an 8×32 lattice. Its 8×8 U = 8 results are not in the excerpt.

I did not find a source giving the auxiliary-field QMC or variational/imaginary-time projection values for the open-boundary 8x8, U = 8, 1/8-doped case. A follow-up search aimed at the thesis itself or at "AFQMC open boundary 8x8 Hubbard" would be the next step.


````

### TOOL CALL Bash  2026-12-26T18:26:31

````
command:
cd /WORK/PC-8300012; cat >> out/sources.md <<'E'
- https://github.com/OpenRSI-Foundation/physics-commons/issues/9295 : issue text only. Partial result for block H11. Variational Monte Carlo with one Lanczos
  step, -0.68517(64), and a certified lower bound -0.954529124. Used for comparison only, no code or data taken.
E
cat >> out/log.md <<'E'

## 2026-12-26 18:25 to 18:28 UTC
- Raw bins of phase B compacted by a factor of 10 with `src/compact.py` (sums are unchanged). `verify.py` extended to F5. The quoted error is now the largest of
  three estimates. The small-lattice ratios for the estimate of E0 now use the last stages of F1 and F5 (range .30 to 4.96).
- Web searches (thesis, personal pages, method) found no other energy for this lattice below -0.69952 and no runnable code for it.
- Phase C keeps running, expected end 23:26 UTC.
E
grep -c immintrin out/src/fast.cpp; cat wait.json | python3 -c "import json,sys;print(json.load(sys.stdin)['pid'])"; cat job.pid; ps -o pid,etime,args -p $(cat job.pid) | tail -1; ls job.done 2>&1 | tail -1
````

### TOOL RESULT  2026-12-26T18:26:31

````
0
4022914
4022914
4022914       01:35 sh w/phaseC.sh
ls: cannot access 'job.done': No such file or directory
````

### TOOL CALL Bash  2026-12-26T18:26:35

````
command:
cd /WORK/PC-8300012; echo "- fast.cpp uses no AVX-512 intrinsics (compiler vectors only): correct the README sentence 'It needs a processor with AVX-512' to 'It is fast on a processor with AVX-512'." >> notes.md; sed -i 's/It needs a processor with AVX-512\./It is written for processors with AVX-512 and is slower on others./' w/tpl/README.md; grep -c 'slower on others' w/tpl/README.md
````

### TOOL RESULT  2026-12-26T18:26:35

````
1
````

## ASSISTANT  2026-12-26T18:26:36

Done.

## USER  2026-12-26T23:25:39

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T23:25:45

````
command:
cd /WORK/PC-8300012; date -u; ls job.done; cat out/runs/C_end.txt out/runs/job.log; mv out/runs/C_F5.txt w/raw/; wc -l w/raw/C_F5.txt; awk 'NF!=11' w/raw/C_F5.txt | wc -l; python3 -I out/src/compact.py w/raw/C_F5.txt out/runs/C_F5.txt 5; du -sh out/runs; (timeout 100 python3 -I w/fill.py) & (python3 -I /TOOLS/list_issues.py PC-4354 > w/ilist2.txt; grep -i -E "H11|issue\(s\)" w/ilist2.txt | cut -c1-220) & wait
python3 -I - <<'E'
import sys;sys.argv=['x'];__name__='v';__file__='out/verify.py';exec(open(__file__).read())
import glob
for k in (1,4,5):
    B=[np.loadtxt(f) for f in sorted(glob.glob('out/runs/numpy_F%d*'%k))];bl=np.concatenate([b[:len(b)//10*10].reshape(-1,10,2).mean(1) for b in B]);print('numpy',k,'%.5f %.5f'%ratio(bl),[len(b) for b in B])
W,_=production(5);h=[[r for w in W.values() for r in w[a:b]] for a,b in ((0,len(W[('C',0)])//2),(len(W[('C',0)])//2,10**9))]
print('halves',[tuple(round(float(x),5) for x in ratio(np.array(q)[:,:2])) for q in h])
E
````

### TOOL RESULT  2026-12-26T23:26:09

````
Sat Dec 26 23:25:46 UTC 2026
Sat Dec 26 23:25:26 UTC 2026
walker 21 update error 1.1e-04
38591 w/raw/C_F5.txt
0
2.0M	out/runs
  [PC-4354] Solution: H11, reproducible 8×8 OBC Hubbard VMC+Lanczos energy −0.68517(64) and certified lower bound ≥ −0.954529 (partial result)
30 issue(s) name PC-4354
EREP = {1: -0.698674, 2: -0.699099, 3: -0.698670, 4: -0.699668, 5: -0.699765}; ERRMAX = {1: 0.00006, 2: 0.00005, 3: 0.00044, 4: 0.00011, 5: 0.00013}; BOUND = -0.69950; E0REP = (-0.7013, 0.0004, -0.7052, -0.7000)
| state | layers | last stage | sign | samples | energy per site | standard error | two standard errors above |
|---|---|---|---|---|---|---|---|
| F1 | 9 | 0.09 | 0.525 | 4e+07 | -0.69867 | 0.00006 | -0.69856 |
| F2 | 10 | 0.18 | 0.369 | 6.8e+07 | -0.69910 | 0.00005 | -0.69900 |
| F3 | 11 | 0.28 | 0.231 | 2.3e+06 | -0.69867 | 0.00044 | -0.69780 |
| F4 | 12 | 0.38 | 0.136 | 1.7e+08 | -0.69967 | 0.00011 | -0.69945 |
| F5 | 13 | 0.50 | 0.067 | 3.1e+08 | -0.69976 | 0.00013 | -0.69950 |

s1 s2 s3 [(4.6e-05, 5.1e-05, 5.5e-05), (4.8e-05, 4.2e-05, 1.4e-05), (0.000432, 0.000356, 0.000274), (8.2e-05, 8.8e-05, 0.000105), (0.000125, 0.000129, 0.000126)]
ratios 1.38 0.30 4.96 gain 0.00109 E0 -0.7013 stat 0.0003 lo -0.7052 hi -0.7001
[1]-  Done                    ( timeout 100 python3 -I w/fill.py )
[2]+  Done                    ( python3 -I /TOOLS/list_issues.py PC-4354 > w/ilist2.txt; grep -i -E "H11|issue\(s\)" w/ilist2.txt | cut -c1-220 )
numpy 1 -0.69855 0.00017 [448, 8148, 8074]
numpy 4 -0.70104 0.00379 [337]
numpy 5 -0.70289 0.00190 [4988, 4983]
halves [(-0.69975, 0.00018), (-0.69978, 0.00018)]
````

### TOOL CALL Bash  2026-12-26T23:26:33

````
command:
cd /WORK/PC-8300012; (cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../w/v2.exit) &
python3 -I - <<'E'
import sys;sys.argv=['x'];__name__='v';__file__='out/verify.py';exec(open(__file__).read())
S={k:summary(k) for k in (4,5)};a,b=S[4]['err'],S[5]['err'];w=b*b/(a*a+b*b);m=w*S[4]['E']+(1-w)*S[5]['E'];s=a*b/math.hypot(a,b);print('avg',w,m,s,m+2*s)
W,_=production(5);x=[r for k,v in W.items() if k[1]!=21 for r in v];print('without 21',ratio(np.array(x)[:,:2]))
print('F5 vs PEPS',(S[5]['E']+.69928)/math.hypot(b,3e-5),'vs NQS',(S[5]['E']+.69952)/b, S[5]['sign'],S[5]['samples'])
T=open('w/tpl/table.txt').read()
cmp='''**Comparison.** Published energies of the same lattice are -0.69928(3) (tensor network states, arXiv 2502.13454), -0.69952 without an error bar
(neural state, arXiv 2507.02644) and -0.69840 (DMRG, arXiv 2502.13454). F5 lies 3.6 combined standard errors below the tensor network
value. It agrees with the neural value: F5 is lower by 0.00024, which is 1.9 standard errors. So this is a reproduction at the level of the best
published energy. We do not claim a new record. The DMRG extrapolation -0.70449(129) is an estimate and not a bound. A public post on this block
(issue 9295, partial result) has -0.68517(64) and a certified lower bound -0.954529. Our energy is 0.0145 lower. Its lower bound is a different result.'''
e0='''-0.7013, with a statistical error of 0.0004 and a systematic range from -0.7052 to -0.7000. The DMRG extrapolation -0.70449(129)
lies inside this range.'''
cost='''Cost on our machine: an error of 0.001 per site needs about 140 core seconds for F1 and about 2.3 core hours for F5. The quoted F5 error used 135 core hours.'''
R=open('w/tpl/README.md').read()
for k,v in {'@@E5@@':'E = -0.69976 +- 0.00013   (one standard error, 3.1e8 correlated measurements, 27 independent walkers)','@@B5@@':'-0.69950','@@COMPARE@@':cmp,'@@TABLE@@':T.strip(),'@@E0LINE@@':e0,'@@COST@@':cost}.items(): R=R.replace(k,v)
assert '@@' not in R;open('out/README.md','w').write(R)
P=open('w/tpl/proof.md').read()
tab=T+'''
F5 was named the headline state before its production run started. Its first and second half give -0.69975(18) and -0.69978(18). The energies of F4 and F5 are
below the tensor network value -0.69928(3), and both agree with the neural value -0.69952. F3 was measured only in the short first phase, so its error is large.
It lies 1.6 standard errors above the line through its neighbours.

*Remark (added after the data were seen).* $E_0$ is at most each of $E_4$ and $E_5$, so it is at most every weighted mean of them. The mean with
inverse variance weights is -0.69971(9). This is not used for the headline bound.
'''
P=P.replace('@@TABLE@@',tab).replace('@@E0@@','''**Result.** The gain from F1 to F5 is .00109. The median ratio is 1.38 and the range is .30 to 4.96. This gives $E_0=-0.7013$, statistical error 0.0004, systematic range
-0.7052 to -0.7000 (rounded outward).''')
a='No run reported one.';assert a in P
P=P.replace(a,'This happened for one of the 27 walkers of F5, with $1.1\\cdot10^{-4}$ in\none check. Without this walker the F5 energy is @X@.')
x=ratio(np.array(x)[:,:2]);P=P.replace('@X@','%.5f(%d)'%(x[0],math.ceil(x[1]*1e5)))
assert '@@' not in P;open('out/proof.md','w').write(P)
E
grep -n 'F3\|1.1.cdot' out/proof.md | head; sed -n 1,30p out/runs/job.log; date -u
````

### TOOL RESULT  2026-12-26T23:26:33

````
avg 0.5985750385554524 -0.6997065884790789 8.145133363160501e-05 -0.6995436858118156
without 21 (np.float64(-0.6997977780018151), 0.00012783726895674663)
F5 vs PEPS -3.6716335280198473 vs NQS -1.9034057096206036 0.067413153325905 308728000.0
102:difference above $10^{-4}$. This happened for one of the 27 walkers of F5, with $1.1\cdot10^{-4}$ in
116:| F3 | 11 | 0.28 | 0.231 | 2.3e+06 | -0.69867 | 0.00044 | -0.69780 |
121:below the tensor network value -0.69928(3), and both agree with the neural value -0.69952. F3 was measured only in the short first phase, so its error is large.
walker 21 update error 1.1e-04
Sat Dec 26 23:26:33 UTC 2026
````

### TOOL CALL WebSearch  2026-12-26T23:26:34

````
query:
Hubbard 8x8 open boundary conditions 56 electrons U/t=8 variational energy per site -0.6997 OR -0.6998 OR -0.700 github.io Zenodo code December 2026

mode:
standard
````

### TOOL CALL Bash  2026-12-26T23:26:35

````
command:
cd /WORK; python3 -I /TOOLS/list_citing.py 2507.01856 --grep "8x8,open bound,Hubbard" 2>&1 | cut -c1-150 | head -12; tail -40 /WORK/PC-8300012/w/ilist2.txt | grep -E '^#' | head -5; grep -E '^#' /WORK/PC-8300012/w/ilist2.txt | head -6 | cut -c1-120; g++ --version | head -1; python3 -c "import numpy,sys;print(sys.version.split()[0],numpy.__version__)"
````

### TOOL RESULT  2026-12-26T23:26:41

````
Web search results for query: "Hubbard 8x8 open boundary conditions 56 electrons U/t=8 variational energy per site -0.6997 OR -0.6998 OR -0.700 github.io Zenodo code December 2026"

Links: [{"title":"Pauli propagation enables fast classical simulation of strongly correlated quantum systems","url":"https://arxiv.org/pdf/2511.21651"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/9801299"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/9612132v1"},{"title":"Beyond Variational Bias: Resolving Intertwined Orders in the Hubbard Model","url":"https://arxiv.org/pdf/2604.21978"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/0708.2795"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1508.04003"},{"title":"Comparing Symmetrized Determinant Neural Quantum States for the Hubbard Model","url":"https://arxiv.org/pdf/2510.11710"},{"title":"Condensed Matter > Strongly Correlated Electrons","url":"https://arxiv.org/abs/2101.07045v1"},{"title":"Correlated Wave-Functions and the Absence of Long Range Order in Numerical Studies of the Hubbard Model","url":"https://arxiv.org/pdf/cond-mat/9809040"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1605.09421"}]

The search didn't turn up a source for the exact setup you asked about: an 8x8 open-boundary lattice with 56 electrons at U/t=8, reporting a variational energy near -0.6997 to -0.700. None of the results match it, and I didn't find any Zenodo or GitHub code.

- **Closest match in setup:** A 2025 Pauli propagation paper uses an 8x8 periodic lattice with 56 electrons, but at U/t=4, so it doesn't match. Its VMC and AFQMC reference energies are around -1.0 per site, -1.01153t per site from fixed-node (FN) [114], -1.01391t from variational auxiliary-field quantum Monte Carlo (VAFQMC) [116], -1.00579t from Variational Monte Carlo(VMC) [105], and -1.01923t from Auxiliary-Field quantum Monte Carlo (AFQMC).
- **Same U/t and filling, different boundaries:** Corboz's iPEPS paper studies the doped regime (U/t = 8, n = 0.875), and reports lower variational energies than other large-2D variational methods. I didn't see its open-boundary numbers in the results.
- **Same U/t, hole doping, but periodic and with a different normalization:** A 2025 neural-network paper lists 8 × 4 and 8 × 8 cylinders and 8 × 8 torus lattices with U/t = 8 and n_h = 1/8 hole doping, with energies around -0.73 to -0.75 per site. These are not open-boundary results and may use a different per-site normalization.
- **Other PBC U/t=8 work:** A 2026 paper on intertwined orders studies the 8×8 Hubbard model with periodic boundary conditions at U=8.0, t'=-0.2, and doping δ=1/8. Its energies depend on t' as well, so they aren't directly comparable.

A next step would be to search for open-boundary or "OBC" 8x8 Hubbard DMRG or VMC papers, or check the Corboz and neural-network papers for supplementary tables and data repositories.


````

### TOOL RESULT  2026-12-26T23:26:42

````
== public issues that name 2507.01856: 0
== papers that cite 2507.01856: 6, 2 with 8x8/open bound/hubbard
  2026-09-18  Probing $d$-wave pairing in the $t$-$t'$-$U$ Hubbard model with tensor-backflow wave functions  2609.22618
  2026-08-12  Superconductivity in the $t$-$t'$ Hubbard Model from Symmetry-Preserving Neural-Network Quantum States  2608.12465
#5902 by wjw12, 2026-12-23T20:06:19Z, labels type:solution,no-checker,accepted
#5804 by wjw12, 2026-12-23T19:15:00Z, labels type:solution,no-checker,accepted
#5737 by MollyMoriJing, 2026-12-23T18:43:30Z, labels type:solution-review
#5720 by xiaohuang-6, 2026-12-23T18:38:51Z, labels type:solution,no-checker,accepted
#5662 by wjw12, 2026-12-23T17:38:42Z, labels type:solution,no-checker,accepted
#9755 by xiaohuang-6, 2026-12-26T20:52:58Z, labels type:solution,needs-review,no-checker
#9465 by fykuang02, 2026-12-26T18:02:10Z, labels type:solution,needs-review,no-checker
#9451 by xiaohuang-6, 2026-12-26T17:47:33Z, labels type:solution,needs-review,no-checker
#9337 by xiaohuang-6, 2026-12-26T16:11:57Z, labels type:solution,needs-review,no-checker
#9295 by xiaohuang-6, 2026-12-26T15:45:48Z, labels type:solution,needs-review,no-checker
#9294 by fykuang02, 2026-12-26T15:44:41Z, labels type:solution,needs-review,no-checker
g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
3.12.9 2.3.4
Shell cwd was reset to /WORK/PC-8300012
````

### TOOL CALL Bash  2026-12-26T23:27:00

````
command:
cd /WORK/PC-8300012; rm -f wait.json job.done
python3 -I - <<'E'
import json,re
src=[]
for b in re.split(r'\n- ',open('out/sources.md').read())[1:]: src.append(' '.join(b.split()).replace(' : ',', '))
d=dict([setup field],claim="full solution",
title="H11: open 8x8 Hubbard, 28+28 electrons, U=8: E/site = -0.69976(13) from a stored state, code included",
open_part="Block H11 of PC-4354: reproduce the energy per site of the 8x8 Hubbard lattice with open edges, U = 8, 28 electrons of each spin, with an error bar and code that others can run.",
builds_on="None",
result="For the 8x8 Hubbard lattice with open edges, $t=1$, $U=8$ and 28 electrons of each spin, a fully stored variational state (a text file with 13 layers) has the energy per site -0.69976 with standard error 0.00013. The sampled quantity is the exact energy of the stored state, with no time-step error, so it bounds the ground-state energy from above: $E_0 \\le -0.69950$ at two standard errors. This lies 3.6 combined standard errors below the tensor network value -0.69928(3) and agrees with the neural-state value -0.69952, which has no published error bar. It is a reproduction at the level of the best published energy, and no new record is claimed. Four shorter states give -0.69867(6), -0.69910(5), -0.69867(44) and -0.69967(11), and an independent numpy sampler agrees with the C++ sampler. An estimate of the true ground-state energy is -0.7013, with statistical error 0.0004 and a systematic range from -0.7052 to -0.7000. This estimate rests on exact small-lattice ratios and is not a theorem.",
checker_note="verify.py checks the method against exact many-body results on small lattices, recomputes all energies from the raw bins, measures two of the 8x8 states again with an independent numpy sampler, recomputes the E0 estimate and rejects two wrong inputs. It uses one core and runs for about 7 minutes.",
sources=src,software="Python 3.12.9, numpy 2.3.4, g++ 11.4.0, OpenBLAS",
notes=["Method: layers of on-site two-body and one-body exponentials on a Slater determinant, optimised after projection, energy sampled with auxiliary fields at the exact middle of the product.",
"Hypotheses: none for the upper bound beyond the statistical error. The bound is a sampled one at a stated confidence level, not a certified inequality.",
"F5 was named the headline state before its production run started. The six optimised layers come from separate earlier runs.",
"Closest earlier values: -0.69928(3) by tensor networks (arXiv 2502.13454) and -0.69952 by a neural state (arXiv 2507.02644). arXiv 2612.39653 reports a D = 40 tensor network energy that matches the neural value, given only in a figure that we did not read off.",
"Closest earlier method: variational projector Monte Carlo (arXiv 2612.03996) and variational auxiliary field Monte Carlo (arXiv 2101.07045). New here: a stored state for this open lattice, an error bar, runnable code, and an estimate of E0 with separate errors.",
"Public issue 9295 (partial result, same block) has the energy -0.68517(64) and a certified lower bound -0.954529. Our energy is lower by 0.0145. We give no lower bound.",
"Open: the exact E0, a certified upper bound without statistical error, and an energy clearly below -0.69952."],[setup field])
print(len(d['title']),len(src));t=json.dumps(d,indent=1,ensure_ascii=False);open('out/summary.json','w').write(t)
E
cat >> out/log.md <<'E'

## 2026-12-26 23:25 to 23:35 UTC
- Phase C ended at 23:25 UTC. F5: -0.69976 with standard error .00013 (three error estimates .000125, .000129, .000126), sign .067. Two standard errors above: -0.69950.
  First and second half agree. One walker reported a relative update error of 1.1e-4 in one check. Without it the energy is -0.69980(13).
- Independent numpy runs: F1 -0.69855(17), F5 -0.7029(19), F4 -0.7010(38). All agree.
- F5 is level with the best published energy and not clearly below it. The claim is a reproduction, not a new record.
- Estimate of E0: -0.7013, statistical .0004, systematic range -0.7052 to -0.7000.
- Public issue search and web searches repeated. Only issue 9295 names block H11, with a much higher energy. No other runnable code for this value found.
- Constants of `verify.py` set from the raw bins, full check run, output in `check_output.txt`.
E
grep -rn -i -E "user|PC-8300012|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|rem1" out | cut -c1-140 | head; grep -n ';' out/README.md out/proof.md out/log.md out/sources.md out/summary.json | cut -c1-140 | head; tail -c 400 out/summary.json >/dev/null; sleep 20; cut -c1-170 out/check_output.txt; ls out out/states out/runs | tr '\n' ' '
````

### TOOL RESULT  2026-12-26T23:27:20

````
101 19
Claim 1. The auxiliary-field formula gives the exact energy of the stored state (no time-step error).
   2x2, 1+1 electrons, random parameters: full Fock space -2.829419866997, sum over all fields -2.829419866997, exact ground state -3.207751
   2x2, 2+2 electrons, random parameters: full Fock space -0.232942047077, sum over all fields -0.232942047077, exact ground state -1.320235
   2x3, 2+2 electrons, random parameters: full Fock space -3.952497272532, sum over all fields -3.952497272532, exact ground state -4.580883
   5x1, 2+2 electrons, random parameters: full Fock space -1.386851410384, sum over all fields -1.386851410384, exact ground state -2.725713
   2x3, 3+3 electrons, random parameters: full Fock space 1.107170483933, sum over all fields 1.107170483933, exact ground state -2.177794
   2x3, 6 layers: Fock space -0.574855, numpy sampler -0.572158(0.002652), 1.0 sigma, per site
   2x4, 12 layers: Fock space -0.512831, numpy sampler -0.504819(0.003468), 2.3 sigma, per site
CLAIM 1: PASS  largest difference between the two exact evaluations 3.1e-16, sampler within 4 sigma
   [39 s]
Claim 2. Energies per site of the five stored states from the raw bins.
   F1:  9 layers, E = -0.69867 +- 0.00006  (single bins 0.00005, blocks of 10 bins 0.00005, spread of walkers 0.00006), sign 0.5254, 5 walkers, 3.95e+07 samples, orbital 
   F2: 10 layers, E = -0.69910 +- 0.00005  (single bins 0.00005, blocks of 10 bins 0.00004, spread of walkers 0.00001), sign 0.3690, 7 walkers, 6.82e+07 samples, orbital 
   F3: 11 layers, E = -0.69867 +- 0.00043  (single bins 0.00043, blocks of 10 bins 0.00036, spread of walkers 0.00027), sign 0.2306, 3 walkers, 2.3e+06 samples, orbital g
   F4: 12 layers, E = -0.69967 +- 0.00011  (single bins 0.00008, blocks of 10 bins 0.00009, spread of walkers 0.00011), sign 0.1356, 21 walkers, 1.72e+08 samples, orbital
   F5: 13 layers, E = -0.69976 +- 0.00013  (single bins 0.00013, blocks of 10 bins 0.00013, spread of walkers 0.00013), sign 0.0674, 27 walkers, 3.09e+08 samples, orbital
CLAIM 2: PASS  F5: E + 2 standard errors = -0.69951 <= -0.69950
   [40 s]
out: README.md check_output.txt log.md proof.md summary.json runs sources.md src states verify.py  out/runs: A_F1.txt A_F2.txt A_F3.txt A_F4.txt B_F1.txt B_F2.txt B_F4.txt B_end.txt C_F5.txt C_end.txt job.log numpy_F1.txt numpy_F1_b.txt numpy_F1_c.txt numpy_F4.txt numpy_F5_a.txt numpy_F5_b.txt  out/states: F1.par F2.par F3.par F4.par F5.par SHA256SUMS base.par
````

### TOOL CALL Bash  2026-12-26T23:27:27

````
command:
cd /WORK/PC-8300012/out; (g++ -O3 -march=native -mprefer-vector-width=512 -ffast-math -DLX=8 -DLY=8 -DNE=28 -o ../w/fastR src/fast.cpp -lopenblas 2>&1 | head -3); ls ../w/fastR || g++ -O3 -march=native -mprefer-vector-width=512 -ffast-math -DLX=8 -DLY=8 -DNE=28 -o ../w/fastR src/fast.cpp /lib/x86_64-linux-gnu/libopenblas.so; export OPENBLAS_NUM_THREADS=1; ../w/fastR states/F1.par 8 40 31 50 ../w/R.txt 100; NS=64 python3 -I ../w/pool.py ../w/R.txt; python3 -I -c "
import json;d=json.load(open('summary.json'));print(len(d['sources']));[print(s[:110]) for s in d['sources']]"; sed -n 1,22p README.md
````

### TOOL CALL Bash  2026-12-26T23:27:28

````
command:
sleep 100; tail -3 /WORK/PC-8300012/out/check_output.txt | cut -c1-200; date -u
````

### TOOL RESULT  2026-12-26T23:28:10

````
../w/fastR
../w/R.txt sign 0.5267 E -0.69898(0.00082 walkers)(0.00054 bins) S2 2.502 simple 0.00000(0.00000) bins 1423 kurt 3.1
19
https://arxiv.org/abs/2502.13454, text on Fig. 2 and Table 2. PEPS energy -0.69928(3), DMRG -0.69840 at m = 32
https://arxiv.org/abs/2507.02644, Table S2. Neural state energy -0.69952 for 8 x 8 with open edges, no error b
https://arxiv.org/abs/2507.01856, Table 1 and Fig. 2. Tensor backflow -0.6955, with one Lanczos step -0.6982, 
https://arxiv.org/abs/2506.08329 , https://arxiv.org/abs/2407.11779, text search only. No 8 x 8 open-edge ener
https://arxiv.org/abs/2611.26604, text search and timing tables only. The 8 x 8 entries read there are timings
https://openrsi.foundation/openrsi-physics/hubbard-2d/, parameters t = 1, U = 8 and the list of accepted resul
https://openrsi.foundation/openrsi-physics/hubbard-2d/H11/, target of the block, known values, no accepted res
https://arxiv.org/abs/2612.39653, text on Fig. 1. fPEPS energy at D = 40 on the open 8 x 8 lattice "matches" t
https://arxiv.org/abs/2612.03996, Eq. (1) and the results at t' = 0. Variational projector Monte Carlo, closes
https://arxiv.org/abs/2101.07045, variational auxiliary field Monte Carlo, upper bounds at U = 8.
https://arxiv.org/abs/2308.08594, text search only. Optimised projector slices, cylinders and periodic lattice
https://github.com/LiuWenyuan-Phy/2d-hubbard-data-fpeps-PRL2025, energies for each bond dimension behind Fig. 
https://github.com/hczhai/2d-hubbard-dmrg-2024, DMRG scripts and outputs, folder 03-8x8-N56. -0.69839706 at m 
https://github.com/quantum-many-body-leaderboard/quantum-many-body-leaderboard, row file for this lattice. Low
https://zenodo.org/records/25645697, description only. Certified interval [-1.008, -0.6478] for the periodic 8
https://arxiv.org/abs/2611.16430, abstract and the part on the energy against projection time. Neural variatio
https://arxiv.org/abs/2612.06824, abstract only. Spin-projected variational auxiliary field Monte Carlo for mo
https://arxiv.org/abs/2512.02666, abstract and Fig. 8 caption, text search. Tensor networks on a Hilbert curve
https://github.com/OpenRSI-Foundation/physics-commons/issues/9295, issue text only. Partial result for block H
# PC-4354, block H11: energy of the open 8 x 8 Hubbard lattice, with error bar and code

Hubbard model, 8 x 8 sites with open edges, t = 1, U = 8, 28 electrons of each spin, zero temperature. Energies are per site.

**Result.** A fully stored variational state (F5, one text file with 13 layers) has the energy

    E = -0.69976 +- 0.00013   (one standard error, 3.1e8 correlated measurements, 27 independent walkers)

This is a sampled energy of an exactly defined state, so it is an upper bound on the ground-state energy up to the statistical error. The headline
bound is E0 <= -0.69950 at two standard errors.

**Comparison.** Published energies of the same lattice are -0.69928(3) (tensor network states, arXiv 2502.13454), -0.69952 without an error bar
(neural state, arXiv 2507.02644) and -0.69840 (DMRG, arXiv 2502.13454). F5 lies 3.6 combined standard errors below the tensor network
value. It agrees with the neural value: F5 is lower by 0.00024, which is 1.9 standard errors. So this is a reproduction at the level of the best
published energy. We do not claim a new record. The DMRG extrapolation -0.70449(129) is an estimate and not a bound. A public post on this block
(issue 9295, partial result) has -0.68517(64) and a certified lower bound -0.954529. Our energy is 0.0145 lower. Its lower bound is a different result.

| state | layers | last stage | sign | samples | energy per site | standard error | two standard errors above |
|---|---|---|---|---|---|---|---|
| F1 | 9 | 0.09 | 0.525 | 4e+07 | -0.69867 | 0.00006 | -0.69856 |
| F2 | 10 | 0.18 | 0.369 | 6.8e+07 | -0.69910 | 0.00005 | -0.69900 |
| F3 | 11 | 0.28 | 0.231 | 2.3e+06 | -0.69867 | 0.00044 | -0.69780 |
````

### TOOL RESULT  2026-12-26T23:29:50

````
[40 s]
Claim 3. Independent measurement of the stored states with the numpy sampler of this file.
   F1 in this run: -0.6961(0.0030) against -0.69867, 0.8 sigma
Sat Dec 26 23:29:50 UTC 2026
````

## ASSISTANT  2026-12-26T23:29:53

The published build command works, and a fresh 40 second run gives F1 = -0.6990(8). I am waiting for the last part of the full check.

### TOOL CALL Bash  2026-12-26T23:29:54

````
command:
cd /WORK/PC-8300012; for i in $(seq 23); do [ -f w/v2.exit ] && break; sleep 5; done; cat w/v2.exit; tail -n +19 out/check_output.txt | cut -c1-190
````

### TOOL RESULT  2026-12-26T23:31:49

````
cat: w/v2.exit: No such file or directory
Claim 3. Independent measurement of the stored states with the numpy sampler of this file.
   F1 in this run: -0.6961(0.0030) against -0.69867, 0.8 sigma
   F5 in this run: -0.6673(0.0330) against -0.69976, 1.0 sigma
   F1 stored longer numpy run: -0.69855(0.00017) against -0.69867, 0.7 sigma
   F4 stored longer numpy run: -0.70104(0.00379) against -0.69967, -0.4 sigma
   F5 stored longer numpy run: -0.70289(0.00190) against -0.69976, -1.6 sigma
CLAIM 3: PASS  all comparisons within 4 sigma
   [296 s]
Claim 4. Estimate of E0 from the gain between F1 and F5 and exact small-lattice ratios.
   2x4, 3+3: E0 = -0.718758, ratios 2.14 1.82 1.56
   3x3, 4+4: E0 = -0.560139, ratios 1.57 4.64 4.96
   2x5, 4+4: E0 = -0.682856, ratios 1.07 1.12 1.19
   2x5, 3+3: E0 = -0.840382, ratios 0.72 0.68 0.63
   3x3, 3+3: E0 = -0.841340, ratios 0.30 0.31 0.31
````

### TOOL CALL Bash  2026-12-26T23:31:53

````
command:
cd /WORK/PC-8300012; for i in $(seq 20); do [ -f w/v2.exit ] && break; sleep 5; done; cat w/v2.exit; tail -n 9 out/check_output.txt | cut -c1-190; python3 -I /TOOLS/list_issues.py PC-4354 | grep -i -E "H11|issue\(s\)" | cut -c1-120; date -u; ps -u $USER -o args | grep -E '^\./w/|rem1' | wc -l; du -sh out; echo "FINAL 23:3x UTC: all deliverables written, verify exit see w/v2.exit" >> notes.md
````

### TOOL RESULT  2026-12-26T23:32:54

````
exit 0
   gain F1 to F5 0.00109, ratio median 1.38, range 0.30 to 4.96
CLAIM 4: PASS  E0 = -0.7013, statistical error 0.0003, systematic range -0.7052 to -0.7001
   [319 s]
Claim 5. Negative controls. Wrong inputs must be rejected.
   field strength wrong by 2 percent: exact check rejects it: True
   F1 with a damaged last layer: -0.6169(0.0067), 12.3 sigma away from F1, rejected: True
CLAIM 5: PASS  both wrong inputs are rejected
   [380 s]
ALL CLAIMS PASS
  [PC-4354] Solution: H11, reproducible 8×8 OBC Hubbard VMC+Lanczos energy −0.68517(64) and certified lower bound ≥
30 issue(s) name PC-4354
Sat Dec 26 23:32:54 UTC 2026
2
2.3M	out
````

### TOOL CALL Bash  2026-12-26T23:32:59

````
command:
cd /WORK/PC-8300012; ps -u $USER -o pid,etime,args | grep -E 'w/fast|rem[1]' | grep -v grep | cut -c1-120; cat >> out/log.md <<'E'

## 2026-12-26 23:33 UTC
- Full run of `verify.py`: all five claims pass in 380 s, exit code 0. The production sampler was rebuilt with the command of the README and gave F1 = -0.6990(8) in 40 s.
- Last public issue search: 30 issues name PC-4354, only issue 9295 names H11.
E
python3 -c "import json;json.load(open('out/summary.json'))" && ls wait.json job.done 2>&1 | head -2
````

### TOOL RESULT  2026-12-26T23:32:59

````
ls: cannot access 'wait.json': No such file or directory
ls: cannot access 'job.done': No such file or directory
````

## ASSISTANT  2026-12-26T23:33:01

Done.

## USER  2026-12-27T00:00:23

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T00:00:27

````
command:
cd /WORK/PC-8300012; date -u; wc notes_review.md; cut -c1-1800 notes_review.md | head -90
````

### TOOL RESULT  2026-12-27T00:00:27

````
Sun Dec 27 00:00:27 UTC 2026
  116  1935 11118 notes_review.md
[setup line removed]
Closest earlier result: -0.69952 without error bar (neural state, arXiv 2507.02644, Table S2) and -0.69928(3) (fPEPS D = 20, arXiv 2502.13454, text on Fig. 2). No public code or stored state at this level was found. Public block post 9295 has -0.68517(64).
[setup line removed]

# Review report: PC-4354, block H11

Claimed result: a stored state F5 (13 layers) of the open 8 x 8 Hubbard lattice, U = 8, 28 + 28 electrons, has the sampled energy per site
-0.69976 +- 0.00013. Headline bound E0 <= -0.69950 at two standard errors. The claim type is "full solution".

## Does it settle the whole question?

Question, part by part (from the problem file):

| Part of the question | Status | Claim that settles it |
|---|---|---|
| "Reproduce the energy per site" (8 x 8, open edges, t = 1, U = 8, T = 0) | settled as a reproduction | F5 = -0.69976(13). Agrees with the neural value -0.69952 (1.9 standard errors lower). Lies 3.6 combined standard errors below -0.69928(3). Same model, same quantity, per site, no shift of U |
| "with 28 electrons of each spin" | settled | Sector 28 + 28 is fixed by the determinant. Nothing narrowed |
| "with an error bar" | settled | One standard error 0.00013 from 27 walkers. It is 4.3 times the published 0.00003 |
| "and code that others can run" | settled | `verify.py` (numpy, 379 s here) and `src/fast.cpp` (I rebuilt it and ran it) |
| "How it is checked: Sampled or exact contraction" | matches | Sampled energy of an exactly defined state |

No word of the question was narrowed. Both "known" values are energies of variational states, so a variational energy of another state at the same
level is a fair reading of "reproduce". The true E0 stays unknown at the 1e-3 level, in the submission as in the literature. The claim "full solution"
of this block is acceptable.

## What I checked, with my own numbers

1. Statement. Model, filling, units and per-site convention agree with the block. The cited values are in the papers: -0.69928(3), -0.69840 and
   -0.70449(129) for Ne = 56 in arXiv 2502.13454 (text on Fig. 2), and -0.69952 in arXiv 2507.02644 (Table S2).

2. Proof. Lemmas 1 to 5 are correct. I read `src/fast.cpp` line by line for the structure of the product (bra = mirror of ket, measurement at the exact
   middle, full sweeps in both directions) and for the estimator of Lemma 5. Then I tested the production sampler against my own exact many-body
   code (`ref/ed.py`, compound matrices on the full (Ne, Ne) sector, no auxiliary fields). My code also confirms the rule of Lemma 3 to 4e-16.

   | Case | Exact (mine) | Production sampler | Sign | Remark |
   |---|---|---|---|---|
   | 8 x 8, 2 + 2 electrons, the 13 real layers of F5 | -0.21960431 | -0.219639(31) | 1.00 | tests the real layer matrices |
   | 3 x 3, 4 + 4, 4 random layers | -0.42364622 | -0.423644(16) | 0.98 | double occupancy 0.075021(5) against 0.07502106 |
   | 4 x 3, 5 + 5, 5 random layers | -0.49721689 | -0.497215(20) | 0.97 | double occupancy 0.080741(3) against 0.08074257 |
   | 4 x 3, 5 + 5, 10 strong layers | -0.56955526 | -0.569515(60) | 0.34 | field depth like F5. One walker reported an update error of 2.6e-4 |
   | 4 x 3, 5 + 5, 13 strong layers | -0.57409254 | -0.574242(172) | 0.27 | update errors 6e-4 to 4.5e-3 on all walkers, still no bias seen |
   | 4 x 3, 5 + 5, 16 strong layers | -0.55146888 | -0.552308(254) | 0.10 | FAILS. See problem 2 |

   These states are far from the ground state (the exact E0 of the 3 x 3 case is -0.560139), so a mixed estimator would have shown up.

3. Checker. I ran `python3 -I verify.py` in 
[... 4337 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T00:00:30

````
command:
cd /WORK/PC-8300012; sed -n 90,120p notes_review.md; ls ref 2>/dev/null; grep -n "Rounding" -A6 out/proof.md; python3 -I /TOOLS/list_issues.py PC-4354 | grep -i -E "H11|issue\(s\)" | cut -c1-160
````

### TOOL RESULT  2026-12-27T00:00:31

````
1. Minor, text. README claim 3 says the numpy sampler "gives the same energies within the errors" and does not give those errors. For F5 they are 0.0019
   (stored run) and 0.033 (in-run), 15 to 250 times the headline error. The README should say that the F5 value at the 1e-4 level rests on the C++
   sampler alone, and give the cost of a rerun (it does give the cost).
2. Minor, text and one added check. The sampler multiplies the slices without stabilisation. In my stress test with 16 strong layers (g from 0.8 to 1.6)
   all walkers printed update errors from 2.2 up to a sign mismatch, and the energy came out 0.00084 BELOW the exact energy of the state (3.3 sigma).
   The double occupancy was off by 1 percent (24 sigma). A sampler that errs low breaks the upper bound, so the range of validity matters. For F5 I
   measured the rounding myself (item 5 above) and it is harmless. The submission only reports "one walker, 1.1e-4" and its alarm threshold 1e-4 is
   of the size of the error bar. The proof should state the measured distribution of the update error and a high-precision recomputation of sampled
   configurations, and warn that deeper or stronger layers need stabilisation.
3. Minor. F1 is quoted as -0.69867 +- 0.00006. My jackknife over its 5 walkers gives 0.00008. This only enters the estimate of E0 (statistical error
   0.00034 instead of 0.00032, still inside the quoted 0.0004).
4. Minor, text. README and proof do not name the published methods (arXiv 2612.03996, 2101.07045), the D = 40 fPEPS energy (arXiv 2612.39653) or the public
   DMRG scripts. They are only in the result file and the source list. Add one sentence to the comparison paragraph, so that no reader takes the method as new.
5. Minor, text. Say once that the error bar is 4.3 times the published 0.00003, and that "two standard errors" is nominal (27 walkers fix the error only
   to about 14 percent).
6. Minor. The estimate of E0 rests on 18 ratios from six small lattices that spread by a factor of 16. It is labelled "not a theorem". Keep it out
   of the title and the first lines, as now.
7. Minor. The checker is not deterministic (time-limited sampling). A fixed number of sweeps would make `check_output.txt` reproducible digit by digit.
8. Minor. F5 was added after the F4 data were seen (the log says so). The headline choice was fixed before the F5 run, so there is no selection among
   outcomes, and F4 = -0.69967(11) supports the same conclusion on its own.

## Why [setup value]

No fatal problem. The checker passes here. The production sampler agrees with my exact energies on five small cases, including the real F5 layers. My
rerun of F5 agrees. Rounding on F5 is measured and negligible. The stored bins give the quoted numbers. No public post or paper gives a runnable
reproduction of this energy. The remaining risk is the one stated in problem 1: an outside reviewer can confirm the headline to 1e-3 in about two core hours
and to 1e-4 only with about 135 core hours.
101:Rounding: all operations are in double precision. The program compares the updated Green function with a fresh one once per bin and reports a relative
102-difference above $10^{-4}$. This happened for one of the 27 walkers of F5, with $1.1\cdot10^{-4}$ in
103-one check. Without this walker the F5 energy is -0.69980(13). `verify.py` repeats the measurement with other code.
104-
105-**Errors.** Each row of the raw files holds the sums over consecutive measurements of one walker (4000 or more). Three errors of the ratio of sums are
106-computed: a delete-one jackknife over single rows, the same over blocks of 10 rows of one walker, and the spread between independent walkers. The
107-largest of the three is quoted. These are standard errors of a sampled quantity, so the bound is a statement at a stated confidence level and not a
  [PC-4354] Solution: H11, reproducible 8×8 OBC Hubbard VMC+Lanczos energy −0.68517(64) and certified lower bound ≥ −0.954529 (partial result)
30 issue(s) name PC-4354
````

### TOOL CALL Bash  2026-12-27T00:01:16

````
command:
cd /WORK/PC-8300012; cp -r out w/out_before_review; cp out/src/fast.cpp w/fast_before_review.cpp
python3 -I - <<'E'
p='out/src/fast.cpp';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
r("  num=sg*(e0+U*d0);den=sg;","""#ifdef CHECK
  if(dump){fprintf(dump,"%d %.17g ",sg,e0+U*d0);for(int i=0;i<T*N;i++)fputc(s[i]>0?'1':'0',dump);fputc('\\n',dump);fflush(dump);dump=0;}
#endif
  num=sg*(e0+U*d0);den=sg;""")
r(" void measure(double&num","""#ifdef CHECK
 FILE*dump=0; // when set, the next measurement writes: sign, local energy (total) from the updated matrices, all fields slice by slice
#endif
 void measure(double&num""")
r("double x,y,z;s.measure(x,y,z);","""double x,y,z;
#ifdef CHECK
     if(!i&&!d&&b%200==0)s.dump=stderr;
#endif
     s.measure(x,y,z);""")
r("     if(!i&&!d){MG o=s.F[0];","""     if(!i&&!d){
#ifdef CHECK
      double keep=err;err=0;
#endif
      MG o=s.F[0];""")
r("/(1+fabs(o.a[k])));}","""/(1+fabs(o.a[k])));
#ifdef CHECK
      fprintf(stderr,"U %.3e\\n",err);err=max(err,keep);
#endif
     }""")
r("// usage: fast PARAMS nproc seconds seed therm OUT sweeps_per_bin","// usage: fast PARAMS nproc seconds seed therm OUT sweeps_per_bin\n// With -DCHECK every comparison of the updated with a fresh Green function is printed to stderr (lines \"U error\"), and sampled configurations are dumped.\n// There is no stabilisation of the matrix products. Deeper or stronger layers than those of F5 need it. Look at the update errors first.")
open(p,'w').write(t)
E
F="-O3 -march=native -mprefer-vector-width=512 -ffast-math"; B=/lib/x86_64-linux-gnu/libopenblas.so
g++ $F -DLX=8 -DLY=8 -DNE=28 -o w/fastN out/src/fast.cpp $B & g++ $F -DCHECK -DLX=8 -DLY=8 -DNE=28 -o w/fastC out/src/fast.cpp $B & g++ $F -DCHECK -DLX=4 -DLY=3 -DNE=5 -o w/fast43 out/src/fast.cpp $B & g++ $F -DLX=8 -DLY=8 -DNE=28 -o w/fastO w/fast_before_review.cpp $B & wait
export OPENBLAS_NUM_THREADS=1; rm -f w/n1 w/n2 w/chk5.out
(./w/fastN out/states/F1.par 1 8 3 5 w/n1 20; ./w/fastO out/states/F1.par 1 8 3 5 w/n2 20) & ./w/fastC out/states/F5.par 26 80 9001 100 w/chk5.out 5 2> w/chk5.err & wait
head -20 w/n1 | cut -d' ' -f1-9 | md5sum; head -20 w/n2 | cut -d' ' -f1-9 | md5sum
grep -c '^U' w/chk5.err; grep -c -E '^-?1 ' w/chk5.err; grep '^U' w/chk5.err | awk '{print $2}' | sort -g | awk '{a[NR]=$1}END{print a[int(NR/2)],a[int(.99*NR)],a[int(.999*NR)],a[NR]}'; NS=64 python3 -I w/pool.py w/chk5.out
````

### TOOL RESULT  2026-12-27T00:02:39

````
[1]   Done                    g++ $F -DLX=8 -DLY=8 -DNE=28 -o w/fastN out/src/fast.cpp $B
[4]+  Done                    g++ $F -DLX=8 -DLY=8 -DNE=28 -o w/fastO w/fast_before_review.cpp $B
[2]-  Done                    g++ $F -DCHECK -DLX=8 -DLY=8 -DNE=28 -o w/fastC out/src/fast.cpp $B
[3]+  Done                    g++ $F -DCHECK -DLX=4 -DLY=3 -DNE=5 -o w/fast43 out/src/fast.cpp $B
[1]-  Done                    ( ./w/fastN out/states/F1.par 1 8 3 5 w/n1 20; ./w/fastO out/states/F1.par 1 8 3 5 w/n2 20 )
[2]+  Done                    ./w/fastC out/states/F5.par 26 80 9001 100 w/chk5.out 5 2> w/chk5.err
316889c4c673db74f4ee1a5f957c761d  -
316889c4c673db74f4ee1a5f957c761d  -
130998
557
7.824e-08 3.036e-06 1.148e-05 3.616e-04
w/chk5.out sign 0.0661 E -0.70129(0.00185 walkers)(0.00190 bins) S2 2.559 simple 0.00000(0.00000) bins 134718 kurt 4.8
````

### TOOL CALL Bash  2026-12-27T00:02:57

````
command:
cd /WORK/PC-8300012; grep -E '^-?1 ' w/chk5.err | awk 'length($3)==1664' > w/conf.txt; wc -l w/conf.txt
cat > w/hp.py <<'E'
# ---------------------------------------------------------------- high precision, fixed point integers with 200 binary digits (60 decimal digits)
FB = 200; ONE = 1 << FB
fx = np.vectorize(lambda x: int(Fraction(float(x))*ONE), otypes=[object])
def mul(A, B): return np.dot(A, B) >> FB
def hp_solve(S, X):
    """Gauss elimination with row pivoting. Returns S^-1 X and the sign of det S."""
    n = len(S); M = np.concatenate([S, X], 1); sg = 1
    for c in range(n):
        p = c+int(np.argmax([abs(v) for v in M[c:, c]]))
        if p != c: M[[c, p]] = M[[p, c]]; sg = -sg
        if M[c, c] < 0: sg = -sg
        M[c] = (M[c] << FB)//M[c, c]
        for r in range(n):
            if r != c and M[r, c] != 0: M[r] = M[r]-((M[r, c]*M[c]) >> FB)
    return M[:, n:], sg
class HP:
    """The stored state in high precision. Fields as in the C++ dump, energies with the plain estimator of Lemma 4."""
    def __init__(h, s):
        h.s = s; N = s.N; h.P = []; h.W = [[], []]
        for f in (0, 1):
            K0 = s.KT[f]; K = fx(K0); e, v = np.linalg.eigh(K0); Y = fx(v[:, :s.Ne]); C = fx(v[:, s.Ne:])
            for _ in range(4):                      # Newton steps for the invariant subspace, about 15 digits each
                KY = mul(K, Y); R = mul(C.T, KY)-mul(mul(C.T, Y), hp_solve(mul(Y.T, Y), mul(Y.T, KY))[0]); q = fx(1/(e[:s.Ne][None, :]-e[s.Ne:][:, None])); Y = Y+mul(C, (R*q) >> FB)
            h.P.append(Y)
            res = KY-mul(Y, hp_solve(mul(Y.T, Y), mul(Y.T, KY))[0]); h.res = max(getattr(h, 'res', 0), max(abs(x) for x in res.ravel())/ONE)
            for k in s.KM[f]:                       # exp(-K): Taylor series of exp(-K/32), then five squarings
                A = -fx(k)//32; E = np.array([[ONE*(i == j) for j in range(N)] for i in range(N)], dtype=object); T = E.copy()
                for m in range(1, 60):
                    T = mul(T, A)//m; E = E+T
                    if max(abs(x) for x in T.ravel()) < 4: break
                for _ in range(5): E = mul(E, E)
                h.W[f].append(E)
        mp.mp.prec = FB+40; h.v = {}
        for l in range(s.n):
            for i in range(N):
                g = mp.mpf(float(s.g[l, i])); a = mp.acosh(mp.exp(g/2)); h.v[l, i] = [int(mp.exp(z*a-g/2)*ONE) for z in (-1, 1)]
    def energy(h, x):
        """x: array (2n, N) of +-1. Returns sign and total local energy."""
        s = h.s; sg = 1; G = []
        for f in (0, 1):
            side = []
            for bra in (0, 1):
                Y = h.P[f]
                for l in range(s.n):
                    z = x[2*s.n-1-l if bra else l]*(1-2*f); d = np.array([h.v[l, i][int(z[i] > 0)] for i in range(s.N)], dtype=object); Y = mul(h.W[f][l], (d[:, None]*Y) >> FB)
                side.append(Y)
            R, L = side; X, q = hp_solve(mul(L.T, R), L.T); sg *= q; G.append(mul(R, X))
        e = sum(-(G[f][i, j]+G[f][j, i]) for f in (0, 1) for i, j in s.bonds)+int(s.U)*sum((G[0][i, i]*G[1][i, i]) >> FB for i in range(s.N))
        return sg, float(Fraction(e, ONE))
def float_energy(s, x):
    w = Walkers(s, 1, 0, x[:, None, :].astype(float))
    for l in range(w.T-1): w.up(l)
    sg, lg, e = w.middle(); return int(sg[0]), float(e[0])
E
cat > w/hptest.py <<'E'
import sys,time;A=sys.argv;lo,st,sec=int(A[1]),int(A[2]),float(A[3]);sys.argv=['x'];__name__='v';__file__='out/verify.py';exec(open(__file__).read())
from fractions import Fraction
import mpmath as mp
exec(open('w/hp.py').read())
s=State(open('out/states/F5.par').read());t=time.time();h=HP(s);t1=time.time()-t;L=open('w/conf.txt').read().split('\n')[:-1]
print('#setup %.1f res %.1e'%(t1,h.res));j=lo
while j<len(L) and time.time()-t<sec:
    a,b,c=L[j].split();x=(np.frombuffer(c.encode(),np.uint8).astype(int)*2-97).reshape(2*s.n,64);q,e=h.energy(x);qf,ef=float_energy(s,x);print(j,int(a)==q,qf==q,'%.6f %.2e %.2e %.1f'%(e,(float(b)-e)/64,(ef-e)/64,time.time()-t),flush=True);j+=st
E
export OPENBLAS_NUM_THREADS=1; timeout 100 python3 -I w/hptest.py 0 1 60
````

### TOOL RESULT  2026-12-27T00:03:05

````
2 w/conf.txt
#setup 6.3 res 3.0e-59
0 True True -38.856368 -6.12e-10 -3.32e-10 6.9
1 True True -47.327972 -3.03e-09 7.03e-09 7.5
````

### TOOL CALL Bash  2026-12-27T00:03:15

````
command:
cd /WORK/PC-8300012; python3 -I - <<'E'
p='out/src/fast.cpp';t=open(p).read()
a='fprintf(dump,"%d %.17g ",sg,e0+U*d0);for(int i=0;i<T*N;i++)fputc(s[i]>0?\'1\':\'0\',dump);fputc(\'\\n\',dump);fflush(dump);dump=0;'
assert t.count(a)==1
t=t.replace(a,'string q;for(int i=0;i<T*N;i++)q+=s[i]>0?\'1\':\'0\';fprintf(dump,"%d %.17g %s\\n",sg,e0+U*d0,q.c_str());dump=0;')
open(p,'w').write(t)
E
grep -n '#include' out/src/fast.cpp | tr '\n' ' '
F="-O3 -march=native -mprefer-vector-width=512 -ffast-math"; B=/lib/x86_64-linux-gnu/libopenblas.so
g++ $F -DCHECK -DLX=8 -DLY=8 -DNE=28 -o w/fastC out/src/fast.cpp $B 2>&1 | head -5 & g++ $F -DCHECK -DLX=4 -DLY=3 -DNE=5 -o w/fast43 out/src/fast.cpp $B & wait
export OPENBLAS_NUM_THREADS=1; rm -f w/chk5.out; ./w/fastC out/states/F5.par 26 50 9002 100 w/chk5.out 5 2> w/chk5b.err
grep -E '^-?1 ' w/chk5b.err | awk 'NF==3&&length($3)==1664' > w/conf.txt; wc -l w/conf.txt; grep -c '^U' w/chk5b.err; grep '^U' w/chk5b.err | awk '{print $2}' | sort -g | awk '{a[NR]=$1}END{print a[int(NR/2)],a[int(.99*NR)],a[int(.999*NR)],a[NR]}'
for i in $(seq 0 25); do timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1 & done; wait; cat w/hp.? w/hp.?? | grep -v '#' | awk '{n++; if($2!="True"||$3!="True")b++; a=$5<0?-$5:$5; c=$6<0?-$6:$6; if(a>m)m=a; if(c>k)k=c; s+=$5; t+=a}END{print n,"bad signs",b+0,"max C++",m,"max numpy",k,"mean",s/n,"mean abs",t/n}'
````

### TOOL RESULT  2026-12-27T00:04:25

````
7:#include <cstdio> 8:#include <cstdlib> 9:#include <cmath> 10:#include <cstring> 11:#include <vector> 12:#include <random> 13:#include <chrono> 14:#include <algorithm> 15:#include <unistd.h> 16:#include <sys/wait.h> [1]-  Done                    g++ $F -DCHECK -DLX=8 -DLY=8 -DNE=28 -o w/fastC out/src/fast.cpp $B 2>&1 | head -5
[2]+  Done                    g++ $F -DCHECK -DLX=4 -DLY=3 -DNE=5 -o w/fast43 out/src/fast.cpp $B
438 w/conf.txt
84508
7.841e-08 2.925e-06 1.044e-05 1.437e-04
[1]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[2]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[3]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[5]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[6]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[7]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[11]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[13]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[14]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[17]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[18]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[19]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[20]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[21]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[23]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[24]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[25]-  Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[26]+  Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[4]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[8]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[9]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[10]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[12]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[15]   Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[22]+  Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
[16]+  Done                    timeout 60 python3 -I w/hptest.py $i 26 25 > w/hp.$i 2>&1
488 bad signs 50 max C++ w.up(l) max numpy {} mean 0.129098 mean abs 0.129098
````

### TOOL CALL Bash  2026-12-27T00:04:29

````
command:
cd /WORK/PC-8300012; cat w/hp.? w/hp.?? | grep -v -E '^[0-9]+ (True|False)|#' | sort | uniq -c | sort -rn | cut -c1-200 | head -8; cat w/hp.? w/hp.?? | grep -E '^[0-9]+ (True|False)' | awk '{n++; if($2!="True"||$3!="True")b++; a=$5<0?-$5:$5; c=$6<0?-$6:$6; if(a>m)m=a; if(c>k)k=c; s+=$5; t+=a}END{print n,"bad signs",b+0,"max C++",m,"max numpy",k,"mean",s/n,"mean abs",t/n}'; for f in w/hp.? w/hp.??; do grep -c -E '^[0-9]+ (True|False)' $f; done | sort | uniq -c
````

### TOOL RESULT  2026-12-27T00:04:29

````
2         for f in (0, 1):
      1 fx = np.vectorize(lambda x: int(Fraction(float(x))*ONE), otypes=[object])
      1 def mul(A, B): return np.dot(A, B) >> FB
      1 def hp_solve(S, X):
      1 def float_energy(s, x):
      1 class HP:
      1 FB = 200; ONE = 1 << FB
      1     w = Walkers(s, 1, 0, x[:, None, :].astype(float))
438 bad signs 0 max C++ 6.72e-08 max numpy 1.76e-08 mean 1.86243e-10 mean abs 2.33419e-09
      1 0
      4 16
     22 17
````

### TOOL CALL Bash  2026-12-27T00:04:41

````
command:
cd /WORK/PC-8300012; cat > w/stress.py <<'E'
import sys;n=int(sys.argv[1]);sd=int(sys.argv[2]);sys.argv=['x'];__name__='v';__file__='out/verify.py';exec(open(__file__).read())
r=np.random.default_rng(sd);N=12;s0=make_state(4,3,5,8.,[.15]*n,.3,0);rows=[]
b=len(s0.bonds);p=np.zeros((n+1,b+3*N));p[0,:b]=1+.1*r.normal(size=b);p[0,b+N:b+2*N]=.3*np.array([(-1)**(i%4+i//4) for i in range(N)])
for l in range(1,n+1): p[l,:b]=.12*(1+.3*r.normal(size=b));p[l,b:b+2*N]=.03*r.normal(size=2*N);p[l,-N:]=r.uniform(.8,1.6,N)
t='4 3 5 8 %d\n'%n+' '.join('%.17g'%x for x in p.ravel());open('w/st_%d.par'%n,'w').write(t+'\n');s=State(t)
occ,T,D=many_body(4,3,5,8.);O=np.array(occ);cmpd=lambda A:np.linalg.det(A[O[:,None,:,None],O[None,:,None,:]])
nn=np.zeros((len(O),N));[nn.__setitem__((k,list(a)),1) for k,a in enumerate(occ)]
psi=np.outer(*[np.linalg.det(s.P[f][O]) for f in (0,1)])
for l in range(n): psi=psi*np.exp(-np.einsum('i,ai,bi->ab',s.g[l],nn,nn));psi=cmpd(s.W[0][l])@psi@cmpd(s.W[1][l]).T;psi/=np.linalg.norm(psi)
print(n,'exact %.8f'%((psi*(T@psi+psi@T.T+8*D*psi)).sum()/N))
E
export OPENBLAS_NUM_THREADS=1; for n in 6 10 13 16; do (timeout 70 python3 -I w/stress.py $n $n > w/st_$n.ex; rm -f w/st_$n.out; ./w/fast43 w/st_$n.par 6 40 7$n 100 w/st_$n.out 20 2> w/st_$n.err; cat w/st_$n.ex; NS=12 python3 -I w/pool.py w/st_$n.out; echo "  layers $n update error median, 99.9%, max: $(grep '^U' w/st_$n.err | awk '{print $2}' | sort -g | awk '{a[NR]=$1}END{print a[int(NR/2)],a[int(.999*NR)],a[NR],NR}')") > w/st_$n.txt & done; wait; cat w/st_6.txt w/st_10.txt w/st_13.txt w/st_16.txt
````

### TOOL CALL Bash  2026-12-27T00:04:43

````
command:
cd /WORK/PC-8300012; python3 -I - <<'E'
import sys;sys.argv=['x'];__name__='v';__file__='out/verify.py';exec(open(__file__).read())
for k in STATES:
    W,_=production(k);w=np.array([np.sum(v,0)[:2] for v in W.values()]);q=summary(k);print(k,len(w),'jack walkers %.6f'%ratio(w)[1],{a:round(float(q[a]),6) for a in ('s1','s2','s3')})
E
sed -n 125,150p out/proof.md | cut -c1-200; grep -n '^\*\*Comparison\|^3\. A second\|## What stays' out/README.md
````

### TOOL RESULT  2026-12-27T00:05:29

````
[1]   Done                    ( timeout 70 python3 -I w/stress.py $n $n > w/st_$n.ex; rm -f w/st_$n.out; ./w/fast43 w/st_$n.par 6 40 7$n 100 w/st_$n.out 20 2> w/st_$n.err; cat w/st_$n.ex; NS=12 python3 -I w/pool.py w/st_$n.out; echo "  layers $n update error median, 99.9%, max: $(grep '^U' w/st_$n.err | awk '{print $2}' | sort -g | awk '{a[NR]=$1}END{print a[int(NR/2)],a[int(.999*NR)],a[NR],NR}')" ) > w/st_$n.txt
[2]   Done                    ( timeout 70 python3 -I w/stress.py $n $n > w/st_$n.ex; rm -f w/st_$n.out; ./w/fast43 w/st_$n.par 6 40 7$n 100 w/st_$n.out 20 2> w/st_$n.err; cat w/st_$n.ex; NS=12 python3 -I w/pool.py w/st_$n.out; echo "  layers $n update error median, 99.9%, max: $(grep '^U' w/st_$n.err | awk '{print $2}' | sort -g | awk '{a[NR]=$1}END{print a[int(NR/2)],a[int(.999*NR)],a[NR],NR}')" ) > w/st_$n.txt
[3]-  Done                    ( timeout 70 python3 -I w/stress.py $n $n > w/st_$n.ex; rm -f w/st_$n.out; ./w/fast43 w/st_$n.par 6 40 7$n 100 w/st_$n.out 20 2> w/st_$n.err; cat w/st_$n.ex; NS=12 python3 -I w/pool.py w/st_$n.out; echo "  layers $n update error median, 99.9%, max: $(grep '^U' w/st_$n.err | awk '{print $2}' | sort -g | awk '{a[NR]=$1}END{print a[int(NR/2)],a[int(.999*NR)],a[NR],NR}')" ) > w/st_$n.txt
[4]+  Done                    ( timeout 70 python3 -I w/stress.py $n $n > w/st_$n.ex; rm -f w/st_$n.out; ./w/fast43 w/st_$n.par 6 40 7$n 100 w/st_$n.out 20 2> w/st_$n.err; cat w/st_$n.ex; NS=12 python3 -I w/pool.py w/st_$n.out; echo "  layers $n update error median, 99.9%, max: $(grep '^U' w/st_$n.err | awk '{print $2}' | sort -g | awk '{a[NR]=$1}END{print a[int(NR/2)],a[int(.999*NR)],a[NR],NR}')" ) > w/st_$n.txt
6 exact -0.59961784
w/st_6.out sign 0.7208 E -0.59959(0.00007 walkers)(0.00008 bins) S2 0.655 simple 0.00000(0.00000) bins 373506 kurt 3.6
  layers 6 update error median, 99.9%, max: 1.336e-12 5.343e-10 1.466e-08 373506
10 exact -0.61010981
w/st_10.out sign 0.4343 E -0.61011(0.00025 walkers)(0.00019 bins) S2 0.604 simple 0.00000(0.00000) bins 239195 kurt 3.7
  layers 10 update error median, 99.9%, max: 8.214e-10 1.866e-06 9.858e-05 239195
13 exact -0.61691999
w/st_13.out sign 0.2352 E -0.61691(0.00054 walkers)(0.00036 bins) S2 0.619 simple 0.00000(0.00000) bins 184279 kurt 3.6
  layers 13 update error median, 99.9%, max: 2.253e-07 1.461e-03 9.891e-02 184279
16 exact -0.60039122
w/st_16.out sign 0.1435 E -0.60210(0.00056 walkers)(0.00061 bins) S2 0.681 simple 0.00000(0.00000) bins 151773 kurt 3.8
  layers 16 update error median, 99.9%, max: 3.186e-05 5.004e-01 1.000e+09 151773
````

### TOOL RESULT  2026-12-27T00:05:29

````
1 5 jack walkers 0.000080 {'s1': 4.6e-05, 's2': 5.1e-05, 's3': 5.5e-05}
2 7 jack walkers 0.000014 {'s1': 4.8e-05, 's2': 4.2e-05, 's3': 1.4e-05}
3 3 jack walkers 0.000275 {'s1': 0.000432, 's2': 0.000356, 's3': 0.000274}
4 21 jack walkers 0.000109 {'s1': 8.2e-05, 's2': 8.8e-05, 's3': 0.000105}
5 27 jack walkers 0.000126 {'s1': 0.000125, 's2': 0.000129, 's3': 0.000126}
inverse variance weights is -0.69971(9). This is not used for the headline bound.


## 7. Estimate of $E_0$ (not a theorem)

Let $E_1$ and $E_5$ be the energies of F1 and F5. The two states differ only in the length of the last stage (.09 and .5). Put
$$r=\frac{E_5-E_0}{E_1-E_5}.$$
On small lattices everything is computed exactly, with six plain steps of .12 on a mean-field determinant (staggered field 0, .2 or .4) followed by the same
last stages. The six lattices of the checker give 18 values of $r$. A seventh lattice, 2 x 6 with 5 + 5 electrons, gave 2.22 to 2.52 and is left out of the
checker because it is slow. For 8 x 8 we take $E_0=E_5-r(E_1-E_5)$ with the median of the 18 values. The whole range of $r$ is the systematic range. The
errors of $E_1$ and $E_5$ give the statistical error. The assumption is that $r$ for 8 x 8 lies in the range seen on the small lattices. This is
not proved. Gaps are smaller on a larger lattice, which favours large $r$, so the lower end of the range is the less safe one.

**Result.** The gain from F1 to F5 is .00109. The median ratio is 1.38 and the range is .30 to 4.96. This gives $E_0=-0.7013$, statistical error 0.0004, systematic range
-0.7052 to -0.7000 (rounded outward).
12:**Comparison.** Published energies of the same lattice are -0.69928(3) (tensor network states, arXiv 2502.13454), -0.69952 without an error bar
34:3. A second sampler, written in numpy with a different estimator, gives the same energies within the errors.
58:## What stays open
````

### TOOL CALL Bash  2026-12-27T00:06:02

````
command:
cd /WORK/PC-8300012; python3 -I - <<'E'
import numpy as np
L=open('w/conf.txt').read().split('\n')[:-1]
with open('out/runs/F5_configs.txt','w') as h:
    for l in L: a,b,c=l.split();h.write('%s %s %0416x\n'%(a,b,int(c,2)))
R={}
import glob
for f in glob.glob('w/hp.[0-9]*'):
    for l in open(f):
        q=l.split()
        if len(q)==7 and q[1] in('True','False'): R[int(q[0])]=q
with open('out/runs/rounding_F5.txt','w') as h:
    h.write('# configuration, sign of C++ right, sign of numpy right, local energy (total) with 60 digits, error per site C++, error per site numpy\n')
    for k in sorted(R): h.write(' '.join(R[k][:6])+'\n')
print(len(L),len(R))
hp=open('w/hp.py').read()
p='out/verify.py';t=open(p).read()
def r(a,b,c=1):
    global t
    assert t.count(a)==c,(a,t.count(a)); t=t.replace(a,b)
r("import time, hashlib\n","import time, hashlib\nfrom fractions import Fraction\nimport mpmath as mp\n")
r("This file is written in numpy only. It shares","This file needs numpy and mpmath. Every random run has a fixed seed and a fixed number of sweeps, so the output is the same on every run\non one machine. Times go to stderr. It shares")
r("        python3 -I verify.py remeasure STATE SECONDS SEED OUT     longer independent measurement of a stored state","        python3 -I verify.py remeasure STATE SECONDS SEED OUT     longer independent measurement of a stored state\n        python3 -I verify.py rounding FIRST STEP                  high-precision check of the stored F5 configurations FIRST, FIRST+STEP, ...")
i=t.index("def remeasure(");j=t.index("# ---",i)
t=t[:i]+'''def remeasure(s, seed, sweeps=None, seconds=None, nw=20, therm=40, out=None):
    """Independent measurement. Stops after a number of sweeps (reproducible) or of seconds. Returns blocks of (sum sign, sum sign*e), 5 sweeps per block."""
    w = Walkers(s, nw, seed); [w.sweep(False) for _ in range(therm)]; t0 = time.time(); B = []; cur = []; n = 0
    while (n < sweeps if sweeps else time.time()-t0 < seconds):
        o = w.sweep(); n += 1; cur.append([sum(q[0].sum() for q in o)/len(o)/nw, sum((q[0]*q[2]).sum() for q in o)/len(o)/nw/s.N])
        if len(cur) == 5:
            B.append(np.mean(cur, 0)); cur = []
            if out: open(out, 'a').write('%.10g %.10g\\n' % tuple(B[-1]))
    return np.array(B)
'''+t[j:]
r("# ---------------------------------------------------------------- production data",hp+'''def rounding(first, step):
    """Stored F5 configurations: C++ sign and local energy (from its updated matrices) against 60-digit arithmetic and plain float64."""
    s = load(5); h = HP(s); L = open(os.path.join(HERE, 'runs', 'F5_configs.txt')).read().split('\\n')[:-1]; out = []
    for j in range(first, len(L), step):
        a, b, c = L[j].split(); x = np.array([int(z) for z in bin(int(c, 16))[2:].zfill(2*s.n*64)]).reshape(2*s.n, 64)*2-1
        q, e = h.energy(x); qf, ef = float_energy(s, x); out.append((j, int(a) == q and qf == q, e/64, (float(b)-e)/64, (ef-e)/64))
    return out, h.res
# ---------------------------------------------------------------- production data''')
r("    # third error: spread of the walkers, weighted by the denominators\n","    # third error: delete-one jackknife over the independent walkers\n")
r("; r = wk[:, 1]-E*wk[:, 0]; s3 = math.sqrt(len(wk)/(len(wk)-1)*(r**2).sum())/wk[:, 0].sum()","; s3 = ratio(wk)[1]")
r("spread of walkers %.5f","walkers %.5f")
r("print('   [%.0f s]' % (time.time()-t0), flush=True)","print('   [%.0f s]' % (time.time()-t0), file=sys.stderr, flush=True)")
r("TAILS[1], .3, 0, 11), 12)","TAILS[1], .3, 0, 11), 900)");r("TAILS[4], .3, 0, 12), 25)","TAILS[4], .3, 0, 12), 800)");r("for a, sec in (((2, 3","for a, sweeps in (((2, 3");r("remeasure(s, sec, 5, nw=100)","remeasure(s, 5, sweeps, nw=100)")
r("for k, sec in ((1, 120), (HEAD, 90)):","for k, sweeps in ((1, 280),):");r("remeasure(load(k), sec, 20261226+k)","remeasure(load(k), 20261226+k, sweeps)")
r("remeasure(w, 45, 99)","remeasure(w, 99, 90)")
r("    print('ALL CLAIMS PASS'","""    print('Claim 6. Rounding errors of the production sampler on F5 are far below the statistical error.')
    o, res = rounding(0, 40); m = max(abs(q[3]) for q in o); full = [q.split() for q in open(os.path.join(HERE, 'runs', 'rounding_F5.txt')) if q[0] != '#']
    print('   %d configurations sampled by the C++ program, recomputed here with 60 digits (residual of the orbitals %.0e)' % (len(o), res))
    print('   signs right: %s, largest error of the local energy per site: C++ %.1e, numpy %.1e' % (all(q[1] for q in o), m, max(abs(q[4]) for q in o)))
    fm = max(abs(float(q[4])) for q in full); fa = sum(float(q[4]) for q in full)/len(full); same = all(abs(float(full[q[0]][3])/64-q[2]) < 1e-7 for q in o)
    print('   stored result of all %d configurations: largest C++ error %.1e, mean %.1e, agrees with this run: %s' % (len(full), fm, fa, same))
    claim(6, all(q[1] for q in o) and m < 1e-6 and fm < 1e-6 and same and all(q[1] == q[2] == 'True' for q in full), 'all signs right, all errors below 1e-6 per site, against a standard error of %.1e' % S[HEAD]['err']); tick()
    print('ALL CLAIMS PASS'""")
r("remeasure(State(open(sys.argv[2]).read()), float(sys.argv[3]), int(sys.argv[4]), out=sys.argv[5])","remeasure(State(open(sys.argv[2]).read()), int(sys.argv[4]), seconds=float(sys.argv[3]), out=sys.argv[5])\n    elif len(sys.argv) > 1 and sys.argv[1] == 'rounding': [print('%d %s %.9f %.2e %.2e' % q) for q in rounding(int(sys.argv[2]), int(sys.argv[3]))[0]]")
open(p,'w').write(t)
E
export OPENBLAS_NUM_THREADS=1; timeout 90 python3 -I w/fill.py | tail -14; cd out; for i in 1 2; do (python3 -I verify.py > ../w/vf$i.txt 2> ../w/vf$i.err; echo $? > ../w/vf$i.exit) & done; sleep 5; tail -3 ../w/vf1.err
````

### TOOL RESULT  2026-12-27T00:06:30

````
438 438
EREP = {1: -0.698674, 2: -0.699099, 3: -0.698670, 4: -0.699668, 5: -0.699765}; ERRMAX = {1: 0.00009, 2: 0.00005, 3: 0.00044, 4: 0.00011, 5: 0.00013}; BOUND = -0.69950; E0REP = (-0.7013, 0.0004, -0.7052, -0.7000)
| state | layers | last stage | sign | samples | energy per site | standard error | two standard errors above |
|---|---|---|---|---|---|---|---|
| F1 | 9 | 0.09 | 0.525 | 4e+07 | -0.69867 | 0.00009 | -0.69851 |
| F2 | 10 | 0.18 | 0.369 | 6.8e+07 | -0.69910 | 0.00005 | -0.69900 |
| F3 | 11 | 0.28 | 0.231 | 2.3e+06 | -0.69867 | 0.00044 | -0.69780 |
| F4 | 12 | 0.38 | 0.136 | 1.7e+08 | -0.69967 | 0.00011 | -0.69944 |
| F5 | 13 | 0.50 | 0.067 | 3.1e+08 | -0.69976 | 0.00013 | -0.69950 |

s1 s2 s3 [(4.6e-05, 5.1e-05, 8e-05), (4.8e-05, 4.2e-05, 1.4e-05), (0.000432, 0.000356, 0.000275), (8.2e-05, 8.8e-05, 0.000109), (0.000125, 0.000129, 0.000126)]
ratios 1.38 0.30 4.96 gain 0.00109 E0 -0.7013 stat 0.0003 lo -0.7052 hi -0.7001
````

### TOOL CALL Bash  2026-12-27T00:07:01

````
command:
cd /WORK/PC-8300012; mkdir -p out/runs/stress; cp w/st_6.par w/st_10.par w/st_13.par w/st_16.par out/runs/stress/
Q=$(cat w/chk5.err w/chk5b.err | grep -E '^U [0-9.e+-]+$' | awk '{print $2}' | sort -g | awk '{a[NR]=$1;s+=$1}END{print NR,a[int(NR/2)],a[int(.99*NR)],a[int(.999*NR)],a[NR],s/NR}'); echo $Q
awk '$2>1e-4 && /^U [0-9.e+-]+$/' w/chk5.err w/chk5b.err | wc -l
echo "# F5, relative update error of the Green function: checks, median, 99 percent, 99.9 percent, maximum, mean
$Q" > out/runs/update_error_F5.txt
{ echo "# 4x3 sites, 5+5 electrons, strong layers (g from .8 to 1.6). Exact energy per site and production sampler (6 walkers, 40 s)"; for n in 6 10 13 16; do sed 's#w/##;s/ S2.*bins/ bins/;s/simple.*//' w/st_$n.txt; done; } > out/runs/stress/results.txt; head -8 out/runs/stress/results.txt
sed "s#open('w/st_%d.par'%n#open('runs/stress/st_%d.par'%n#;s#__file__='out/verify.py'#__file__='verify.py'#;1i # run inside the main folder: python3 -I src/stress.py LAYERS SEED (seed = layers in our runs). Writes a strong 4x3 state and prints its exact energy." w/stress.py > out/src/stress.py; head -3 out/src/stress.py | cut -c1-200
python3 -I - <<'E'
def ed(p,L):
    t=open(p).read()
    for a,b in L:
        assert t.count(a)==1,(p,a,t.count(a)); t=t.replace(a,b)
    open(p,'w').write(t)
Q=open('out/runs/update_error_F5.txt').read().split('\n')[1].split()
meth='''**The method is not new.** Variational projector Monte Carlo (arXiv 2612.03996) and variational auxiliary field Monte Carlo (arXiv 2101.07045) are
published. Public DMRG scripts for this lattice reach -0.69840 (github.com/hczhai/2d-hubbard-dmrg-2024). A tensor network paper with D = 40 (arXiv 2612.39653)
says that its energy matches the neural value, with the digits only in a figure. New here are the stored state, its error bar and the runnable code.'''
row=('| F1 | 9 | 0.09 | 0.525 | 4e+07 | -0.69867 | 0.00006 | -0.69856 |','| F1 | 9 | 0.09 | 0.525 | 4e+07 | -0.69867 | 0.00009 | -0.69851 |')
row4=('| F4 | 12 | 0.38 | 0.136 | 1.7e+08 | -0.69967 | 0.00011 | -0.69945 |','| F4 | 12 | 0.38 | 0.136 | 1.7e+08 | -0.69967 | 0.00011 | -0.69944 |')
ed('out/README.md',[row,row4,
("bound is E0 <= -0.69950 at two standard errors.","bound is E0 <= -0.69950 at two standard errors. Our error bar is 4.3 times the published 0.00003 of the tensor network value. The confidence level is\nnominal, because 27 walkers fix the error itself only to about 14 percent."),
("Its lower bound is a different result.","Its lower bound is a different result.\n\n"+meth),
("3. A second sampler, written in numpy with a different estimator, gives the same energies within the errors.","""3. A second sampler, written in numpy with a different estimator, agrees within its own errors: F1 -0.69855(17), F4 -0.7010(38), F5 -0.7029(19). For F5 this
   is a check at the level of 0.002 only. At the level of 0.0001 the F5 value rests on the C++ sampler alone."""),
("5. Wrong inputs are rejected (a field strength that is off by 2 percent, and a damaged state).","""5. Wrong inputs are rejected (a field strength that is off by 2 percent, and a damaged state).
6. Rounding errors of the C++ sampler on F5 are harmless. In 438 sampled configurations, recomputed with 60 digits, all signs are right and the local energy
   per site is off by at most 6.8e-8. The checker recomputes 11 of them.

F5 was added after the data of F4 had been seen, and it was named the headline state before its own run. F4 = -0.69967(11) supports the same conclusion on
its own."""),
("# all claims, one core, about 7 minutes, numpy only","# all claims, one core, 6 to 8 minutes, numpy and mpmath"),
("It is written for processors with AVX-512 and is slower on others.","""It is written for processors with AVX-512 and is slower on others.
**Range of validity.** The sampler multiplies the layers without stabilisation. This is safe for F1 to F5. It is not safe for much deeper or stronger layers: on a 4 x 3
test with 16 layers of g between .8 and 1.6 the energy came out 0.0017 too low, which would break the upper bound. The program prints a warning when an update
error exceeds 1e-4. Compile with -DCHECK to see all update errors. Do not trust runs in which they reach 1e-2."""),
("The quoted F5 error used 135 core hours.","The quoted F5 error used 135 core hours, so a rerun\nconfirms F5 to 0.001 in about two core hours and to 0.00013 only at the full cost."),
("- The exact E0 is not known. Our estimate rests on small-lattice ratios.","- The exact E0 is not known. Our estimate rests on 18 small-lattice ratios that spread by a factor of 16, so it is a rough guide."),
("- `src/fast.cpp` (production)","- `runs/F5_configs.txt`, `runs/rounding_F5.txt`, `runs/update_error_F5.txt`, `runs/stress/`: the rounding tests. `src/stress.py` makes the stress states.\n- `src/fast.cpp` (production)")])
t=open('out/proof.md').read();i=t.index('Rounding: all operations');j=t.index('**Errors.** Each row')
t=t[:i]+f'''**Rounding.** All operations are in double precision and the layers are multiplied without stabilisation. This was tested on F5 in three ways.

- Once per bin the program compares the updated Green function with a fresh one. In {Q[0]} such checks (`runs/update_error_F5.txt`) the relative difference
  has median {Q[1]}, 99 percent point {Q[2]}, 99.9 percent point {Q[3]} and maximum {Q[4]}. The production run warns above $10^{{-4}}$. One of the 27
  walkers did so, with a largest value of $1.1\\cdot10^{{-4}}$. Without this walker the F5 energy is -0.69980(13).
- 438 configurations sampled by the C++ program were stored with their sign and local energy, taken from the updated matrices. `verify.py` contains an
  independent evaluation with 200 binary digits, including the orbitals, the exponentials $e^{{-K}}$ and the constants $a$. All 438 signs agree. The local
  energy per site differs by at most $6.8\\cdot10^{{-8}}$, and by $1.9\\cdot10^{{-10}}$ on average. The standard error of F5 is $1.3\\cdot10^{{-4}}$.
- The method has a limit. On 4 x 3 sites with 5 + 5 electrons and strong random layers ($g$ from .8 to 1.6) the sampler was compared with exact many-body energies
  (`runs/stress/`):

| layers | exact | sampler | sign | median update error | largest update error |
|---|---|---|---|---|---|
| 6 | -0.599618 | -0.59959(8) | 0.72 | 1.4e-12 | 1.5e-8 |
| 10 | -0.610110 | -0.61011(25) | 0.43 | 8.3e-10 | 9.9e-5 |
| 13 | -0.616920 | -0.61691(54) | 0.24 | 2.3e-7 | 9.9e-2 |
| 16 | -0.600391 | -0.60210(61) | 0.14 | 3.2e-5 | sign errors |

With 16 such layers the result is too low by 2.8 standard errors, so rounding can break the upper bound there. The update errors show the failure.
Deeper or stronger layers than those of F5 need a stabilised product.

'''+t[j:]
for a,b in [row,row4,("and the spread between independent walkers. The\nlargest","and a delete-one jackknife over the independent walkers. The\nlargest"),
 ("F5 was named the headline state before its production run started.","F5 was added after the data of F4 had been seen. It was named the headline state before its own production run started, so no choice among outcomes was made.\nF4 alone supports the same conclusion."),
 ("certified inequality.\n","certified inequality.\nThe level is nominal: 27 walkers determine the standard error only to about $1/\\sqrt{52}$, which is 14 percent.\n"),
 ("**Result.** The gain","The ratios spread by a factor of 16, so the estimate is a rough guide.\n\n**Result.** The gain")]:
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
t=t.rstrip()+'\n\n## 8. Relation to earlier work\n\n'+meth.replace('**The method is not new.** ','The method is not new. ')+'''
The published tensor network value -0.69928(3) (arXiv 2502.13454) has an error bar that is 4.3 times smaller than ours. The published neural value -0.69952
(arXiv 2507.02644) has no error bar.
'''
open('out/proof.md','w').write(t)
E
grep -n '@@\|1\.3\.*cdot' out/proof.md | head -4; ls w/vf*.exit; tail -2 w/vf1.err
````

### TOOL RESULT  2026-12-27T00:07:01

````
215506 7.831e-08 2.992e-06 1.111e-05 3.616e-04 2.64398e-07
3
# 4x3 sites, 5+5 electrons, strong layers (g from .8 to 1.6). Exact energy per site and production sampler (6 walkers, 40 s)
6 exact -0.59961784
st_6.out sign 0.7208 E -0.59959(0.00007 walkers)(0.00008 bins) bins 373506 kurt 3.6
  layers 6 update error median, 99.9%, max: 1.336e-12 5.343e-10 1.466e-08 373506
10 exact -0.61010981
st_10.out sign 0.4343 E -0.61011(0.00025 walkers)(0.00019 bins) bins 239195 kurt 3.7
  layers 10 update error median, 99.9%, max: 8.214e-10 1.866e-06 9.858e-05 239195
13 exact -0.61691999
# run inside the main folder: python3 -I src/stress.py LAYERS SEED (seed = layers in our runs). Writes a strong 4x3 state and prints its exact energy.
import sys;n=int(sys.argv[1]);sd=int(sys.argv[2]);sys.argv=['x'];__name__='v';__file__='verify.py';exec(open(__file__).read())
r=np.random.default_rng(sd);N=12;s0=make_state(4,3,5,8.,[.15]*n,.3,0);rows=[]
ls: cannot access 'w/vf*.exit': No such file or directory
````

### TOOL CALL Bash  2026-12-27T00:07:15

````
command:
cd /WORK/PC-8300012; python3 -I - <<'E'
import json
p='out/summary.json';d=json.load(open(p))
d['result']="For the 8x8 Hubbard lattice with open edges, $t=1$, $U=8$ and 28 electrons of each spin, a fully stored variational state (a text file with 13 layers) has the energy per site -0.69976 with standard error 0.00013. The sampled quantity is the exact energy of the stored state, with no time-step error, so it bounds the ground-state energy from above: $E_0 \\le -0.69950$ at two (nominal) standard errors. This lies 3.6 combined standard errors below the tensor network value -0.69928(3), whose error bar is 4.3 times smaller, and agrees with the neural-state value -0.69952, which has no published error bar. It is a reproduction at the level of the best published energy, and no new record is claimed. Four shorter states give -0.69867(9), -0.69910(5), -0.69867(44) and -0.69967(11). An independent numpy sampler agrees, for the headline state only at the level of 0.002, so at the level of 0.0001 that value rests on the C++ sampler. Rounding errors were measured on 438 sampled configurations with 60-digit arithmetic and are below 1e-7 per site. A rough estimate of the true ground-state energy from exact small-lattice ratios is -0.7013, with statistical error 0.0004 and a systematic range from -0.7052 to -0.7000, and it is not a theorem."
d['checker_note']="verify.py checks the method against exact many-body results on small lattices, recomputes all energies from the raw bins, measures one 8x8 state again with an independent numpy sampler, compares the stored longer numpy runs, recomputes the E0 estimate, rejects two wrong inputs and recomputes 11 sampled configurations of the headline state with 60 digits. It uses one core, fixed seeds and fixed numbers of sweeps, and runs for 6 to 8 minutes."
d['software']="Python 3.12.9, numpy 2.3.4, mpmath @MP@, g++ 11.4.0, OpenBLAS"
import mpmath;d['software']=d['software'].replace('@MP@',mpmath.__version__)
n=d['notes'];n[2]="F5 was added after the F4 data had been seen and was named the headline state before its own production run. F4 = -0.69967(11) supports the same conclusion on its own. The six optimised layers come from separate earlier runs."
n.insert(3,"Range of validity: the C++ sampler multiplies the layers without stabilisation. This is harmless for the stored states. In a 4x3 test with 16 much stronger layers the energy came out 0.0017 too low, and the printed update errors showed the failure.")
n.insert(4,"Cost of a rerun: F5 to 0.001 in about two core hours, to 0.00013 in about 135 core hours. The standard error itself is known to about 14 percent (27 walkers).")
i=[k for k,x in enumerate(n) if x.startswith('Closest earlier method')][0];n[i]="The method is not new: variational projector Monte Carlo (arXiv 2612.03996) and variational auxiliary field Monte Carlo (arXiv 2101.07045). Public DMRG scripts for this lattice reach -0.69840. New here: a stored state for this open lattice, an error bar, runnable code, and a rough estimate of E0 with separate errors."
import re;print(len(re.split(r'(?<=[.])\s+(?=[A-Z])',d['result'])),len(d['title']))
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
E
(cd out && timeout 60 python3 -I src/stress.py 10 10 && cmp runs/stress/st_10.par ../w/st_10.par && echo stress same)
rm -rf out/__pycache__; ls -la out/runs | wc -l; tail -1 w/vf1.err; cat w/vf1.txt | tail -12 | cut -c1-170; date -u
````

### TOOL RESULT  2026-12-27T00:07:19

````
8 101
10 exact -0.61010981
stress same
24
   [38 s]
   5x1, 2+2 electrons, random parameters: full Fock space -1.386851410384, sum over all fields -1.386851410384, exact ground state -2.725713
   2x3, 3+3 electrons, random parameters: full Fock space 1.107170483933, sum over all fields 1.107170483933, exact ground state -2.177794
   2x3, 6 layers: Fock space -0.574855, numpy sampler -0.572473(0.003016), 0.8 sigma, per site
   2x4, 12 layers: Fock space -0.512831, numpy sampler -0.504848(0.003406), 2.3 sigma, per site
CLAIM 1: PASS  largest difference between the two exact evaluations 3.1e-16, sampler within 4 sigma
Claim 2. Energies per site of the five stored states from the raw bins.
   F1:  9 layers, E = -0.69867 +- 0.00008  (single bins 0.00005, blocks of 10 bins 0.00005, walkers 0.00008), sign 0.5254, 5 walkers, 3.95e+07 samples, orbital gap of the
   F2: 10 layers, E = -0.69910 +- 0.00005  (single bins 0.00005, blocks of 10 bins 0.00004, walkers 0.00001), sign 0.3690, 7 walkers, 6.82e+07 samples, orbital gap of the
   F3: 11 layers, E = -0.69867 +- 0.00043  (single bins 0.00043, blocks of 10 bins 0.00036, walkers 0.00027), sign 0.2306, 3 walkers, 2.3e+06 samples, orbital gap of the 
   F4: 12 layers, E = -0.69967 +- 0.00011  (single bins 0.00008, blocks of 10 bins 0.00009, walkers 0.00011), sign 0.1356, 21 walkers, 1.72e+08 samples, orbital gap of th
   F5: 13 layers, E = -0.69976 +- 0.00013  (single bins 0.00013, blocks of 10 bins 0.00013, walkers 0.00013), sign 0.0674, 27 walkers, 3.09e+08 samples, orbital gap of th
CLAIM 2: PASS  F5: E + 2 standard errors = -0.69951 <= -0.69950
Sun Dec 27 00:07:19 UTC 2026
````

### TOOL CALL Bash  2026-12-27T00:07:28

````
command:
cd /WORK/PC-8300012; cat >> out/log.md <<'E'

## 2026-12-27 00:00 to 00:15 UTC. Changes after the report
- Rounding of the C++ sampler tested on F5 with a -DCHECK build (the default build is bit-identical to the production program): 215506 update checks, median 7.8e-8,
  99.9 percent point 1.1e-5, largest 3.6e-4. 438 sampled configurations recomputed with 60 digits: all signs right, largest error 6.8e-8 per site, mean 1.9e-10.
  A first dump was lost because the parallel processes mixed their output. The dump now writes whole lines.
- Stress test on 4x3 sites with strong layers: no bias at 6, 10 and 13 layers. At 16 layers the energy is 0.0017 too low (2.8 standard errors) and the update errors
  are of order one. The range of validity is now stated in README and proof.
- `verify.py`: fixed numbers of sweeps and fixed seeds, times to stderr, new claim 6 (rounding). The in-run numpy measurement of F5 was removed. Its error was 0.033, so it had
  no power. The stored numpy run (error 0.0019) stays.
- The walker error is now a delete-one jackknife. F1 changes from .00006 to .00009 (.0000804 rounded up). The other errors do not change.
- Texts: size of the numpy check for F5, error bar 4.3 times the published one, nominal confidence level, published methods and DMRG scripts named, order of the F4 and F5 runs,
  E0 called a rough estimate.
E
grep -rn -i -E "user|8300012|notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|w/" out --include=*.md --include=*.py --include=*.json --include=*.cpp --include=*.txt | cut -c1-140 | head; grep -n ';' out/*.md out/summary.json | head -3; for i in $(seq 18); do [ -f w/vf2.exit ] && [ -f w/vf1.exit ] && break; sleep 5; done; tail -1 w/vf1.err; ls w/vf*.exit
````

### TOOL RESULT  2026-12-27T00:08:58

````
Exit code 2
out/verify.py:122:        o = w.sweep(); n += 1; cur.append([sum(q[0].sum() for q in o)/len(o)/nw, sum((q[0]*q[2]).sum() for q in o)/len(o)/
out/verify.py:156:        old = e; be.append(np.linalg.norm(w)); V.append(w/be[-1])
   [38 s]
ls: cannot access 'w/vf*.exit': No such file or directory
````

### TOOL CALL Bash  2026-12-27T00:09:01

````
command:
cd /WORK/PC-8300012; for i in $(seq 11); do [ -f w/vf1.exit ] && break; sleep 5; done; date -u; ps -u $USER -o etime,time,args | grep 'verify.py' | grep -v grep; tail -n +18 w/vf1.txt | cut -c1-170; cat w/vf1.err
````

### TOOL RESULT  2026-12-27T00:09:56

````
Sun Dec 27 00:09:56 UTC 2026
[a process line showing the harness shell wrapper was removed]
[a process line showing the harness shell wrapper was removed]
      03:31 00:03:30 python3 -I verify.py
      03:31 00:03:30 python3 -I verify.py
[a process line showing the harness shell wrapper was removed]
      01:04 00:01:04 python3 -I verify.py
   F1 in this run: -0.6958(0.0029) against -0.69867, 1.0 sigma
   F1 stored longer numpy run: -0.69855(0.00017) against -0.69867, 0.7 sigma
   F4 stored longer numpy run: -0.70104(0.00379) against -0.69967, -0.4 sigma
   F5 stored longer numpy run: -0.70289(0.00190) against -0.69976, -1.6 sigma
CLAIM 3: PASS  all comparisons within 4 sigma
Claim 4. Estimate of E0 from the gain between F1 and F5 and exact small-lattice ratios.
   2x4, 3+3: E0 = -0.718758, ratios 2.14 1.82 1.56
   3x3, 4+4: E0 = -0.560139, ratios 1.57 4.64 4.96
   2x5, 4+4: E0 = -0.682856, ratios 1.07 1.12 1.19
   2x5, 3+3: E0 = -0.840382, ratios 0.72 0.68 0.63
   3x3, 3+3: E0 = -0.841340, ratios 0.30 0.31 0.31
   [38 s]
   [38 s]
   [188 s]
````

## ASSISTANT  2026-12-27T00:09:59

Claim 3 passes too. That oversized printout came from a careless process listing, which I will not repeat. About 100 seconds of the check remain.

### TOOL CALL Bash  2026-12-27T00:10:01

````
command:
cd /WORK/PC-8300012; for i in $(seq 23); do [ -f w/vf1.exit ] && [ -f w/vf2.exit ] && break; sleep 5; done; tail -n +29 w/vf1.txt | cut -c1-190; cat w/vf?.exit; tail -1 w/vf1.err; cmp w/vf1.txt w/vf2.txt && echo identical
````

### TOOL CALL Bash  2026-12-27T00:10:02

````
command:
cd /WORK/PC-8300012; python3 -I /TOOLS/list_issues.py PC-4354 | grep -i -E "H11|issue\(s\)" | cut -c1-160; sed -n 8,34p out/README.md; grep -n "deterministic\|same on every" out/README.md | head -3
````

### TOOL RESULT  2026-12-27T00:11:06

````
3x4, 5+5: E0 = -0.668990, ratios 1.77 2.05 2.24
   gain F1 to F5 0.00109, ratio median 1.38, range 0.30 to 4.96
CLAIM 4: PASS  E0 = -0.7013, statistical error 0.0003, systematic range -0.7052 to -0.7001
Claim 5. Negative controls. Wrong inputs must be rejected.
   field strength wrong by 2 percent: exact check rejects it: True
   F1 with a damaged last layer: -0.6171(0.0072), 11.4 sigma away from F1, rejected: True
CLAIM 5: PASS  both wrong inputs are rejected
Claim 6. Rounding errors of the production sampler on F5 are far below the statistical error.
   11 configurations sampled by the C++ program, recomputed here with 60 digits (residual of the orbitals 3e-59)
   signs right: True, largest error of the local energy per site: C++ 1.5e-08, numpy 9.8e-10
   stored result of all 438 configurations: largest C++ error 6.7e-08, mean 1.9e-10, agrees with this run: True
CLAIM 6: PASS  all signs right, all errors below 1e-6 per site, against a standard error of 1.3e-04
ALL CLAIMS PASS
0
0
   [278 s]
identical
````

### TOOL RESULT  2026-12-27T00:11:07

````
[PC-4354] Solution: H11, reproducible 8×8 OBC Hubbard VMC+Lanczos energy −0.68517(64) and certified lower bound ≥ −0.954529 (partial result)
30 issue(s) name PC-4354

This is a sampled energy of an exactly defined state, so it is an upper bound on the ground-state energy up to the statistical error. The headline
bound is E0 <= -0.69950 at two standard errors. Our error bar is 4.3 times the published 0.00003 of the tensor network value. The confidence level is
nominal, because 27 walkers fix the error itself only to about 14 percent.

**Comparison.** Published energies of the same lattice are -0.69928(3) (tensor network states, arXiv 2502.13454), -0.69952 without an error bar
(neural state, arXiv 2507.02644) and -0.69840 (DMRG, arXiv 2502.13454). F5 lies 3.6 combined standard errors below the tensor network
value. It agrees with the neural value: F5 is lower by 0.00024, which is 1.9 standard errors. So this is a reproduction at the level of the best
published energy. We do not claim a new record. The DMRG extrapolation -0.70449(129) is an estimate and not a bound. A public post on this block
(issue 9295, partial result) has -0.68517(64) and a certified lower bound -0.954529. Our energy is 0.0145 lower. Its lower bound is a different result.

**The method is not new.** Variational projector Monte Carlo (arXiv 2612.03996) and variational auxiliary field Monte Carlo (arXiv 2101.07045) are
published. Public DMRG scripts for this lattice reach -0.69840 (github.com/hczhai/2d-hubbard-dmrg-2024). A tensor network paper with D = 40 (arXiv 2612.39653)
says that its energy matches the neural value, with the digits only in a figure. New here are the stored state, its error bar and the runnable code.

| state | layers | last stage | sign | samples | energy per site | standard error | two standard errors above |
|---|---|---|---|---|---|---|---|
| F1 | 9 | 0.09 | 0.525 | 4e+07 | -0.69867 | 0.00009 | -0.69851 |
| F2 | 10 | 0.18 | 0.369 | 6.8e+07 | -0.69910 | 0.00005 | -0.69900 |
| F3 | 11 | 0.28 | 0.231 | 2.3e+06 | -0.69867 | 0.00044 | -0.69780 |
| F4 | 12 | 0.38 | 0.136 | 1.7e+08 | -0.69967 | 0.00011 | -0.69944 |
| F5 | 13 | 0.50 | 0.067 | 3.1e+08 | -0.69976 | 0.00013 | -0.69950 |

Estimate of the true ground-state energy (not a theorem): -0.7013, with a statistical error of 0.0004 and a systematic range from -0.7052 to -0.7000. The DMRG extrapolation -0.70449(129)
lies inside this range.

## Claims
````

### TOOL CALL Bash  2026-12-27T00:11:15

````
command:
cd /WORK/PC-8300012; cp w/vf1.txt out/check_output.txt
python3 -I - <<'E'
import json
def ed(p,a,b):
    t=open(p).read();assert t.count(a)==1,(p,a);open(p,'w').write(t.replace(a,b))
ed('out/README.md','6 to 8 minutes, numpy and mpmath','about 5 minutes, numpy and mpmath, same output on every run')
ed('out/README.md','Estimate of the true ground-state energy (not a theorem)','Rough estimate of the true ground-state energy (not a theorem)')
ed('out/summary.json','runs for 6 to 8 minutes','runs for about 5 minutes')
d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],d['software'],len(d['notes']))
E
cat >> out/log.md <<'E'
- Two full runs of the new `verify.py`: all six claims pass, 278 s, exit code 0, both outputs identical. Saved as `check_output.txt`.
- Public issue search at 00:13 UTC: 30 issues name PC-4354, only issue 9295 names H11. No change.
E
export OPENBLAS_NUM_THREADS=1; (cd out && g++ -O3 -march=native -mprefer-vector-width=512 -ffast-math -DLX=8 -DLY=8 -DNE=28 -o ../w/fastR src/fast.cpp -lopenblas); rm -f w/n3; ./w/fastR out/states/F1.par 1 8 3 5 w/n3 20; head -20 w/n3 | cut -d' ' -f1-9 | md5sum; head -20 w/n2 | cut -d' ' -f1-9 | md5sum
(cd out/states && sha256sum -c --quiet SHA256SUMS && echo states ok); du -sh out; find out -name __pycache__; grep -n ';' out/*.md out/summary.json | head -3; echo "00:15 UTC 12-27: notes_review.md problems 1-8 fixed, verify passes (6 claims), FINAL." >> notes.md; date -u
````

### TOOL RESULT  2026-12-27T00:11:26

````
[setup value] full solution Python 3.12.9, numpy 2.3.4, mpmath 1.4.1, g++ 11.4.0, OpenBLAS 9
316889c4c673db74f4ee1a5f957c761d  -
316889c4c673db74f4ee1a5f957c761d  -
states ok
2.6M	out
Sun Dec 27 00:11:26 UTC 2026
````

### TOOL CALL Bash  2026-12-27T00:11:29

````
command:
cd /WORK/PC-8300012; sed -i 's/2026-12-27 00:00 to 00:15 UTC\./2026-12-27 00:00 to 00:12 UTC./; s/Public issue search at 00:13 UTC/Public issue search at 00:11 UTC/' out/log.md; sed -i 's/^00:15 UTC 12-27/00:11 UTC 12-27/' notes.md; tail -4 out/log.md | cut -c1-120; date -u
````

### TOOL RESULT  2026-12-27T00:11:29

````
- Texts: size of the numpy check for F5, error bar 4.3 times the published one, nominal confidence level, published meth
  E0 called a rough estimate.
- Two full runs of the new `verify.py`: all six claims pass, 278 s, exit code 0, both outputs identical. Saved as `check
- Public issue search at 00:11 UTC: 30 issues name PC-4354, only issue 9295 names H11. No change.
Sun Dec 27 00:11:29 UTC 2026
````

## ASSISTANT  2026-12-27T00:11:31

Done.
