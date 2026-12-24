# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90768. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T22:25:29 to 2026-12-23T22:50:15.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T22:25:29

[Instruction text removed. It starts the work on PC-90768 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T22:25:31

````
command:
cd /WORK/PC-9005738; date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | cut -c1-1500 | head -120; python3 -I /TOOLS/list_issues.py PC-9005738 | cut -c1-300 | head -30

description:
List folder, read plan, check public issues
````

### TOOL RESULT  2026-12-23T22:25:32

````
Wed Dec 23 22:25:32 UTC 2026
.:
total 88
drwxrwxr-x   7 user user  4096 Dec 23 22:25 .
drwxrwxr-x 273 user user 12288 Dec 23 22:24 ..
-rw-rw-r--   1 user user  7647 Dec 23 19:20 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 23 22:24 dl
drwxrwxr-x   2 user user  4096 Dec 23 19:14 input
drwxrwxr-x   2 user user  4096 Dec 23 19:20 out
-rw-rw-r--   1 user user  5582 Dec 23 19:20 notes_plan.md
-rw-rw-r--   1 user user  6944 Dec 23 22:25 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 23 19:19 runs
drwxrwxr-x   2 user user  4096 Dec 23 19:19 scripts

input:
total 52
drwxrwxr-x 2 user user  4096 Dec 23 19:14 .
drwxrwxr-x 7 user user  4096 Dec 23 22:25 ..
-rw-rw-r-- 1 user user     2 Dec 23 19:14 accepted_results.json
-rw-rw-r-- 1 user user  6774 Dec 23 19:14 problem.json
-rw-rw-r-- 1 user user  1648 Dec 23 19:14 proposal_comments.md
-rw-rw-r-- 1 user user 18004 Dec 23 19:14 proposal_issue.md
-rw-rw-r-- 1 user user    69 Dec 23 19:14 related_index.md
-rw-rw-r-- 1 user user     2 Dec 23 19:14 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 19:20 .
drwxrwxr-x 7 user user 4096 Dec 23 22:25 ..
-rw-rw-r-- 1 user user 1372 Dec 23 22:25 log.md
-rw-rw-r-- 1 user user 1738 Dec 23 22:25 sources.md
   73  1013  5582 notes_plan.md
   80  1456  7647 notes_statement.md
   77  1106  6944 notes_literature.md
  230  3575 20173 total
[setup line removed]

## Main target
Theorem to prove: the Task of proposal 5738 is false. There is an explicit model in the stated class (M = 9, nearest-neighbour hopping,
range-1 density-density interaction, mu = 0) that satisfies the bulk-gap hypothesis, has 2 pi sigma_12^bulk = +1, and has
lim_{beta -> inf} limsup_{L -> inf} |G^a_{beta,L}(eta, p_L)| = 0 for every fixed eta > 0, p, a_1, a.
So the displayed inequality fails for every epsilon < 1/(2 pi).

## What counts as settled
The proposal says: "A disproof is one model satisfying the hypothesis for which either lim_L sigma_12(L) does not exist or the displayed
statement fails for some epsilon > 0." It also asks for "an explicit model and a rigorous argument" for the gap on the torus.

## Idea
The hypothesis only sees L x L tori at zero temperature. The Task sends L to infinity first and beta afterwards. Build a model with two
competing phases of exactly equal energy density. Phase A is the Qi-Wu-Zhang Chern insulator at m = 1. Phase B is a stack of critical
SSH chains along x_2, plus free flavours with entropy 4 ln 2 per site. On an L x L torus the finite-size (Casimir) energy of L chains
adds up to a constant, at least pi t/3 = 1.336, so A is the unique gapped ground state for all large L. At every positive temperature B
wins by entropy, so on the cylinder the thermal state is B, where the edge current response vanishes.

## Routes
Route 1 (recommended), the coexistence counterexample. The full model and estimates are in the brief.
1. Label tau_x commutes with H. For fixed labels the rest is free fermions. Routine.
2. Torus: all-A energy is L^2 e_A + O(exp(-cL)), all-B energy is at least L^2 e_A + pi t/3, mixed energy is at least
   L^2 e_A + J - C' - o(1). Routine (exact cotangent sum, Berezin inequality, trace-norm bound for cut bonds).
3. sigma_12(L) is the free Qi-Wu-Zhang value and tends to 1/(2 pi). Known, checked numerically.
4. Peierls estimate: flipping an A-cluster D to B multiplies the weight by at least exp(beta (J-C)|dD| + kappa |D|), kappa clo
[... 3505 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:25:32

````
command:
cd /WORK/PC-9005738; head -c 9000 notes_statement.md; echo; echo =======; head -c 9000 notes_literature.md

description:
Read brief and prior-work notes
````

### TOOL RESULT  2026-12-23T22:25:32

````
# Brief: counterexample to the bulk-edge Task (proposal 5738)

## Exact statement (short form, full text in `input/proposal_issue.md`)
- Cylinder Lambda_L: x_1 in Z/LZ, x_2 in {0..L-1}, open edges. M flavours.
  H_L = sum (a+_x, H(x;y) a-_y) + sum (n_{x,rho} - 1/2) w_{rho rho'}(x,y) (n_{y,rho'} - 1/2), sum over all x, y and all rho, rho'.
- H(x;y)* = H(y;x), w real and symmetric, both x_1-translation invariant, hopping distance <= sqrt 2, w of range R independent of L.
  (H, w) equals a fixed Z^2-invariant pair when R <= x_2, y_2 <= L-1-R, and is arbitrary near the edges.
- Bulk gap: there are Delta_0 > 0 and L_0 such that for all L >= L_0 the torus Hamiltonian H^per_L - mu N has a non-degenerate lowest
  eigenvalue separated by at least Delta_0 (full Fock space).
- sigma_12(L) = (i/L^2) sum_{n != 0} [<O,J_2 n><n,J_1 O> - <O,J_1 n><n,J_2 O>] / (E_n - E_0)^2.
- G^a_{beta,L}(eta,p) = -i int_{-inf}^0 dt e^{eta t} sum_{y_1} e^{-i p y_1} < [ n^{<=a}_{y_1}(t), j^{<=a_1}_{1,0} ] >_{beta,L}.
- Claim to refute: sigma^bulk exists, and for all eps there is a_1*, for all a_1 >= a_1* there is a*, for all a >= a* there is p*, for
  all 0 < |p| < p* there is eta*, for all eta < eta* there is beta*, for all beta >= beta*:
  limsup_{L -> inf, p_L -> p} |G - sigma^bulk| <= eps.
- Success: "one model satisfying the hypothesis for which ... the displayed statement fails for some eps > 0".
  L goes to infinity first, then beta. This order is what the counterexample uses.

## The model (M = 9, mu = 0)
Flavours: label tau (1), Chern c (2), chain d (2), free f (4). tau_x = 0 means A, tau_x = 1 means B.
- c hopping h_c: Qi-Wu-Zhang at m = 1. On-site sigma_z, H(x;x+e_j) = -(sigma_z + i sigma_j)/2. Spectrum in [-3,3], min |E| = 1.
- d hopping h_d along x_2 only: -t (d1+_x d2_x + h.c.) + t (d2+_x d1_{x+e_2} + h.c.). Bands +-2t |sin(k_2/2)|, so ||h_d|| <= 2t.
- t = pi |e_A| / 4, with e_A = - int |E(k)| d^2k/(2 pi)^2 = -1.624122965619, so t = 1.275583194329. This makes e_B = -4t/pi = e_A.
- Couplings: U tau_x n^c_x (U = 4), V (1 - tau_x)(n^d_x + n^f_x) (V = 2t + 1), J sum_{<xy>} (tau_x + tau_y - 2 tau_x tau_y).
- Edge term on the cylinder only: J (1 - tau_x) on rows x_2 = 0 and L-1. It acts like a ghost B row outside each edge.
- No hopping for tau and f. All couplings are two-body density-density plus on-site potentials. Rewriting in the (n - 1/2) form shifts
  on-site potentials and a constant. Near the edges the on-site terms are adjusted, which the class allows.
- J: the probe used J = 20. Anything above C = 2 + 2t + (1 - 2/pi) t/2 = 4.783 should do.

## Proof outline (each step still has to be written in full)
All tau_x commute with H. For labels s the other flavours are free, with h_c + U 1_B, h_d + V 1_A, V 1_A.
Cutting tools. For one-body h, h': |ln Z(h) - ln Z(h')| <= beta ||h - h'||_1, and half of that for a traceless difference, since the
Fermi function lies in [0,1]. A cut c bond has trace norm 2 (T_j has rank 1 and norm 1), cost 1. A cut d bond costs t.
Berezin: for a projection 1_D and convex phi, Tr phi(1_D h 1_D) <= Tr 1_D phi(h) 1_D. With phi = negative part this gives
E(D) >= |D| e with no boundary term. With phi = ln(1 + e^{-beta x}) it gives ln Z(D) <= |D| p(beta).

1. Gap on the torus.
   - All A: c has energy L^2 e_A(L) = L^2 e_A + O(e^{-cL}), unique, gap 1. d and f are empty, with excitation cost >= 1.
   - All B: c is empty since h_c + 4 >= 1. The d energy is exactly -2tL cot(pi/(2L)) >= L^2 e_A + pi t/3, from cot x <= 1/x - x/3.
     The degeneracy from f and the zero modes does not matter, because every such state is at least pi t/3 - o(1) above.
   - Mixed: cut all walls (cost at most (1 + t) per wall), then Berezin on D_A and D_B with the torus densities.
     E >= L^2 min(e_A(L), e_B(L)) + J - 1 - t.
   - Result: any Delta_0 < 1 works for large L.
2. sigma_12(L): only c carries current in the ground state (d is empty, tau and f do not hop). Free formula, limit +1/(2 pi).
3. Peierls. Let D be the connected A-cluster of x in s an
[... 10599 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:25:35

````
command:
cd /WORK/PC-9005738; fold -s -w 400 input/proposal_issue.md; cat input/proposal_comments.md | head -40; cat out/log.md out/sources.md; ls -la scripts runs dl

description:
Read full proposal and existing logs
````

### TOOL RESULT  2026-12-23T22:25:35

````
# [New problem] Bulk–edge correspondence for interacting Chern insulators beyond weak coupling: does the edge conductance equal the bulk Hall conductance whenever the bulk is gapped?

### Field
Mathematical physics and quantum condensed matter theory; integer quantum Hall effect and Chern insulators, interacting lattice fermions, bulk–edge correspondence

### Statement

**Model.** Units $`\hbar = e = 1`$, so $`e^2/h = 1/(2\pi)`$. For $`L \in \mathbb{N}`$ let $`\Lambda_L := \{x = (x_1, x_2) : x_1 \in \mathbb{Z}/L\mathbb{Z},\ x_2 \in \{0, \ldots, L-1\}\}`$, a cylinder that is periodic in $`x_1`$ and has edges at $`x_2 = 0`$ and $`x_2 = L-1`$. Fix $`M \in \mathbb{N}`$ internal components and let $`a^\pm_{x,\rho}`$ ($`x \in \Lambda_L`$, $`\rho = 1, \ldots, M`$) be 
fermionic creation and annihilation operators with the canonical anticommutation relations on the Fock space over $`\ell^2(\Lambda_L; \mathbb{C}^M)`$. Write $`n_{x,\rho} := a^+_{x,\rho} a^-_{x,\rho}`$, $`n_x := \sum_\rho n_{x,\rho}`$, $`N_L := \sum_x n_x`$ and $`(a_x^+, A\, a_y^-) := \sum_{\rho,\rho'} a^+_{x,\rho} A_{\rho\rho'} a^-_{y,\rho'}`$. Following Mastropietro and Porta [2, Eqs. (2.6), 
(2.11)–(2.13)], the Hamiltonian is

```math
H_L = \sum_{x,y \in \Lambda_L} (a^+_x, H(x;y)\, a^-_y) \;+\; \sum_{x,y \in \Lambda_L} \sum_{\rho,\rho'} \bigl(n_{x,\rho} - \tfrac12\bigr)\, w_{\rho\rho'}(x,y)\, \bigl(n_{y,\rho'} - \tfrac12\bigr).
```

Here $`H(x;y)^* = H(y;x)`$, $`w_{\rho\rho'}(x,y) = w_{\rho'\rho}(y,x) \in \mathbb{R}`$, and both are invariant under $`x_1`$-translations. Hoppings have $`\|x - y\| \le \sqrt2`$ (distance taken periodically in $`x_1`$; longer hoppings are absorbed by enlarging $`M`$, as in [2, (2.13)]). The interaction has a range $`R`$ independent of $`L`$. There are no terms that leave $`\Lambda_L`$ (open 
edges; [2, (2.2), (2.10)] gives the same thing after relabelling rows). In addition, $`(H, w)`$ coincide with a fixed $`\mathbb{Z}^2`$-translation-invariant pair $`(H_{\mathrm{b}}(x-y), w_{\mathrm{b}}(x-y))`$ whenever $`R \le x_2, y_2 \le L-1-R`$. Near the edges they are arbitrary within these constraints. Fix $`\mu \in \mathbb{R}`$. The Gibbs state is $`\langle \cdot \rangle_{\beta,L} := 
\operatorname{Tr}(\,\cdot\, e^{-\beta(H_L - \mu N_L)}) / \operatorname{Tr} e^{-\beta(H_L - \mu N_L)}`$.

*Currents* [2, Eqs. (3.4), (3.8)]. $`j_{(x,y)} := i(a^+_x, H(x;y)\,a^-_y) - i(a^+_y, H(y;x)\,a^-_x)`$ is the particle current from $`x`$ to $`y`$, and

```math
j_{1,x} := j_{(x,x+e_1)} + \tfrac12\bigl(j_{(x,x+e_1-e_2)} + j_{(x,x+e_1+e_2)}\bigr) + \tfrac12\bigl(j_{(x-e_2,x+e_1)} + j_{(x+e_2,x+e_1)}\bigr),
```

with $`j_{2,x}`$ defined analogously (terms with a point outside $`\Lambda_L`$ are zero). For $`b \in \mathbb{N}`$ write $`O^{\le b}_{y_1} := \sum_{x_2 = 0}^{b} O_{(y_1, x_2)}`$.

*Bulk Hall conductance.* Let $`H^{\mathrm{per}}_L`$ be the Hamiltonian of the bulk pair $`(H_{\mathrm{b}}, w_{\mathrm{b}})`$ on the torus $`(\mathbb{Z}/L\mathbb{Z})^2`$, with total currents $`J_i := \sum_{x} j_{i,x}`$. **Hypothesis (bulk gap):** there are $`\Delta_0 > 0`$ and $`L_0`$ such that for all $`L \ge L_0`$, $`H^{\mathrm{per}}_L - \mu N_L`$ has a non-degenerate lowest eigenvalue $`E_0`$, 
with eigenvector $`\Omega_L`$, separated from the rest of the spectrum by at least $`\Delta_0`$. For such $`L`$ define

```math
\sigma_{12}(L) := \frac{i}{L^2} \sum_{n \ne 0} \frac{\langle \Omega_L, J_2 \psi_n\rangle\langle \psi_n, J_1 \Omega_L\rangle - \langle \Omega_L, J_1 \psi_n\rangle\langle \psi_n, J_2 \Omega_L\rangle}{(E_n - E_0)^2},
```

where $`(\psi_n, E_n)_{n \ne 0}`$ are the other eigenpairs. With this sign, $`\sigma_{12}`$ is the Hall conductivity in $`\langle j_1 \rangle = \sigma_{12} E_2`$ for the perturbation $`+\sum_x \phi(x)\, n_x`$ with $`E = -\nabla\phi`$. For free fermions it equals $`-C/(2\pi)`$, with $`C := \frac{i}{2\pi}\int_{\mathbb{T}^2} \operatorname{Tr}\bigl(P[\partial_1 P, \partial_2 P]\bigr)\, d^2k`$ and 
$`P(k)`$ the projection onto the occupied bands of $`H_{\
[... 19807 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:29:30

````
command:
cd /WORK/PC-9005738; mkdir -p out/src out/runs
cat > notes.md <<'E'
# Notes (session start 2026-12-23 22:25 UTC)
Sharpened route 1: M=8 (tau, c x2, d x2, f x3), U=4, V=2t+1, J=8, t=pi|e_A|/4, NO edge term (plain open boundary).
- E^2=1+2(1-c1)(1-c2). Fourier coeffs of |E| in one k are <=0, |g(n)|<=c_n 2^{1-n} (sqrt(5-4cos)=2|1-e^{ik}/2|).
  0<=e_A(L)-e_A<=8 c_L 2^-L/(1-2^-L). Gap >=1 for every L>=3 (pi t/3-1=0.3358).
- Flip: ln Z(s)/Z(s^D) <= -b(J-C)W_D + b t(1-2/pi)F - |D|(3ln2-7e^-b), C=2+2t+t(1-2/pi)=5.0147, F=# full columns<=|D|/L.
- animals through x of size n <= (9/4)(27/4)^n by site percolation p=1/3. 27/4<8.
- b>=5, L>=20b: P(tau_x=0)<=23 exp(-2b(J-C))+ (0.14)^{L^2}.
- Fermi fn <= (1-x/8)^{2n} on [-3,7] for 2n<=3b (8^3<e^7). <n^c_x> <= 3 exp(-0.4 b).
- |G| <= 10 (a1+1) exp(-b/5)/eta for all p,a.
E
for p in python3 /TOOLS/python3; do $p -I -c "import sys,numpy,scipy,mpmath;print(sys.version.split()[0],numpy.__version__,scipy.__version__,mpmath.__version__)"; done
cat > out/src/explore.py <<'E'
import numpy as np, itertools, sys, time
sz=np.array([[1,0],[0,-1]],complex);sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]])
T1=-(sz+1j*sx)/2;T2=-(sz+1j*sy)/2
def eA(L):
    k=2*np.pi*np.arange(L)/L;c=np.cos(k);return -np.sqrt(1+2*np.outer(1-c,1-c)).mean()
e=eA(400);t=np.pi*abs(e)/4;U=4;V=2*t+1;J=8.
def ham(L,torus):
    n=L*L;hc=np.zeros((2*n,2*n),complex);hd=np.zeros((2*n,2*n))
    I=lambda a,b:(a%L)*L+b%L
    bonds=[]
    for a in range(L):
        for b in range(L):
            x=I(a,b);hc[2*x:2*x+2,2*x:2*x+2]+=sz
            hd[2*x,2*x+1]-=t;hd[2*x+1,2*x]-=t
            y=I(a+1,b);hc[2*x:2*x+2,2*y:2*y+2]+=T1;hc[2*y:2*y+2,2*x:2*x+2]+=T1.conj().T;bonds.append((x,y,0))
            if torus or b<L-1:
                y=I(a,b+1);hc[2*x:2*x+2,2*y:2*y+2]+=T2;hc[2*y:2*y+2,2*x:2*x+2]+=T2.conj().T
                hd[2*x+1,2*y]+=t;hd[2*y,2*x+1]+=t;bonds.append((x,y,1))
    return hc,hd,bonds
def lnZ(h,b):
    w=np.linalg.eigvalsh(h);return np.logaddexp(0,-b*w).sum(-1)
if __name__=="__main__":
    print("eA",e,"t",t,"C",2+2*t+t*(1-2/np.pi),"pit/3",np.pi*t/3)
    for L in (3,4,5,6,8): print(L,L*L*(eA(L)-e))
    t0=time.time()
    for L in (3,4):
        hc,hd,bonds=ham(L,False);n=L*L
        S=((np.arange(2**n)[:,None]>>np.arange(n))&1).astype(float) # 1=B
        S2=np.repeat(S,2,axis=1)
        def many(h,D):
            out=[]
            for i in range(0,len(D),4096):
                d=D[i:i+4096];M=np.broadcast_to(h,(len(d),)+h.shape).copy();idx=np.arange(2*n);M[:,idx,idx]+=d
                out.append(np.linalg.eigvalsh(M))
            return np.concatenate(out)
        wc=many(hc,U*S2);wd=many(hd,V*(1-S2));W=sum(np.abs(S[:,x]-S[:,y]) for x,y,_ in bonds)
        for b in (0.5,1,2,5,10,30):
            lz=np.logaddexp(0,-b*wc).sum(1)+np.logaddexp(0,-b*wd).sum(1)+3*(S.sum(1)*np.log(2)+(n-S.sum(1))*np.log1p(np.exp(-b*V)))-b*J*W
            p=np.exp(lz-lz.max());p/=p.sum()
            # flip inequality
            nb=[[] for _ in range(n)]
            for x,y,v in bonds: nb[x].append((y,v));nb[y].append((x,v))
            worst=-1e9;C=2+2*t+t*(1-2/np.pi);kap=3*np.log(2)-7*np.log1p(np.exp(-b));cnt=0
            for s in range(2**n):
                rem=(~s)&(2**n-1)
                while rem:
                    r=(rem&-rem).bit_length()-1;D=1<<r;st=[r];w=0
                    while st:
                        x=st.pop()
                        for y,_ in nb[x]:
                            if s>>y&1: w+=1
                            elif not D>>y&1: D|=1<<y;st.append(y)
                    rem&=~D
                    F=sum(all(D>>(a*L+q)&1 for q in range(L)) for a in range(L))
                    rhs=-b*(J-C)*w+b*t*(1-2/np.pi)*F-kap*bin(D).count("1")
                    worst=max(worst,lz[s]-lz[s|D]-rhs);cnt+=1
            print("L",L,"b",b,"P(tau_0=0)",(p*(1-S[:,0])).sum(),"P(allB)",p[-1],"P(allA)",p[0],"flip lhs-rhs max",worst,cnt,round(time.time()-t0,1),flush=True)
E
OMP_NUM_THREADS=2 timeout 580 python3 -I out/src/explore.py > out/runs/explore.log 2>&1; tail -25 out/runs/explore.log

description:
Save notes and test sharpened constants exhaustively on small cylinders

timeout:
600000
````

### TOOL RESULT  2026-12-23T22:29:41

````
3.12.9 2.3.4 1.16.3 1.4.1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'mpmath'
eA -1.6241229656190908 t 1.275583194328851 C 5.014688100177008 pit/3 1.3357875974487066
3 0.2362751709249573
4 0.11349230963078227
5 0.056386331544849844
6 0.028296641866662142
8 0.007115068701153859
L 3 b 0.5 P(tau_0=0) 2.3690267785074494e-06 P(allB) 0.9999907762852513 P(allA) 9.559110993776689e-07 flip lhs-rhs max -10.284538564612184 752 0.0
L 3 b 1 P(tau_0=0) 2.3723107394782136e-08 P(allB) 0.9999999762488821 P(allA) 2.37174104149136e-08 flip lhs-rhs max -17.06982812776817 752 0.0
L 3 b 2 P(tau_0=0) 7.73975230834799e-09 P(allB) 0.9999999922602477 P(allA) 7.73975230834782e-09 flip lhs-rhs max -10.73951723332711 752 0.0
L 3 b 5 P(tau_0=0) 5.987638427274064e-09 P(allB) 0.9999999940123616 P(allA) 5.987638427274064e-09 flip lhs-rhs max -7.594487501596774 752 0.0
L 3 b 10 P(tau_0=0) 2.1612923965334643e-09 P(allB) 0.9999999978387075 P(allA) 2.1612923965334643e-09 flip lhs-rhs max -15.146097061400955 752 0.0
L 3 b 30 P(tau_0=0) 1.2080702744756372e-11 P(allB) 0.9999999999879192 P(allA) 1.2080702744756372e-11 flip lhs-rhs max -48.14139191249192 752 0.0
L 4 b 0.5 P(tau_0=0) 1.350294999978767e-06 P(allB) 0.9999890454012129 P(allA) 1.9596393898631124e-11 flip lhs-rhs max -10.284522949788983 133970 5.8
L 4 b 1 P(tau_0=0) 5.59748368311095e-12 P(allB) 0.9999999999553864 P(allA) 2.5539584921921286e-14 flip lhs-rhs max -17.07070128368202 133970 6.8
L 4 b 2 P(tau_0=0) 3.2977626722591447e-15 P(allB) 0.9999999999999967 P(allA) 3.29776250559812e-15 flip lhs-rhs max -17.998578447100222 133970 7.8
L 4 b 5 P(tau_0=0) 5.374447011740532e-15 P(allB) 0.9999999999999947 P(allA) 5.374447011740532e-15 flip lhs-rhs max -9.608609302016227 133970 8.8
L 4 b 10 P(tau_0=0) 8.53402023448547e-15 P(allB) 0.9999999999999916 P(allA) 8.53402023448547e-15 flip lhs-rhs max -17.669604309711286 133970 9.8
L 4 b 30 P(tau_0=0) 4.084626232505724e-15 P(allB) 0.999999999999996 P(allA) 4.084626232505724e-15 flip lhs-rhs max -55.483086883785255 133970 10.7
````

### TOOL CALL Bash  2026-12-23T22:31:31

````
command:
cd /WORK/PC-9005738; H=/TOOLS/python3; which python3; python3 -I -c "import mpmath" ; $H -I -c "import mpmath,numpy;print('hf ok')"
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for the counterexample. Run: python3 -I verify.py   (needs numpy, one core, a few minutes)
Constants that enter the proof are enclosed with integer interval arithmetic (class Iv, outward rounding).
Tests on finite systems use floating point and are labelled 'float'."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, math, random
from fractions import Fraction as Fr
from math import isqrt, comb
import numpy as np

# ---------------------------------------------------------------- intervals
P = 200                      # fixed point: value = integer / 2^P
ONE = 1 << P

def fdiv(a, b): return a // b            # floor, b > 0
def cdiv(a, b): return -((-a) // b)      # ceil,  b > 0

class Iv:
    __slots__ = ("a", "b")
    def __init__(s, a, b):
        assert a <= b
        s.a, s.b = a, b
    @staticmethod
    def of(x, y=None):
        x = Fr(x); y = x if y is None else Fr(y)
        return Iv(fdiv(x.numerator * ONE, x.denominator), cdiv(y.numerator * ONE, y.denominator))
    def __add__(s, o):
        o = iv(o); return Iv(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return Iv(-s.b, -s.a)
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) + (-s)
    def __mul__(s, o):
        o = iv(o); c = (s.a * o.a, s.a * o.b, s.b * o.a, s.b * o.b)
        return Iv(fdiv(min(c), ONE), cdiv(max(c), ONE))
    __rmul__ = __mul__
    def inv(s):
        assert s.a > 0
        return Iv(fdiv(ONE * ONE, s.b), cdiv(ONE * ONE, s.a))
    def __truediv__(s, o): return s * iv(o).inv()
    def __rtruediv__(s, o): return iv(o) * s.inv()
    def sqrt(s):
        lo = isqrt(max(s.a, 0) * ONE); hi = isqrt(max(s.b, 0) * ONE) + 1
        return Iv(lo, hi)
    def lo(s): return Fr(s.a, ONE)
    def hi(s): return Fr(s.b, ONE)
    def __lt__(s, o): return s.b < iv(o).a      # certainly smaller
    def __gt__(s, o): return s.a > iv(o).b      # certainly larger
    def __str__(s): return "[%.12f, %.12f]" % (float(s.lo()), float(s.hi()))

def iv(x): return x if isinstance(x, Iv) else Iv.of(x)

def exp_iv(x):
    """Enclosure of exp on an interval. Each endpoint is reduced by 2^m, summed by Taylor with a
    remainder bound, and squared back with outward rounding."""
    def pt(num):                                   # enclosure of exp(num / 2^P)
        q = Fr(num, ONE); m = 0
        while abs(q) > Fr(1, 2): q /= 2; m += 1
        r = Iv.of(q); s = Iv.of(1); term = Iv.of(1)
        for j in range(1, 60):
            term = term * r * Fr(1, j); s = s + term
        rem = Fr(1, 2 ** 150)                      # |q|<=1/2: tail < 2*(1/2)^60/60! < 2^-150
        s = s + Iv.of(-rem, rem)
        for _ in range(m): s = s * s
        return s
    return Iv(max(pt(x.a).a, 0), pt(x.b).b)

def atan_inv(n):                                   # arctan(1/n), alternating series
    s = Fr(0)
    for j in range(80):
        s += Fr((-1) ** j, (2 * j + 1) * n ** (2 * j + 1))
    e = Fr(1, 161 * n ** 161)
    return Iv.of(s - e, s + e)

PI = 16 * atan_inv(5) - 4 * atan_inv(239)          # Machin

def binom_c(n):
    """c_n in (1-z)^(1/2) = 1 - sum c_n z^n, exact."""
    return Fr(comb(2 * n, n), (2 * n - 1) * 4 ** n)

def cos_table(L):
    """cos(2 pi j / L), j=0..L-1. For L = 3 exact values. For L a power of 2 by half-angle roots and
    the product rule cos(a+b) = cos a cos b - sin a sin b."""
    if L == 3: return [Iv.of(1), Iv.of(Fr(-1, 2)), Iv.of(Fr(-1, 2))]
    assert L >= 4 and L & (L - 1) == 0
    c, s, m = Iv.of(0), Iv.of(1), 4
    while m < L:
        c, s, m = ((1 + c) * Fr(1, 2)).sqrt(), ((1 - c) * Fr(1, 2)).sqrt(), 2 * m
    C, S = [Iv.of(1)], [Iv.of(0)]
    for _ in range(L - 1):
        C.append(C[-1] * c - S[-1] * s); S.append(S[-1] * c + C[-2] * s)
    return C

def eA_grid(L):
    """e_A(L) = -(1/L^2) sum_k sqrt(1 + 2(1-cos k1)(1-cos k2)), interval."""
    u = [1 - x for x in cos_table(L)]; tot = Iv.of(0)
    for x in u:
        for y in u: tot = tot + (1 + 2 * x * y).sqrt()
    return -(tot * Fr(1, L * L))

def delta(L): return 8 * binom_c(L) * Fr(1, 2 ** L) / (1 - Fr(1, 2 ** L))   # Lemma 2

# ---------------------------------------------------------------- bookkeeping
results = {}
def report(n, ok, text):
    results.setdefault(n, []).append(bool(ok))
    print("   [%s] %s" % ("ok" if ok else "NO", text), flush=True)

# ---------------------------------------------------------------- one-body matrices (float)
sz = np.array([[1, 0], [0, -1]], complex); sx = np.array([[0, 1], [1, 0]], complex)
sy = np.array([[0, -1j], [1j, 0]])
T1 = -(sz + 1j * sx) / 2; T2 = -(sz + 1j * sy) / 2
U = 4.0; J = 8.0

def matrices(L1, L2, torus, t, m=1.0):
    n = L1 * L2; hc = np.zeros((2 * n, 2 * n), complex); hd = np.zeros((2 * n, 2 * n)); bonds = []
    ix = lambda a, b: (a % L1) * L2 + (b % L2)
    for a in range(L1):
        for b in range(L2):
            x = ix(a, b); X = slice(2 * x, 2 * x + 2); hc[X, X] += m * sz
            hd[2 * x, 2 * x + 1] -= t; hd[2 * x + 1, 2 * x] -= t
            y = ix(a + 1, b); Y = slice(2 * y, 2 * y + 2)
            hc[X, Y] += T1; hc[Y, X] += T1.conj().T; bonds.append((x, y, 0))
            if torus or b < L2 - 1:
                y = ix(a, b + 1); Y = slice(2 * y, 2 * y + 2)
                hc[X, Y] += T2; hc[Y, X] += T2.conj().T
                hd[2 * x + 1, 2 * y] += t; hd[2 * y, 2 * x + 1] += t; bonds.append((x, y, 1))
    return hc, hd, bonds

def current1(L1, L2):
    """one-body matrix of the bond currents (x, x+e1) with x1 = 0, one matrix per row"""
    n = L1 * L2; out = []
    for b in range(L2):
        j = np.zeros((2 * n, 2 * n), complex); X = slice(2 * b, 2 * b + 2); y = (1 % L1) * L2 + b
        Y = slice(2 * y, 2 * y + 2); j[X, Y] += 1j * T1; j[Y, X] += -1j * T1.conj().T; out.append(j)
    return out

def lse(x, b): return np.logaddexp(0.0, -b * x)

def G_sector(hc, lab, L1, L2, beta, eta, p, a1, a, full=False):
    """Eq. (3.14) in a fixed label sector, by the eigenbasis of h_s = h_c + U 1_B"""
    w, v = np.linalg.eigh(hc + np.diag(np.repeat(U * lab, 2)))
    f = 0.5 * (1 - np.tanh(beta * w / 2))
    j = sum(current1(L1, L2)[:a1 + 1])
    d = np.zeros(2 * L1 * L2, complex)
    for y1 in range(L1):
        for y2 in range(a + 1):
            i = y1 * L2 + y2; d[2 * i:2 * i + 2] = np.exp(-1j * p * y1)
    N = v.conj().T @ (d[:, None] * v); jj = v.conj().T @ j @ v
    dE = w[:, None] - w[None, :]
    g = -1j * np.sum((f[:, None] - f[None, :]) * N * jj.T / (eta + 1j * dE))
    dens = (np.abs(v) ** 2 @ f).reshape(-1, 2).sum(1)
    return (g, dens) if full else g

# ================================================================ constants
print("Constants (interval arithmetic)")
LG = 64
eg = eA_grid(LG)
EA = Iv(Iv.of(eg.lo() - delta(LG)).a, eg.b)         # e_A in [e_A(L) - delta(L), e_A(L)]
absE = -EA; T = PI * absE * Fr(1, 4); V = 2 * T + 1
CC = 2 + 3 * T - 2 * T / PI                         # C = 2 + 2t + t(1 - 2/pi)
print("   e_A =", EA, " t =", T, " C =", CC, " pi t/3 =", PI * T * Fr(1, 3))
t = float(T.lo()); Vf = 2 * t + 1; Cf = float(CC.hi())

# ================================================================ CLAIM 1
print("CLAIM 1: the model is in the stated class, the labels are conserved, sectors are free")
# occupation order per site: tau, c1, c2, d1, d2, f1, f2, f3. All 2^16 occupations of a bond, integers (times 4)
occ = ((np.arange(2 ** 16)[:, None] >> np.arange(16)) & 1).astype(np.int64)
def site(o, s): q = o[:, 8 * s:8 * s + 8]; return q[:, 0], q[:, 1:3].sum(1), q[:, 3:].sum(1)
h2 = 2 * occ - 1                                    # 2(n - 1/2)
ok = True
ta, ca, ra = site(occ, 0); tb, cb, rb = site(occ, 1)
hat = [h2[:, 0], h2[:, 1:3].sum(1), h2[:, 3:8].sum(1), h2[:, 8]]
# U part: 4 tau n_c = hat tau hat c + 4 tau + 2 n_c - 2
ok &= np.array_equal(4 * ta * ca, hat[0] * hat[1] + 4 * ta + 2 * ca - 2)
# V part: 4 (1-tau)(n_d+n_f) = - hat tau hat r + 2 (n_d+n_f) - 10 tau + 5
ok &= np.array_equal(4 * (1 - ta) * ra, -hat[0] * hat[2] + 2 * ra - 10 * ta + 5)
# J part: 4 (tau_a + tau_b - 2 tau_a tau_b) = 2 - 2 hat tau_a hat tau_b, no one-site term
ok &= np.array_equal(4 * (ta + tb - 2 * ta * tb), 2 - 2 * hat[0] * hat[3])
report(1, ok, "exact: couplings equal (n-1/2) w (n-1/2) plus on-site potentials plus a constant, on all 65536 bond states")
wrong = np.array_equal(4 * (1 - ta) * ra, -hat[0] * hat[2] + 2 * ra - 8 * ta + 5)
report(1, not wrong, "negative control: a wrong on-site coefficient is detected")

def jw(nm):                                          # Jordan-Wigner annihilators
    a = np.array([[0, 1], [0, 0]], float); z = np.diag([1., -1.]); out = []
    for i in range(nm):
        M = np.ones((1, 1))
        for k in range(nm): M = np.kron(M, z if k < i else a if k == i else np.eye(2))
        out.append(M)
    return out
A = jw(10); nn = [x.T @ x for x in A]; Id = np.eye(1024)   # two sites, modes tau c1 c2 d1 d2
def many_body(direction):
    H = np.zeros((1024, 1024), complex); m = lambda s, r: 5 * s + r
    def hop(i, k, z):
        nonlocal H
        H = H + z * A[i].T @ A[k] + np.conj(z) * A[k].T @ A[i]
    TT = T1 if direction == 1 else T2
    for s in (0, 1):
        H = H + nn[m(s, 1)] - nn[m(s, 2)]; hop(m(s, 3), m(s, 4), -t)
        tau = nn[m(s, 0)]
        H = H + U * tau @ (nn[m(s, 1)] + nn[m(s, 2)]) + Vf * (Id - tau) @ (nn[m(s, 3)] + nn[m(s, 4)])
    for r in (0, 1):
        for q in (0, 1): hop(m(0, 1 + r), m(1, 1 + q), TT[r, q])
    if direction == 2: hop(m(0, 4), m(1, 3), t)
    H = H + J * (nn[0] + nn[5] - 2 * nn[0] @ nn[5])
    return H
beta0, time0 = 0.7, 0.9; dev = 0.0; comm = 0.0
for direction in (1, 2):
    H = many_body(direction); comm = max(comm, max(np.abs(H @ nn[i] - nn[i] @ H).max() for i in (0, 5)))
    w, v = np.linalg.eigh(H); bw = np.exp(-beta0 * w); Z = bw.sum()
    TT = T1 if direction == 1 else T2
    jm = sum(1j * TT[r, q] * A[1 + r].T @ A[6 + q] for r in (0, 1) for q in (0, 1)); jm = jm + jm.conj().T
    Ntot = sum(nn[i] for i in range(5)); Ut = (v * np.exp(1j * w * time0)) @ v.conj().T
    X = Ut @ Ntot @ Ut.conj().T; val = np.trace((v * bw) @ v.conj().T @ (X @ jm - jm @ X)) / Z
    hc1 = np.kron(np.eye(2), sz); hc1[:2, 2:] = TT; hc1[2:, :2] = TT.conj().T
    hd1 = np.kron(np.eye(2), np.array([[0, -t], [-t, 0]]))
    if direction == 2: hd1[1, 2] = hd1[2, 1] = t
    j1 = np.zeros((4, 4), complex); j1[:2, 2:] = 1j * TT; j1[2:, :2] = -1j * TT.conj().T
    Zs = 0.0; vs = 0.0
    for l0 in (0, 1):
        for l1 in (0, 1):
            B = np.repeat([l0, l1], 2).astype(float); hh = hc1 + np.diag(U * B)
            z = math.exp(-beta0 * J * abs(l0 - l1)) * math.exp(lse(np.linalg.eigvalsh(hh), beta0).sum()
                + lse(np.linalg.eigvalsh(hd1 + np.diag(Vf * (1 - B))), beta0).sum())
            e, q = np.linalg.eigh(hh); gam = (q / (1 + np.exp(beta0 * e))) @ q.conj().T
            u = (q * np.exp(1j * e * time0)) @ q.conj().T; D = u @ np.diag([1., 1, 0, 0]) @ u.conj().T
            Zs += z; vs += z * np.trace(gam @ (D @ j1 - j1 @ D))
    dev = max(dev, abs(Z / Zs - 1), abs(val - vs / Zs))
report(1, comm < 1e-12, "float: [H, tau_x] = 0 on a two-site Fock space (max entry %.1e)" % comm)
report(1, dev < 1e-10, "float: partition function and <[n(t), j]> from the full Fock space equal the sector formula (error %.1e)" % dev)

# ================================================================ CLAIM 2
print("CLAIM 2: for every L >= 3 the torus ground state is unique and the gap is at least 1")
excB = PI * T * Fr(1, 3)
report(2, excB > 1, "interval: Casimir excess of phase B, pi t/3 = %s, exceeds 1" % excB)
d3 = 9 * (eA_grid(3) - EA)
report(2, d3 < excB - 1, "interval: L=3: 9(e_A(3)-e_A) = %s < pi t/3 - 1" % d3)
report(2, iv(16 * delta(4)) < excB - 1, "exact: L=4: 16 delta(4) = %.6f < pi t/3 - 1" % float(16 * delta(4)))
report(2, all((L + 1) ** 2 * delta(L + 1) < L * L * delta(L) for L in range(4, 200)),
       "exact: L^2 delta(L) decreases for 4 <= L < 200 (all L in the proof)")
report(2, 8 - 1 - T - (excB - 1) > 1, "interval: mixed sectors lie at least 1 above, J - 1 - t = %s" % (7 - T))
L = 3; n = 9; hc, hd, bonds = matrices(3, 3, True, t); E = np.zeros(512)
for s in range(512):
    lab = np.array([(s >> i) & 1 for i in range(9)], float)
    wc = np.linalg.eigvalsh(hc + np.diag(np.repeat(U * lab, 2)))
    wd = np.linalg.eigvalsh(hd + np.diag(np.repeat(Vf * (1 - lab), 2)))
    E[s] = wc[wc < 0].sum() + wd[wd < 0].sum() + J * sum(lab[x] != lab[y] for x, y, _ in bonds)
srt = np.argsort(E)
report(2, srt[0] == 0 and srt[1] == 511 and E[511] - E[0] >= 1 and E[srt[2]] - E[0] > 1,
       "float: L=3, all 512 sectors: lowest is all-A, all-B is %.4f higher, mixed at least %.4f higher" % (E[511] - E[0], E[srt[2]] - E[0]))
def torus_diff(L, tt):                               # E(all-B) - E(all-A)
    k = 2 * np.pi * np.arange(L) / L; u = 1 - np.cos(k)
    return -2 * tt * L / math.tan(math.pi / (2 * L)) + np.sqrt(1 + 2 * np.outer(u, u)).sum()
report(2, all(torus_diff(L, t) > 1 for L in range(3, 300)), "float: E(all-B) - E(all-A) > 1 for 3 <= L < 300, value at 299: %.5f" % torus_diff(299, t))
report(2, torus_diff(40, 1.02 * t) < 0, "negative control: with t larger by 2 percent phase B wins at L = 40 (%.2f)" % torus_diff(40, 1.02 * t))

# ================================================================ CLAIM 3
print("CLAIM 3: sigma_12(L) converges to +1/(2 pi)")
def hall(L, m):
    """2 pi sigma_12(L) by the Kubo sum over particle-hole states, from the hopping matrices"""
    tot = 0.0
    for k1 in 2 * np.pi * np.arange(L) / L:
        for k2 in 2 * np.pi * np.arange(L) / L:
            e1, e2 = np.exp(1j * k1), np.exp(1j * k2)
            h = m * sz + T1 * e1 + T1.conj().T / e1 + T2 * e2 + T2.conj().T / e2
            v1 = 1j * T1 * e1 - 1j * T1.conj().T / e1; v2 = 1j * T2 * e2 - 1j * T2.conj().T / e2
            w, q = np.linalg.eigh(h); g, x = q[:, 0], q[:, 1]
            a2, a1_ = g.conj() @ v2 @ x, g.conj() @ v1 @ x
            tot += (1j * (a2 * np.conj(a1_) - a1_ * np.conj(a2))).real / (w[1] - w[0]) ** 2
    return 2 * math.pi * tot / L ** 2
def hall_real_space(L):
    hc, _, _ = matrices(L, L, True, t); X = np.zeros_like(hc); Y = np.zeros_like(hc)
    for a in range(L):
        for b in range(L):
            x = 2 * (a * L + b); y = 2 * (((a + 1) % L) * L + b); X[x:x+2, y:y+2] += 1j * T1; X[y:y+2, x:x+2] -= 1j * T1.conj().T
            y = 2 * (a * L + (b + 1) % L); Y[x:x+2, y:y+2] += 1j * T2; Y[y:y+2, x:x+2] -= 1j * T2.conj().T
    w, v = np.linalg.eigh(hc); o, e = v[:, w < 0], v[:, w > 0]; M1 = o.conj().T @ X @ e; M2 = o.conj().T @ Y @ e
    den = (w[w > 0][None, :] - w[w < 0][:, None]) ** 2
    return 2 * math.pi * (1j * np.sum((M2 * M1.conj() - M1 * M2.conj()) / den)).real / L ** 2
vals = {L: hall(L, 1.0) for L in (4, 8, 16, 32)}
report(3, abs(hall_real_space(8) - vals[8]) < 1e-9, "float: real-space Kubo formula agrees with the momentum formula at L = 8")
report(3, abs(vals[32] - 1) < 1e-7 and abs(vals[32]-1) < abs(vals[16]-1) < abs(vals[8]-1), "float: 2 pi sigma_12(L) = " + ", ".join("%.8f (L=%d)" % (vals[L], L) for L in vals))
# degree of n = E/|E| from the preimages of the south pole: E1 = E2 = 0 forces k in {0,pi}^2, E3 = 1 - cos k1 - cos k2
pre = [(c1, c2) for c1 in (1, -1) for c2 in (1, -1) if 1 - c1 - c2 < 0]
deg = sum(-(c1 * c2) for c1, c2 in pre)              # orientation is minus the Jacobian sign at the south pole
report(3, pre == [(1, 1)] and deg == -1, "exact: one preimage of the south pole, degree -1, hence 2 pi sigma_12 = -deg = +1")
report(3, abs(hall(32, 2.5)) < 1e-3, "negative control: at mass 2.5 the same formula gives %.1e" % hall(32, 2.5))

# ================================================================ CLAIM 4
print("CLAIM 4: on the cylinder P(tau_x = 0) <= 23 exp(-2(J-C) beta) + 7^(-L^2) for beta >= 5, L >= 20 beta")
report(4, CC < 8, "interval: C = %s < J = 8" % CC)
rho = Fr(27, 32) * exp_iv(7 * exp_iv(iv(-5)) + (T - 2 * T / PI) * Fr(1, 20))
report(4, rho < Fr(91, 100), "interval: (27/4) exp(-kappa') <= %s < 0.91 at beta = 5, L = 20 beta" % rho)
report(4, Fr(9, 4) * Fr(91, 100) / Fr(9, 100) < 23, "exact: geometric sum (9/4)(0.91)/(0.09) < 23")
report(4, rho * Fr(4, 27) < Fr(1, 7), "interval: exp(-kappa') < 1/7, the weight of the full cluster")
# fixed animals through the origin, by exhaustive growth
cur = {frozenset([(0, 0)])}; cnt = []
for size in range(1, 10):
    cnt.append(len(cur) * size)                      # animals up to translation, times size
    if size == 9: break
    new = set()
    for s in cur:
        for (x, y) in s:
            for z in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                if z not in s:
                    q = s | {z}; mx = min(u for u, _ in q); my = min(u for _, u in q)
                    new.add(frozenset((u - mx, w - my) for u, w in q))
    cur = new
report(4, cnt[:5] == [1, 4, 18, 76, 315] and all(c <= Fr(9, 4) * Fr(27, 4) ** (i + 1) for i, c in enumerate(cnt)),
       "exact: connected sets through a site, sizes 1 to 9: %s, all below (9/4)(27/4)^n" % cnt)

def flip_test(L, betas, tt, JJ=J, C=None):
    """exhaustive over all label configurations and all A-clusters: returns max of lhs - rhs of Lemma 6"""
    C = Cf if C is None else C; Vt = 2 * tt + 1
    hc, hd, bonds = matrices(L, L, False, tt); n = L * L
    S = ((np.arange(2 ** n)[:, None] >> np.arange(n)) & 1).astype(float); S2 = np.repeat(S, 2, axis=1); idx = np.arange(2 * n)
    def spec(h, D):
        out = []
        for i in range(0, len(D), 2048):
            M = np.broadcast_to(h, (len(D[i:i+2048]),) + h.shape).copy(); M[:, idx, idx] += D[i:i+2048]; out.append(np.linalg.eigvalsh(M))
        return np.concatenate(out)
    wc, wd = spec(hc, U * S2), spec(hd, Vt * (1 - S2)); W = sum(abs(S[:, x] - S[:, y]) for x, y, _ in bonds); nB = S.sum(1)
    nb = [[] for _ in range(n)]
    for x, y, _ in bonds: nb[x].append(y); nb[y].append(x)
    tr = []
    for s in range(2 ** n):
        rem = ~s & (2 ** n - 1)
        while rem:
            r = (rem & -rem).bit_length() - 1; D = 1 << r; st = [r]; w = 0
            while st:
                x = st.pop()
                for y in nb[x]:
                    if s >> y & 1: w += 1
                    elif not D >> y & 1: D |= 1 << y; st.append(y)
            rem &= ~D
            F = sum(((D >> (a * L)) & (2 ** L - 1)) == 2 ** L - 1 for a in range(L))
            tr.append((s, s | D, w, F, bin(D).count("1")))
    tr = np.array(tr); res = []
    for b in betas:
        lz = lse(wc, b).sum(1) + lse(wd, b).sum(1) + 3 * (nB * math.log(2) + (n - nB) * math.log1p(math.exp(-b * Vt))) - b * JJ * W
        rhs = -b * (JJ - C) * tr[:, 2] + b * tt * (1 - 2 / math.pi) * tr[:, 3] - tr[:, 4] * (3 * math.log(2) - 7 * math.log1p(math.exp(-b)))
        pr = np.exp(lz - lz.max()); pr /= pr.sum(); res.append(((lz[tr[:, 0]] - lz[tr[:, 1]] - rhs).max(), pr[-1]))
    return len(tr), res
for L in (3, 4):
    cntD, res = flip_test(L, (0.5, 2, 5, 20), t)
    report(4, all(r[0] <= 0 for r in res), "float: cluster flip bound, L=%d, all %d pairs, beta 0.5, 2, 5, 20: largest excess %.3f, smallest P(all B) = %.6f" % (L, cntD, max(r[0] for r in res), min(r[1] for r in res)))
bad = flip_test(3, (20,), t, JJ=J, C=-12.0)[1][0][0]
report(4, bad > 0, "negative control: the flip bound with C replaced by -12 is violated (excess %.2f)" % bad)
def allA_minus_allB(L, b, tt):
    hc, hd, _ = matrices(1, L, False, tt); tot = 0.0
    for k in 2 * np.pi * np.arange(L) / L:
        h = np.zeros((2 * L, 2 * L), complex)
        for y in range(L):
            h[2*y:2*y+2, 2*y:2*y+2] = sz + T1 * np.exp(1j*k) + T1.conj().T * np.exp(-1j*k)
            if y < L - 1: h[2*y:2*y+2, 2*y+2:2*y+4] = T2; h[2*y+2:2*y+4, 2*y:2*y+2] = T2.conj().T
        w = np.linalg.eigvalsh(h); tot += lse(w, b).sum() - lse(w + U, b).sum()
    w = np.linalg.eigvalsh(hd); tot += L * (lse(w + 2 * tt + 1, b).sum() - lse(w, b).sum())
    return tot + 3 * L * L * (math.log1p(math.exp(-b * (2 * tt + 1))) - math.log(2))
gd, ctl = allA_minus_allB(40, 20, t), allA_minus_allB(40, 20, 0.9 * t)
bound = 20 * t * (1 - 2 / math.pi) * 40 - 1600 * (3 * math.log(2) - 7 * math.log1p(math.exp(-20)))
report(4, gd <= bound < 0, "float: L=40, beta=20: ln Z(all A) - ln Z(all B) = %.1f <= bound %.1f < 0" % (gd, bound))
report(4, ctl > 0, "negative control: with t smaller by 10 percent phase A wins on the cylinder (%.1f)" % ctl)

# ================================================================ CLAIM 5
print("CLAIM 5: |G| <= 10 (a_1+1) exp(-beta/5) / eta for beta >= 5, L >= 20 beta, all a > a_1 and all p")
report(5, exp_iv(iv(7)) > 512, "interval: e^7 > 8^3, so 1/(1+e^(beta x)) <= (1-x/8)^(2n) on [-3,7] when 2n <= 3 beta")
xs = np.linspace(-3, 7, 4001); okf = True
for b in (5, 5.5, 7.3, 12, 40):
    okf &= bool(np.all(1 / (1 + np.exp(b * xs)) <= (1 - xs / 8) ** (2 * math.floor(1.5 * b)) * (1 + 1e-12)))
report(5, okf, "float: this inequality on a grid for five values of beta")
report(5, exp_iv(iv(Fr(-2, 5))) > Fr(343, 512), "interval: (7/8)^3 < exp(-2/5)")
# remainder: 2(2n^2+2n+1)(23 e^{-2(J-C)b} + 7^{-L^2}) <= (3 - 2 (8/7)^2) e^{-0.4 b}, at b = 5 and decreasing (proof)
b5 = 5; gapc = 2 * (8 - CC); poly = 2 * (Fr(9, 2) * b5 ** 2 + 3 * b5 + 1)
lhs = poly * (23 * exp_iv(-gapc * b5) + Fr(1, 7 ** 60)) * exp_iv(iv(2))
report(5, lhs < 3 - 2 * Fr(64, 49), "interval: remainder at beta = 5 is %.2e, allowed %.4f" % (float(lhs.hi()), float(3 - 2 * Fr(64, 49))))
report(5, gapc > Fr(59, 10), "interval: 2(J - C) = %s > 5.9" % gapc)
report(5, iv(24).sqrt() * 2 < 10, "interval: 2 sqrt(24) < 10")
rng = np.random.default_rng(5738); worst = 0.0; wd_ = 0.0
for trial in range(60):
    L = int(rng.integers(5, 9)); a1 = 1; a = 2 if L < 7 else int(rng.integers(2, 4))
    b = float(rng.uniform(1, 20)); eta = float(10 ** rng.uniform(-3, 0)); p = 2 * math.pi * int(rng.integers(0, L)) / L
    lab = (rng.random(L * L) < rng.choice([0.0, 0.3, 0.7, 0.95, 1.0])).astype(float)
    hc, _, _ = matrices(L, L, False, t); g, dens = G_sector(hc, lab, L, L, b, eta, p, a1, a, True)
    X = [x1 * L + x2 for x1 in (0, 1) for x2 in range(a1 + 1)]
    worst = max(worst, abs(g) / (2 / eta * math.sqrt(4 * (a1 + 1) * dens[X].sum())))
    q = math.floor(1.5 * b)
    for x in range(L * L):
        near = [y for y in range(L * L) if min((x // L - y // L) % L, (y // L - x // L) % L) + abs(x % L - y % L) <= q]
        if lab[near].all(): wd_ = max(wd_, dens[x] / (2 * (7 / 8) ** (2 * q)))
report(5, worst <= 1, "float: sector bound |G_s| <= (2/eta) sqrt(4(a_1+1) N_c(X)), 60 random sectors, largest ratio %.3f" % worst)
report(5, 0 < wd_ <= 1, "float: density bound 2(7/8)^(2n) in B regions, largest ratio %.3f" % wd_)

# ================================================================ CLAIM 6
print("CLAIM 6: the displayed inequality of the Task fails for every epsilon < 1/(2 pi)")
okc = True
for a1, eta, eps, b in ((1, Fr(1, 10), Fr(1, 10), 60), (10, Fr(1, 1000), Fr(1, 10), 100), (100, Fr(1, 10 ** 6), Fr(15, 100), 160), (1000, Fr(1, 10 ** 9), Fr(159, 1000), 260)):
    B = 10 * (a1 + 1) / eta * exp_iv(iv(Fr(-b, 5))); okc &= (1 / (2 * PI) - B) > eps
    print("      a_1=%d eta=%.0e beta=%d: |G| <= %.2e, |G - sigma| >= %.6f > %.3f" % (a1, float(eta), b, float(B.hi()), float((1 / (2 * PI) - B).lo()), float(eps)))
report(6, okc, "interval: explicit parameters with |G - sigma_12| > epsilon for all beta from the listed value on")
report(6, not ((1 / (2 * PI) - 10 * 2 / Fr(1, 10) * exp_iv(iv(-1))) > 0), "negative control: at beta = 5, a_1 = 1, eta = 0.1 the bound alone gives nothing")
L = 3; hc, hd, bonds = matrices(L, L, False, t); eta, p, b = 0.01, 2 * math.pi / 3, 5.0; lw = []; gs = []
for s in range(512):
    lab = np.array([(s >> i) & 1 for i in range(9)], float); gs.append(G_sector(hc, lab, L, L, b, eta, p, 0, 1))
    lw.append(lse(np.linalg.eigvalsh(hc + np.diag(np.repeat(U * lab, 2))), b).sum() + lse(np.linalg.eigvalsh(hd + np.diag(np.repeat(Vf * (1 - lab), 2))), b).sum()
              + 3 * (lab.sum() * math.log(2) + (9 - lab.sum()) * math.log1p(math.exp(-b * Vf))) - b * J * sum(lab[x] != lab[y] for x, y, _ in bonds))
lw = np.array(lw); pr = np.exp(lw - lw.max()); pr /= pr.sum(); gth = abs(np.dot(pr, gs))
report(6, gth < 1e-3 * abs(gs[0]), "float: L=3, beta=5, sum over all 512 sectors: |G| = %.2e, in the all-A sector alone %.2e" % (gth, abs(gs[0])))
L = 24; hc, _, _ = matrices(L, L, False, t); pp = 2 * math.pi / L
gA = 2 * math.pi * G_sector(hc, np.zeros(L * L), L, L, 40.0, 1e-4, pp, 6, 10); gB = 2 * math.pi * G_sector(hc, np.ones(L * L), L, L, 40.0, 1e-4, pp, 6, 10)
report(6, abs(gA - 1) < 0.2 and abs(gB) < 1e-6, "float: L=24, beta=40: 2 pi G = %.4f%+.4fi in phase A, %.1e in phase B" % (gA.real, gA.imag, abs(gB)))

print()
names = {1: "model in the class, labels conserved", 2: "torus gap >= 1 for all L >= 3", 3: "sigma_12 -> 1/(2 pi)",
         4: "phase B fills the cylinder at low temperature", 5: "explicit bound on G", 6: "the Task is false"}
allok = True
for k in range(1, 7):
    good = all(results[k]); allok &= good
    print("CLAIM %d: %s (%s)" % (k, "PASS" if good else "FAIL", names[k]))
sys.exit(0 if allok else 1)
E
cd out; time python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-230 check_output.txt

description:
Write the checker and run it

timeout:
600000
````

### TOOL RESULT  2026-12-23T22:31:54

````
/PYTHON/bin/python3
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'mpmath'

real	0m22.862s
user	0m22.262s
sys	0m0.580s
exit 0
Constants (interval arithmetic)
   e_A = [-1.624122965619, -1.624122965619]  t = [1.275583194329, 1.275583194329]  C = [5.014688100177, 5.014688100177]  pi t/3 = [1.335787597449, 1.335787597449]
CLAIM 1: the model is in the stated class, the labels are conserved, sectors are free
   [ok] exact: couplings equal (n-1/2) w (n-1/2) plus on-site potentials plus a constant, on all 65536 bond states
   [ok] negative control: a wrong on-site coefficient is detected
   [ok] float: [H, tau_x] = 0 on a two-site Fock space (max entry 0.0e+00)
   [ok] float: partition function and <[n(t), j]> from the full Fock space equal the sector formula (error 5.6e-16)
CLAIM 2: for every L >= 3 the torus ground state is unique and the gap is at least 1
   [ok] interval: Casimir excess of phase B, pi t/3 = [1.335787597449, 1.335787597449], exceeds 1
   [ok] interval: L=3: 9(e_A(3)-e_A) = [0.236275170925, 0.236275170925] < pi t/3 - 1
   [ok] exact: L=4: 16 delta(4) = 0.333333 < pi t/3 - 1
   [ok] exact: L^2 delta(L) decreases for 4 <= L < 200 (all L in the proof)
   [ok] interval: mixed sectors lie at least 1 above, J - 1 - t = [5.724416805671, 5.724416805671]
   [ok] float: L=3, all 512 sectors: lowest is all-A, all-B is 1.1246 higher, mixed at least 32.3774 higher
   [ok] float: E(all-B) - E(all-A) > 1 for 3 <= L < 300, value at 299: 1.33579
   [ok] negative control: with t larger by 2 percent phase B wins at L = 40 (-50.61)
CLAIM 3: sigma_12(L) converges to +1/(2 pi)
   [ok] float: real-space Kubo formula agrees with the momentum formula at L = 8
   [ok] float: 2 pi sigma_12(L) = 1.28238202 (L=4), 1.01608979 (L=8), 1.00006189 (L=16), 1.00000000 (L=32)
   [ok] exact: one preimage of the south pole, degree -1, hence 2 pi sigma_12 = -deg = +1
   [ok] negative control: at mass 2.5 the same formula gives -3.8e-06
CLAIM 4: on the cylinder P(tau_x = 0) <= 23 exp(-2(J-C) beta) + 7^(-L^2) for beta >= 5, L >= 20 beta
   [ok] interval: C = [5.014688100177, 5.014688100177] < J = 8
   [ok] interval: (27/4) exp(-kappa') <= [0.905238058121, 0.905238058121] < 0.91 at beta = 5, L = 20 beta
   [ok] exact: geometric sum (9/4)(0.91)/(0.09) < 23
   [ok] interval: exp(-kappa') < 1/7, the weight of the full cluster
   [ok] exact: connected sets through a site, sizes 1 to 9: [1, 4, 18, 76, 315, 1296, 5320, 21800, 89190], all below (9/4)(27/4)^n
   [ok] float: cluster flip bound, L=3, all 752 pairs, beta 0.5, 2, 5, 20: largest excess -7.594, smallest P(all B) = 0.999991
   [ok] float: cluster flip bound, L=4, all 133970 pairs, beta 0.5, 2, 5, 20: largest excess -9.609, smallest P(all B) = 0.999989
   [ok] negative control: the flip bound with C replaced by -12 is violated (excess 2390.49)
   [ok] float: L=40, beta=20: ln Z(all A) - ln Z(all B) = -3276.9 <= bound -2956.3 < 0
   [ok] negative control: with t smaller by 10 percent phase A wins on the cylinder (1879.5)
CLAIM 5: |G| <= 10 (a_1+1) exp(-beta/5) / eta for beta >= 5, L >= 20 beta, all a > a_1 and all p
   [ok] interval: e^7 > 8^3, so 1/(1+e^(beta x)) <= (1-x/8)^(2n) on [-3,7] when 2n <= 3 beta
   [ok] float: this inequality on a grid for five values of beta
   [ok] interval: (7/8)^3 < exp(-2/5)
   [ok] interval: remainder at beta = 5 is 4.73e-09, allowed 0.3878
   [ok] interval: 2(J - C) = [5.970623799646, 5.970623799646] > 5.9
   [ok] interval: 2 sqrt(24) < 10
   [ok] float: sector bound |G_s| <= (2/eta) sqrt(4(a_1+1) N_c(X)), 60 random sectors, largest ratio 0.011
   [ok] float: density bound 2(7/8)^(2n) in B regions, largest ratio 0.031
CLAIM 6: the displayed inequality of the Task fails for every epsilon < 1/(2 pi)
      a_1=1 eta=1e-01 beta=60: |G| <= 1.23e-03, |G - sigma| >= 0.157926 > 0.100
      a_1=10 eta=1e-03 beta=100: |G| <= 2.27e-04, |G - sigma| >= 0.158928 > 0.100
      a_1=100 eta=1e-06 beta=160: |G| 
[... 781 more characters cut ...]
````

## ASSISTANT  2026-12-23T22:32:24

The checker passes in 23 s. Next, in parallel: test the enclosures against mpmath, cross-check with independent code, and repeat the prior-work search.

### TOOL CALL Bash  2026-12-23T22:32:47

````
command:
cd /WORK/PC-9005738/out; date -u
cat > src/test_enclosures.py <<'E'
"""Test of the interval functions of verify.py against mpmath with 50 digits. Usage: python3 -I test_enclosures.py ../verify.py"""
import sys, random
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 80
src = open(sys.argv[1]).read().split("# ---------------------------------------------------------------- bookkeeping")[0]
g = {"__name__": "x"}; exec(compile(src, "head", "exec"), g)
Iv, exp_iv = g["Iv"], g["exp_iv"]
M = lambda q: mp.mpf(q.numerator) / mp.mpf(q.denominator)
random.seed(1); bad = 0; n = 0
def inside(v, i):
    global bad, n
    n += 1; bad += not (M(i.lo()) <= v <= M(i.hi()))
def rnd():
    return Fr(random.randint(-10**12, 10**12), random.randint(1, 10**12)) * Fr(10) ** random.randint(-12, 3)
for _ in range(3000):
    x, y, u, v = rnd(), rnd(), abs(rnd()), abs(rnd()); X, Y = Iv.of(x, x + u), Iv.of(y, y + v)
    a = x + u * Fr(random.randint(0, 8), 8); b = y + v * Fr(random.randint(0, 8), 8); A, B = M(a), M(b)
    inside(A + B, X + Y); inside(A - B, X - Y); inside(A * B, X * Y); inside(-A, -X)
    if Y.a > 0: inside(A / B, X / Y)
    if x >= 0: inside(mp.sqrt(A), X.sqrt())
for q in [Fr(0), Fr(1), Fr(-1), Fr(-300), Fr(120), Fr(1, 10**40), Fr(-1, 10**40)] + [Fr(random.randint(-10**6, 10**5), 10**4) for _ in range(400)]:
    inside(mp.exp(M(q)), exp_iv(Iv.of(q)))
inside(+mp.pi, g["PI"])
for L in (3, 4, 8, 16, 64):
    for j, c in enumerate(g["cos_table"](L)): inside(mp.cos(2 * mp.pi * j / L), c)
    inside(-sum(mp.sqrt(1 + 2 * (1 - mp.cos(2*mp.pi*i/L)) * (1 - mp.cos(2*mp.pi*j/L))) for i in range(L) for j in range(L)) / L**2, g["eA_grid"](L))
for r in (mp.mpf(1)/2, mp.mpf(1)/3):
    for k in (1, 2, 5, 9): inside(mp.taylor(lambda z: mp.sqrt(1 - z), 0, k)[k] * -1, Iv.of(g["binom_c"](k) - Fr(1, 10**30), g["binom_c"](k) + Fr(1, 10**30)))
# e_A from an independent quadrature
q = -mp.quad(lambda a: mp.quad(lambda b: mp.sqrt(1 + 2*(1-mp.cos(a))*(1-mp.cos(b))), [0, mp.pi]), [0, mp.pi], maxdegree=5) / mp.pi**2 if False else None
import numpy as np
x, w = np.polynomial.legendre.leggauss(80); x = (x + 1) * np.pi / 2; w = w / 2
e = -(w[:, None] * w[None, :] * np.sqrt(1 + 2 * np.outer(1 - np.cos(x), 1 - np.cos(x)))).sum()
ea = Iv(Iv.of(g["eA_grid"](64).lo() - g["delta"](64)).a, g["eA_grid"](64).b)
print("Gauss quadrature e_A", e, "enclosure", ea, "difference", abs(e - float(ea.lo())))
print("tests", n, "failures", bad)
E
cat > src/independent.py <<'E'
"""Independent test on a 3 x 3 and a 4 x 3 cylinder: hoppings from a dictionary of bonds, G by numerical time integration with
scipy, label weights from determinants (slogdet). Shares no code with verify.py. Checks |G| after the full label sum."""
import numpy as np, itertools, math, sys
from scipy.linalg import expm
t = 1.275583194328851; U, V, J = 4., 2*t+1, 8.
def run(L1, L2, beta, eta, p, a1, a, tmax_steps=1600):
    sites = [(i, j) for i in range(L1) for j in range(L2)]; c = {(s, r): 2*k+r for k, s in enumerate(sites) for r in (0, 1)}
    n = len(c); hc = np.zeros((n, n), complex); hd = np.zeros((n, n), complex); jj = np.zeros((n, n), complex); walls = []
    Tx = [[-.5, -.5j], [-.5j, .5]]; Ty = [[-.5, -.5], [.5, .5]]
    for s in sites:
        i, j = s
        for r in (0, 1): hc[c[s, r], c[s, r]] += 1 - 2*r
        hd[c[s, 0], c[s, 1]] = hd[c[s, 1], c[s, 0]] = -t
        for q, M in ((((i+1) % L1, j), Tx), ((i, j+1), Ty)):
            if q not in sites: continue
            walls.append((sites.index(s), sites.index(q)))
            for r in (0, 1):
                for u in (0, 1):
                    hc[c[s, r], c[q, u]] += M[r][u]; hc[c[q, u], c[s, r]] += np.conj(M[r][u])
                    if M is Tx and i == 0 and j <= a1:
                        jj[c[s, r], c[q, u]] += 1j*M[r][u]; jj[c[q, u], c[s, r]] += np.conj(1j*M[r][u])
            if M is Ty: hd[c[s, 1], c[q, 0]] = hd[c[q, 0], c[s, 1]] = t
    N = np.diag([np.exp(-1j*p*s[0]) * (s[1] <= a) for s in sites for r in (0, 1)])
    logs, G = [], []
    for lab in itertools.product((0, 1), repeat=len(sites)):
        B = np.repeat(lab, 2); hs = hc + np.diag(U*B); one = np.eye(n)
        lw = np.linalg.slogdet(one + expm(-beta*hs))[1] + np.linalg.slogdet(one + expm(-beta*(hd + np.diag(V*(1-B)))))[1]
        k = sum(lab); lw += 3*(k*math.log(2) + (len(lab)-k)*math.log(1+math.exp(-beta*V))) - beta*J*sum(lab[x] != lab[y] for x, y in walls)
        logs.append(lw)
        if sum(lab) in (0, len(lab)) or (len(logs) % 37 == 0):
            gam = np.linalg.inv(one + expm(beta*hs)); T = 12/eta; m = tmax_steps; dt = T/m; step = expm(-1j*hs*dt); u = one.copy(); s_ = 0
            for q in range(m+1):                       # Simpson rule on [-T, 0]
                X = u @ N @ u.conj().T; f = np.trace(gam @ (X @ jj - jj @ X)) * math.exp(-eta*q*dt)
                s_ += f * (1 if q in (0, m) else 4 if q % 2 else 2); u = step @ u
            G.append((lab, -1j*s_*dt/3))
    logs = np.array(logs); w = np.exp(logs-logs.max()); w /= w.sum()
    ga = [g for l, g in G if sum(l) == 0][0]; gb = [g for l, g in G if sum(l) == len(l)][0]; gm = max(abs(g) for l, g in G)
    print(L1, L2, "beta", beta, "P(all B)", w[-1], "P(all A)", w[0], "|G_A|", abs(ga), "|G_B|", abs(gb), "max |G_s| sampled", gm, flush=True)
run(3, 3, 5., .5, 2*np.pi/3, 0, 1); run(3, 3, 1.5, .5, 2*np.pi/3, 0, 1); run(3, 3, 10., .3, 2*np.pi/3, 1, 2)
E
export OMP_NUM_THREADS=1
(timeout 200 python3 -I src/test_enclosures.py verify.py > runs/enclosures.log 2>&1) & (timeout 200 python3 -I src/independent.py > runs/independent.log 2>&1) &
python3 -I /TOOLS/list_issues.py PC-9005738 | tail -3 | cut -c1-300
python3 -I /TOOLS/list_issues.py --comments 5738 2>&1 | cut -c1-300 | tail -8
wait; tail -5 runs/enclosures.log runs/independent.log

description:
Run enclosure tests, independent cross-check and issue search in parallel

timeout:
260000
````

### TOOL CALL WebSearch  2026-12-23T22:32:48

````
query:
counterexample bulk-edge correspondence interacting lattice fermions bulk gap edge conductance differs from Hall conductance thermodynamic limit before zero temperature

mode:
standard
````

### TOOL CALL WebSearch  2026-12-23T22:32:48

````
query:
bulk-edge correspondence interacting Chern insulator strong coupling proof OR disproof edge conductance 2026 github.io OR zenodo preprint

mode:
extended
````

### TOOL RESULT  2026-12-23T22:32:49

````
Exit code 1
Wed Dec 23 22:32:47 UTC 2026
0 issue(s) name PC-9005738
Schuture, 2026-12-23T18:54:51Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on

1 comment(s) on #5738
[1]-  Done                    ( timeout 200 python3 -I src/test_enclosures.py verify.py > runs/enclosures.log 2>&1 )
[2]+  Done                    ( timeout 200 python3 -I src/independent.py > runs/independent.log 2>&1 )
tail: option used in invalid context -- 5
````

### TOOL CALL WebSearch  2026-12-23T22:32:49

````
query:
uniform spectral gap on torus unique ground state but low temperature infinite-volume Gibbs state in different phase, residual entropy selection, quantum lattice first-order coexistence finite-size ground state

mode:
standard
````

### TOOL RESULT  2026-12-23T22:32:54

````
Web search results for query: "bulk-edge correspondence interacting Chern insulator strong coupling proof OR disproof edge conductance 2026 github.io OR zenodo preprint"

Links: [{"title":"Generalized bulk-interface correspondence for non-quantized spin transport","url":"https://arxiv.org/pdf/2505.16331"},{"title":"A Geometric Proof of Bulk–Edge Correspondence for Lattice Models of Two-Dimensional Chern Insulators","url":"https://arxiv.org/html/2612.37172"},{"title":"A Geometric Proof of Bulk-Edge Correspondence for Lattice Models of Two-Dimensional Chern Insulators","url":"https://arxiv.org/pdf/2612.37172"},{"title":"Proof of the Bulk-Edge Correspondence through a Link between","url":"https://journals.aps.org/prx/pdf/10.1103/PhysRevX.9.011037"},{"title":"[2612.37172] A Geometric Proof of Bulk-Edge Correspondence for Lattice Models of Two-Dimensional Chern Insulators","url":"https://arxiv.org/abs/2612.37172"},{"title":"(PDF) Proof of the Bulk-Edge Correspondence through a Link between Topological Photonics and Fluctuation-Electrodynamics","url":"https://www.researchgate.net/publication/324328811_Proof_of_the_Bulk-Edge_Correspondence_through_a_Link_between_Topological_Photonics_and_Fluctuation-Electrodynamics"},{"title":"Bulk-edge correspondence for Chern topological phases: A viewpoint from a generalized index theorem","url":"https://arxiv.org/pdf/1206.4410"},{"title":"Proof of bulk-edge correspondence for band topology by Toeplitz algebra","url":"https://arxiv.org/pdf/2410.19539"},{"title":"An elementary proof and detailed investigation of the bulk-boundary correspondence in the generic two-band model of Chern insulators","url":"https://arxiv.org/pdf/1904.11671"},{"title":"-1- Proof of the bulk-edge correspondence through a link between","url":"https://arxiv.org/pdf/1804.02190"}]

The search didn't turn up a proof or disproof for interacting, strong-coupling Chern insulators, and nothing from GitHub Pages or Zenodo appeared.

The closest recent hit is an arXiv preprint (2612.37172, by Jiantong Hou and Hai Zhang) that gives a geometric proof of bulk-edge correspondence for 2D periodic Chern insulators. Its setting is single-particle: it relates the first Chern number of the occupied bands to the spectral flow of the half-space Hamiltonian. It also covers singular hopping matrices, but it does not address interactions. The abstract appears to be about a day old.

Other results were older or off-topic. A 2019 arXiv paper (1904.11671) gives an elementary proof for the non-interacting two-band Chern insulator model. Older work (1206.4410) shows, via an index theorem, that edge spectral flow matches the difference in Chern numbers. A 2024 Toeplitz-algebra preprint (2410.19539) covers Chern insulators in general, again without interactions. None of the results discuss edge conductance in the strongly coupled, interacting regime.

If you need that specific literature, a follow-up search on interacting edge conductance or many-body bulk-edge correspondence would be the next step.


````

### TOOL RESULT  2026-12-23T22:32:55

````
Web search results for query: "counterexample bulk-edge correspondence interacting lattice fermions bulk gap edge conductance differs from Hall conductance thermodynamic limit before zero temperature"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1708.08517"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2403.17566v3"},{"title":"Equality of magnetization and edge current for interacting lattice   fermions at positive temperature","url":"https://arxiv.org/pdf/2403.17566"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2108.13708v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2108.13708v1"},{"title":"inspirehep.net","url":"https://inspirehep.net/files/33b623a7ae320b89989fcef743c09e06"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2311.00918v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2506.13581v2"},{"title":"1 Introduction","url":"https://link.springer.com/article/10.1007/s11040-024-09495-8"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2403.17566"}]

The search didn't turn up a counterexample matching your description, namely interacting lattice fermions where edge conductance differs from the Hall conductance in the thermodynamic limit before zero temperature. The results mostly report positive bulk-edge correspondence theorems.

- **Zero-temperature results with weak interactions:** One paper proves that edge conductance is quantized for weakly interacting Hall systems on a cylinder, and that this gives a bulk-edge correspondence for interacting lattice models such as the interacting Haldane model. (The authors prove the quantization of the edge charge conductance and the bulk-edge correspondence for these many-body lattice models.) A second paper states that the bulk-edge correspondence of transport coefficients was established at zero-temperature for weakly interacting gapped systems.
- **Positive temperature, thermodynamic limit:** A 2024 paper by Lampart, Moscolari, Teufel and Wessel shows that bulk magnetization equals edge current in the thermodynamic limit at positive temperature, under local indistinguishability of the Gibbs state. (They argue this correspondence is essentially a consequence of homogeneity in the bulk and locality of the Gibbs state.) This is the regime your query asks about, but it is a positive result rather than a failure.
- **Violations elsewhere:** A paper on curved interfaces in non-interacting topological insulators reports a violation of bulk-edge correspondence. (A topological insulator fitting in a strip does not have to be a conductor.) This concerns a different setting, not interacting fermions at finite temperature.

For a genuine counterexample, you would need a more targeted search, for example on the non-commutativity of the thermodynamic limit and the zero-temperature limit, or on Gibbs states without local indistinguishability.


````

### TOOL RESULT  2026-12-23T22:32:58

````
Web search results for query: "uniform spectral gap on torus unique ground state but low temperature infinite-volume Gibbs state in different phase, residual entropy selection, quantum lattice first-order coexistence finite-size ground state"

Links: [{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/math-ph/0509017"},{"title":"large spin final","url":"https://www.math.ucla.edu/~biskup/PDFs/papers/large-spin-final.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/0012011"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/0012011v2"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10523621"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/2010.15337"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10355202"},{"title":"July 13, 2001","url":"https://ar5iv.labs.arxiv.org/html/math-ph/0012011"},{"title":"Quasi-Locality Bounds for Quantum Lattice Systems. Part II. Perturbations of Frustration-Free Spin Models with Gapped Ground States","url":"https://arxiv.org/pdf/2010.15337"},{"title":"Phase coexistence of gradient Gibbs states","url":"https://arxiv.org/pdf/math/0512502"}]

The search turned up related literature but nothing that directly addresses residual-entropy selection or the finite-size ground-state picture in your query.

- **Chessboard estimates and quantum-classical correspondence:** Biskup and coauthors argue that a phase transition proven for a classical model carries over to the quantum model when the spin is large relative to the inverse temperature. Their examples include quantum models that break symmetry at low temperature despite a highly degenerate classical ground state ([2-1](https://www.math.ucla.edu/~biskup/PDFs/papers/large-spin-final.pdf)). A related paper by the same line of work gives an approach to phase transitions in quantum models with degenerate ground states but no continuous symmetry, and it contrasts the unique quantum ground state of the Heisenberg antiferromagnet with the continuum of classical ground states ([1-3, 1-4](https://ar5iv.labs.arxiv.org/html/math-ph/0509017)).
- **Quantum Pirogov–Sinai theory:** Fröhlich, Rey-Bellet and Ueltschi use combined low- and high-temperature expansions to map the coexistence of several phases and the first-order transitions between them ([8-7](https://ar5iv.labs.arxiv.org/html/math-ph/0012011)). Asymmetric hopping can produce coexistence of two antiferromagnetic phases at low temperature ([8-6](https://ar5iv.labs.arxiv.org/html/math-ph/0012011)).
- **Finite-volume versus infinite-volume ground states:** Nachtergaele's work notes that the infinite-lattice model can have a unique ground state while finite systems have multiple ground states, with degeneracy depending strongly on boundary conditions ([6-14](https://ar5iv.arxiv.org/html/2010.15337)). It also states that a limiting infinite-volume state obtained from finite-volume ground states can be pure and unique under its setup ([9-2](https://arxiv.org/pdf/2010.15337)), and that unique-ground-state conditions are what give a spectral gap in the limit ([9-6](https://arxiv.org/pdf/2010.15337)).

For the specific combination you asked about (uniform gap on the torus, unique finite-size ground state, low-temperature coexistence, residual entropy selection), the most relevant starting points are the Biskup-style chessboard work and the quantum Pirogov–Sinai papers. A follow-up search on "residual entropy" with "quantum Pirogov-Sinai" or "chessboard estimates" would be the natural next step.


````

### TOOL CALL Bash  2026-12-23T22:33:03

````
command:
cd /WORK/PC-9005738/out; cat runs/enclosures.log; cat runs/independent.log; P=/TOOLS/read_paper.py
python3 -I $P 2506.13581 | cut -c1-1500 | head -14
python3 -I $P 2612.37172 | cut -c1-1500 | head -8
python3 -I $P 2108.13708 --lines 398-424 | cut -c1-900
python3 -I $P 2403.17566 --lines 90-93 | cut -c1-900
python3 -I $P 1512.05687 --lines 232-238 | cut -c1-900

description:
View test logs and read cited passages
````

### TOOL RESULT  2026-12-23T22:33:07

````
Gauss quadrature e_A -1.6241229656190908 enclosure [-1.624122965619, -1.624122965619] difference 0.0
tests 15567 failures 4
3 3 beta 5.0 P(all B) 0.9999999940123616 P(all A) 5.987638427274064e-09 |G_A| 0.11287173339156015 |G_B| 1.1004220739899483e-05 max |G_s| sampled 0.1278356073501282
3 3 beta 1.5 P(all B) 0.9999999900058595 P(all A) 9.994140587779939e-09 |G_A| 0.09255433799978119 |G_B| 0.005011911944246186 max |G_s| sampled 0.16017844510773163
3 3 beta 10.0 P(all B) 0.9999999978387002 P(all A) 2.161299845512559e-09 |G_A| 0.12146928401783504 |G_B| 1.4921758560672285e-11 max |G_s| sampled 0.12146928401783504
cache file: /PAPERS/2506.13581.txt (1469 lines)
# A note on Hall conductance and Hall conductivity in interacting Fermion systems

arXiv:2506.13581 (fetched 2026-12-23)

## Abstract

In this note we consider lattice fermions on $\mathbb{Z}^2$ with a gapped ground state and show how to apply the NEASS approach to linear response to derive a formula for the Hall conductance in terms of the ground state expectation of a commutator of modified step functions. This formula is usually derived by a charge pumping argument going back to Laughlin. Here we show that it can also be obtained as the linear response coefficient of the microscopic current response to an adiabatic increase of the chemical potential on a half plane (or more generally on any cone-like region). Indeed, in a manner reminiscent of the bulk-boundary correspondence, we show that raising the chemical potential in any cone-like region gives rise to a current that flows along its boundary and is nearly linear in the increase in chemical potential. We also discuss the connection with the double commutator formula with modified position operators for the Hall conductivity derived in arXiv:2411.06967 as the linear response coefficient of the macroscopic current response to the adiabatic application of a constant electric field.

Full text source: arxiv html

section headings:
   11: # A note on Hall conductance and Hall conductivity in interacting Fermion systems
   25: ###### Abstract
cache file: /PAPERS/2612.37172.txt (2856 lines)
# A Geometric Proof of Bulk-Edge Correspondence for Lattice Models of Two-Dimensional Chern Insulators

arXiv:2612.37172 (fetched 2026-12-23)

## Abstract

We give a geometric proof of bulk-edge correspondence for two-dimensional periodic Chern insulators. Using a linear matrix pencil, we construct the bundle of decaying bulk solutions over the torus parametrized by the boundary momentum and a complex energy contour, even when the hopping matrix is singular and its rank varies with momentum. A linear-pencil construction that requires no invertibility of the leading coefficient identifies the first Chern number of the resulting spectral bundle with a winding integral of a differential three-form. Applying it both to the Bloch energy pencil and to the companion pencil equates the Chern number of this stable bundle with that of the occupied Bloch bands. On the edge side, the boundary condition defines a global section of the dual determinant line whose zeros are precisely the edge states at the Fermi level. A local factorization yields the eigenvalue multiplicity and the local spectral-flow index at each isolated crossing, without simplicity or transversality assumptions. The Poincaré-Hopf theorem, together with a small boundary perturbation and homotopy invariance, gives the global equality for arbitrary crossing sets. The method extends to finite-range hopping via supercell grouping, to interfaces (including modes supported entirely on the interface strip), and, by uniform approximation, to continuous bulk symbols with compact self-adjoint boundary perturbations. We illustrate the construction in the Qi-Wu-Zhang model and a pert
  398: Let:
  399: 
  400: $G^{\underline{a}}(\eta,p):=\lim_{\beta\to\infty}\lim_{L\to\infty}G_{\beta,L}^{\underline{a}}(\eta,p)\;.$
  401: 
  402: (3.16)
  403: 
  404: Notice tha
[... 4178 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:33:13

````
command:
cd /WORK/PC-9005738/out
python3 - <<'E'
s=open('src/test_enclosures.py').read()
s=s.replace("n += 1; bad += not (M(i.lo()) <= v <= M(i.hi()))","""n += 1
    if not (M(i.lo()) <= v <= M(i.hi())):
        bad += 1; print("failure", n, "value", mp.nstr(v, 25), "miss", mp.nstr(max(M(i.lo()) - v, v - M(i.hi())), 5), "width", mp.nstr(M(i.hi() - i.lo()), 5))""")
open('src/test_enclosures.py','w').write(s)
E
OMP_NUM_THREADS=1 python3 -I src/test_enclosures.py verify.py | tee runs/enclosures.log

description:
Print details of the enclosure test failures
````

### TOOL RESULT  2026-12-23T22:33:14

````
failure 15461 value -0.5 miss 1.0542e-81 width 0.0
failure 15462 value -0.5 miss 1.0542e-81 width 0.0
failure 15465 value 5.358348282422024045249105e-82 miss 5.3583e-82 width 0.0
failure 15467 value 5.009351039194974312949833e-82 miss 5.0094e-82 width 0.0
Gauss quadrature e_A -1.6241229656190908 enclosure [-1.624122965619, -1.624122965619] difference 0.0
tests 15567 failures 4
````

### TOOL CALL Bash  2026-12-23T22:35:25

````
command:
cd /WORK/PC-9005738/out
python3 - <<'E'
s=open('src/test_enclosures.py').read()
s=s.replace("def inside(v, i):","TOL = mp.mpf(10) ** -70   # error of the 80-digit reference values, far below the interval resolution 2^-200 = 6e-61\ndef inside(v, i):")
s=s.replace("(M(i.lo()) <= v <= M(i.hi()))","(M(i.lo()) - TOL <= v <= M(i.hi()) + TOL)")
s=''.join(l for l in s.splitlines(True) if not l.startswith("q = -mp.quad"))
s=s.replace("abs(rnd()), abs(rnd()); X","abs(rnd()), abs(rnd()); X",1)
open('src/test_enclosures.py','w').write(s)
E
OMP_NUM_THREADS=1 python3 -I src/test_enclosures.py verify.py | tee runs/enclosures.log
cat > proof.md <<'E'
# A gapped Chern insulator whose edge conductance is not the bulk Hall conductance

## 0. Result

Notation is that of the problem statement: the cylinder $\Lambda_L$, the torus $(\mathbb{Z}/L\mathbb{Z})^2$, the Gibbs state at $\mu=0$, $\sigma_{12}(L)$, and $G^a_{\beta,L}(\eta,p)$ with the inner cutoff $a_1$. Units are $\hbar=e=1$.

**Theorem.** There is an explicit model in the stated class, with $M=8$ components, $\mu=0$, nearest-neighbour hopping, density-density interaction of range $R=1$ and no modification at the edges, with these properties.

- (a) For every $L\ge 3$ the torus Hamiltonian has a non-degenerate lowest eigenvalue, separated from the rest of the spectrum by at least $\Delta_0=1$.
- (b) $\sigma_{12}^{\mathrm{bulk}}=\lim_L\sigma_{12}(L)$ exists and equals $+1/(2\pi)$.
- (c) For all $\beta\ge 5$, $L\ge 20\beta$, $\eta>0$, real $p$ and $1\le a_1<a<L/2$,
$$|G^a_{\beta,L}(\eta,p)|\le \frac{10\,(a_1+1)}{\eta}\,e^{-\beta/5}.$$

**Corollary (the Task is false).** For every $a_1$, $a$, $p$, $\eta>0$ and every $\varepsilon<1/(2\pi)$ there is $\beta_0$ such that for all $\beta\ge\beta_0$
$$\limsup_{L\to\infty,\ p_L\to p}|G^a_{\beta,L}(\eta,p_L)-\sigma^{\mathrm{bulk}}_{12}|>\varepsilon .$$

*Proof of the corollary.* By (b) and (c) the left side is at least $\frac1{2\pi}-\frac{10(a_1+1)}{\eta}e^{-\beta/5}$ for $\beta\ge5$. This tends to $1/(2\pi)$ as $\beta\to\infty$. The displayed statement of the Task asks for some $a_1^*$, then some $a^*$, $p^*$, $\eta^*$, $\beta^*$ such that the left side is at most $\varepsilon$ for all $\beta\ge\beta^*$. Whatever the choices of these thresholds are, admissible values $a_1,a,p,\eta$ exist, and for them the inequality is violated for all large $\beta$. $\square$

In words: with the order of limits of Mastropietro and Porta ($L\to\infty$, then $\beta\to\infty$, then the rest) the edge conductance of this model is $0$, while its bulk Hall conductance is $1/(2\pi)$.

**Mechanism.** The model has two phases with the same energy per site. Phase A is a Chern insulator. Phase B is a stack of critical chains together with free modes. On an $L\times L$ torus phase B costs a finite-size (Casimir) energy which adds up to a constant above 1, so phase A is the unique gapped ground state for every $L$. In the thermal state with $L\to\infty$ first, phase B wins at every low temperature because of its entropy.

## 1. The model

The eight components at a site are $\tau$ (one label mode), $c=(c_1,c_2)$, $d=(d_1,d_2)$ and $f=(f_1,f_2,f_3)$. We write $\tau_x$ also for the occupation number of the label mode at $x$, and $n^c_x,n^d_x,n^f_x$ for the occupation numbers of the other groups. Sites with $\tau_x=0$ are called A, sites with $\tau_x=1$ are called B.

Let $E(k)$ be defined by $E(k)^2=1+2(1-\cos k_1)(1-\cos k_2)$, $E\ge1$, and
$$e_A:=-\int_{[0,2\pi]^2}E(k)\frac{d^2k}{(2\pi)^2},\qquad t:=\frac{\pi|e_A|}{4},\qquad U:=4,\qquad V:=2t+1,\qquad J:=8 .$$
Numerically $e_A=-1.624122965619\ldots$ and $t=1.275583194328\ldots$ (interval enclosures in the checker). The Hamiltonian is
$$\mathcal H=\mathcal H_c+\mathcal H_d+\sum_x\Big[U\,\tau_x n^c_x+V(1-\tau_x)(n^d_x+n^f_x)\Big]+J\sum_{\langle x,y\rangle}(\tau_x+\tau_y-2\tau_x\tau_y).$$

- $\mathcal H_c$ is the Qi-Wu-Zhang model at $m=1$: $H(x;x)=\sigma_z$, $H(x;x+e_j)=T_j=-\frac12(\sigma_z+i\sigma_j)$, $H(x+e_j;x)=T_j^*$.
- $\mathcal H_d=\sum_x\big[-t\,(d^+_{1,x}d^-_{2,x}+h.c.)+t\,(d^+_{2,x}d^-_{1,x+e_2}+h.c.)\big]$. These are chains along $e_2$.
- $\langle x,y\rangle$ runs over nearest-neighbour bonds, each counted once. The modes $\tau$ and $f$ do not hop.

On the cylinder all terms that leave $\Lambda_L$ are dropped. On the torus everything is periodic. We take $L\ge3$, so that all nearest-neighbour bonds are distinct.

**Lemma 1 (membership in the class).** Up to an additive constant, $\mathcal H$ has the form required in the problem, on the cylinder and on the torus, with the same $\mathbb{Z}^2$-invariant pair $(H_b,w_b)$ and $R=1$.

*Proof.* For occupation numbers one checks by expansion
$$\tau n^c=\sum_{\rho\in c}(\tau-\tfrac12)(n_\rho-\tfrac12)+\tau+\tfrac12n^c-\tfrac12,$$
$$(1-\tau)(n^d+n^f)=-\sum_{\rho\in d\cup f}(\tau-\tfrac12)(n_\rho-\tfrac12)+\tfrac12(n^d+n^f)-\tfrac52\tau+\tfrac54,$$
$$\tau_x+\tau_y-2\tau_x\tau_y=\tfrac12-2(\tau_x-\tfrac12)(\tau_y-\tfrac12).$$
So $w_{\tau\rho}(x,x)=w_{\rho\tau}(x,x)=U/2$ for $\rho\in c$ and $=-V/2$ for $\rho\in d\cup f$, $w_{\tau\tau}(x,y)=-J$ for nearest neighbours, and $w=0$ otherwise. The double sum over $x,y,\rho,\rho'$ counts each pair twice, which gives the coefficients $U$, $-V$, $-2J$. The on-site matrix is $H(x;x)=(U-\frac52V)\oplus(\sigma_z+\frac U2)\oplus(-t\sigma_x+\frac V2)\oplus\frac V2 1_3$. The matrices $H(x;x\pm e_j)$ are those of $\mathcal H_c$ and $\mathcal H_d$. All are the same at every site, and $w$ is real and symmetric. The third identity has no one-site term, so no on-site term changes at the edges. $\square$

The constant shifts all eigenvalues equally and changes neither Gibbs states nor time evolutions, so we work with $\mathcal H$.

**Label sectors.** Every $\tau_x$ commutes with $\mathcal H$, with all densities and with all currents. For a label configuration $s$ let $A(s)$, $B(s)$ be the sets of A and B sites, and $1_A,1_B$ the projections in the one-particle spaces. In the sector $s$ the modes $c,d,f$ are independent free fermions with one-particle operators
$$h_c+U1_B,\qquad h_d+V1_A,\qquad V1_A,$$
and there is the constant $J\,W(s)$, where $W(s)$ is the number of *walls*, that is of bonds with one A end and one B end. Hence $\operatorname{Tr}e^{-\beta\mathcal H}=\sum_sZ(s)$ with
$$Z(s)=e^{-\beta JW(s)}Z_c(s)Z_d(s)Z_f(s),\quad \ln Z_c(s)=\operatorname{Tr}\varphi(h_c+U1_B),\quad \ln Z_d(s)=\operatorname{Tr}\varphi(h_d+V1_A),$$
$\varphi(x):=\ln(1+e^{-\beta x})$, and $Z_f(s)=2^{3|B|}(1+e^{-\beta V})^{3|A|}$.

## 2. One-particle facts

**Lemma 2.** (i) On $\mathbb{Z}^2$, on the torus and on the infinite cylinder $\mathbb{Z}/L\mathbb{Z}\times\mathbb{Z}$, the operator $h_c$ has the symbol $\hat h(k)=\sin k_1\sigma_x+\sin k_2\sigma_y+(1-\cos k_1-\cos k_2)\sigma_z$ with eigenvalues $\pm E(k)$, and $1\le E\le3$. On $\Lambda_L$, $\|h_c\|\le3$. (ii) $\|h_d\|\le2t$ on the torus and on $\Lambda_L$. (iii) The part of $h_c$ on one bond has eigenvalues $1,-1,0,0$. The part of $h_d$ on one bond along $e_2$ has nonzero eigenvalues $\pm t$.

*Proof.* On a plane wave $e^{ik\cdot x}u$ the operator acts as $\sigma_z+\sum_j(T_je^{ik_j}+T_j^*e^{-ik_j})$. Now $T_je^{ik}+T_j^*e^{-ik}=-\cos k\,\sigma_z-\frac i2\sigma_j(e^{ik}-e^{-ik})=-\cos k\,\sigma_z+\sin k\,\sigma_j$. With $c_j=\cos k_j$, the square of the eigenvalue is
$$(1-c_1^2)+(1-c_2^2)+(1-c_1-c_2)^2=3+2c_1c_2-2c_1-2c_2=1+2(1-c_1)(1-c_2)\in[1,9].$$
On $\Lambda_L$ the operator $h_c$ is the compression of the one on the infinite cylinder, so its norm is at most 3. For $h_d$, the symbol has the off-diagonal entry $-t+te^{-ik_2}$ of modulus $2t|\sin(k_2/2)|\le2t$, and compression again does not increase the norm. For (iii): $T_j^*T_j=\frac14(\sigma_z-i\sigma_j)(\sigma_z+i\sigma_j)=\frac14(2+i[\sigma_z,\sigma_j])$. Its trace is 1, and $\det T_j=0$ because $(\sigma_z+i\sigma_j)^2=0$. So $T_j$ has singular values $1,0$, and the bond operator with off-diagonal block $T_j$ has eigenvalues $\pm1,0,0$. The $h_d$ bond couples two modes with amplitude $t$. $\square$

**Lemma 3 (grid averages).** Let $c_n>0$ be defined by $(1-z)^{1/2}=1-\sum_{n\ge1}c_nz^n$, and $\delta(L):=8c_L2^{-L}/(1-2^{-L})$. Let $e_A(L):=-L^{-2}\sum_{k\in(2\pi\mathbb{Z}_L/L)^2}E(k)$. Then $0\le e_A(L)-e_A\le\delta(L)$. Also, for each fixed $k_2$, the average of $E(k_1,k_2)$ over the $L$ grid points $k_1\in 2\pi\mathbb{Z}_L/L$ is at most its average over $k_1\in[0,2\pi]$.

*Proof.* Fix $k_2$, let $u=1-\cos k_2\in[0,2]$ and $w=\sqrt{1+4u}\in[1,3]$, $r=\frac{w-1}{w+1}\in[0,\frac12]$. Then $\frac{(w+1)^2}4(1+r^2)=\frac{w^2+1}2=1+2u$ and $\frac{(w+1)^2}4\,2r=\frac{w^2-1}2=2u$. So
$$E(k_1,k_2)=\sqrt{1+2u-2u\cos k_1}=\tfrac{w+1}2\,|1-re^{ik_1}|=\tfrac{w+1}2(1-re^{ik_1})^{1/2}(1-re^{-ik_1})^{1/2}.$$
For $n\ge1$ the $n$-th Fourier coefficient of $|1-re^{ik}|$ is $-c_nr^n+\sum_{j\ge1}c_jc_{j+n}r^{n+2j}$. Since $c_{n+1}/c_n=\frac{2n-1}{2n+2}<1$ and $\sum_jc_j=1$ (let $z\to1$), the sum lies in $[0,c_nr^n]$. So the coefficient lies in $[-c_nr^n,0]$. Since $\frac{w+1}2r=\frac{w-1}2\le1$, the coefficients $g_n$ of $E(\cdot,k_2)$ satisfy $-c_n2^{1-n}\le g_n\le0$ for $n\ge1$, and $g_{-n}=g_n$. The grid average is $g_0+2\sum_{m\ge1}g_{mL}$. Hence it is at most $g_0$, and at least $g_0-2\sum_{m\ge1}c_{mL}2^{1-mL}\ge g_0-4c_L2^{-L}/(1-2^{-L})=g_0-\frac12\delta(L)$. This proves the last statement. For $e_A(L)$ replace first the $k_1$ sum by the integral for each grid value $k_2$, then the $k_2$ sum by the integral for each $k_1$ ($E$ is symmetric in $k_1,k_2$). Each step changes the average of $E$ by an amount in $[-\frac12\delta(L),0]$. $\square$

**Lemma 4 (cutting).** Let $h,h'$ be self-adjoint on a finite-dimensional space, and $h-h'=\sum_bw_b$, where each $w_b$ has positive part and negative part of trace at most $\kappa_b$. Then $|\ln\det(1+e^{-\beta h})-\ln\det(1+e^{-\beta h'})|\le\beta\sum_b\kappa_b$ and $|\operatorname{Tr}h_--\operatorname{Tr}h'_-|\le\sum_b\kappa_b$, where $h_-\ge0$ is the negative part.

*Proof.* Along $h_\lambda=h'+\lambda(h-h')$ the derivative of $\ln\det(1+e^{-\beta h_\lambda})$ is $-\beta\sum_b\operatorname{Tr}(\gamma_\lambda w_b)$ with $0\le\gamma_\lambda\le1$, and $-\kappa_b\le\operatorname{Tr}(\gamma w_b)\le\kappa_b$ for such $\gamma$. For the second claim divide the first by $\beta$ and let $\beta\to\infty$. $\square$

By Lemma 2 (iii), cutting one $c$ bond has $\kappa_b=1$, and cutting one $d$ bond has $\kappa_b=t$.

**Lemma 5 (Berezin).** Let $h$ be bounded and self-adjoint, $Q$ a projection of finite rank, $h_Q$ the operator $QhQ$ on the range of $Q$, and $\phi$ convex and continuous on an interval containing the spectrum of $h$. Then $\operatorname{Tr}\phi(h_Q)\le\operatorname{Tr}Q\phi(h)Q$.

*Proof.* Let $u_i$ be an orthonormal eigenbasis of $h_Q$. Then $\operatorname{Tr}\phi(h_Q)=\sum_i\phi(\langle u_i,hu_i\rangle)\le\sum_i\langle u_i,\phi(h)u_i\rangle$ by Jensen's inequality for the spectral measure of $h$ in $u_i$. $\square$

## 3. The gap on the torus (part (a))

Let $L\ge3$. The lowest energy in the sector $s$ is $\mathcal E(s)=JW(s)-\operatorname{Tr}(h_c+U1_B)_--\operatorname{Tr}(h_d+V1_A)_-$, since $V1_A\ge0$.

**All A.** Here $h_d+V\ge V-2t=1$ and $V\ge1$, so the $d$ and $f$ modes are empty, with excitation cost at least 1. The spectrum of $h_c$ is $\{\pm E(k)\}$ with $E\ge1$. So the lowest eigenvalue in this sector is $\mathcal E_A=L^2e_A(L)$. It is simple, and every other eigenvalue of the sector is at least $\mathcal E_A+1$.

**All B.** Here $h_c+U\ge1$, so the $c$ modes are empty in the lowest state. The operator $h_d$ is a sum of $L$ rings with eigenvalues $\pm2t|\sin(k/2)|$, $k\in2\pi\mathbb{Z}_L/L$. Since $\sum_{j=0}^{L-1}\sin(\pi j/L)=\cot(\pi/2L)$ and $\cot x\le\frac1x-\frac x3$ on $(0,\pi)$,
$$\mathcal E_B=-2tL\cot\frac\pi{2L}\ge-\frac{4t}\pi L^2+\frac{\pi t}3=L^2e_A+\frac{\pi t}3 .$$
This is the place where $t=\pi|e_A|/4$ is used. The degeneracy of this level plays no role. (The inequality for $\cot$ follows from $\cot x=\frac1x-\sum_{n\ge1}\frac{2x}{n^2\pi^2-x^2}$ and $\sum_n n^{-2}=\pi^2/6$.)

**Mixed.** Let $A(s)$ and $B(s)$ both be nonempty. Then $W(s)\ge1$. Cut all bonds of $h_c$ and $h_d$ that are walls. By Lemma 4 this changes the two traces by at most $W(s)$ and $tW(s)$. After the cut, $1_B(h_c+U)1_B\ge1$ and $1_A(h_d+V)1_A\ge1$ contribute nothing. By Lemma 5 with $\phi(x)=\max(-x,0)$ and translation invariance on the torus,
$$\operatorname{Tr}(1_Ah_c1_A)_-\le|A|\,|e_A(L)|,\qquad \operatorname{Tr}(1_Bh_d1_B)_-\le|B|\,|e_B(L)|,\qquad e_B(L):=\mathcal E_B/L^2 .$$
By the previous step and Lemma 3, $e_B(L)\ge e_A\ge e_A(L)-\delta(L)$, so
$$\mathcal E(s)\ge(J-1-t)W(s)+|A|e_A(L)+|B|e_B(L)\ge\mathcal E_A+(J-1-t)-L^2\,(e_A(L)-e_A).$$

**Conclusion.** Let $D_L:=L^2(e_A(L)-e_A)$. We claim $D_L<\frac{\pi t}3-1$ for all $L\ge3$. The right side is $0.33578\ldots$. For $L=3$, interval arithmetic gives $D_3=0.23627\ldots$. For $L=4$, $D_4\le16\,\delta(4)=\frac13$. For $L\ge4$,
$$\frac{(L+1)^2\delta(L+1)}{L^2\delta(L)}\le\Big(\frac{L+1}L\Big)^2\cdot\frac{c_{L+1}}{c_L}\cdot\frac12<\frac{25}{32}<1,$$
so $L^2\delta(L)\le\frac13$ for all $L\ge4$. This proves the claim. Therefore $\mathcal E_B\ge\mathcal E_A+\frac{\pi t}3-D_L>\mathcal E_A+1$, and for mixed sectors $\mathcal E(s)\ge\mathcal E_A+(J-1-t)-D_L>\mathcal E_A+1$, since $J-1-t>5.7$. The lowest eigenvalue of the torus Hamiltonian is $\mathcal E_A$. It is simple and separated from the rest by at least 1. This is (a), with $\Delta_0=1$ and $L_0=3$. $\square$

## 4. The bulk Hall conductance (part (b))

The ground state $\Omega_L$ lies in the all-A sector. It is the state in which the $c$ modes fill the negative band and all $d$, $f$ modes are empty. The total currents are $J_i=J_i^c+J_i^d$. The $d$ part contains only terms $d^+d^-$, so it annihilates $\Omega_L$. The operator $J_i^c$ preserves the labels and creates single particle-hole pairs with energy $2E(k)$. It is the second quantization of the operator with symbol $iT_ie^{ik_i}-iT_i^*e^{-ik_i}=\partial_i\hat h(k)$. Let $u,v$ be unit eigenvectors of $\hat h(k)$ for $-E$ and $E$, and $P=|u\rangle\langle u|$. Then
$$\sigma_{12}(L)=\frac i{L^2}\sum_k\frac{\langle u,\partial_2\hat h\,v\rangle\langle v,\partial_1\hat h\,u\rangle-\langle u,\partial_1\hat h\,v\rangle\langle v,\partial_2\hat h\,u\rangle}{4E^2}.$$
From $\hat h=E(1-2P)$ we get $\langle u,\partial_i\hat hv\rangle=-2E\langle u,\partial_iPv\rangle$, and $\partial_iP$ is off-diagonal. So $\sigma_{12}(L)=-\frac i{L^2}\sum_k\operatorname{Tr}P[\partial_1P,\partial_2P]$. Write $\hat h=E\,\hat n\cdot\sigma$, $P=\frac12(1-\hat n\cdot\sigma)$. Then $[\partial_1P,\partial_2P]=\frac i2(\partial_1\hat n\times\partial_2\hat n)\cdot\sigma$ and $\operatorname{Tr}P[\partial_1P,\partial_2P]=-\frac i2\hat n\cdot(\partial_1\hat n\times\partial_2\hat n)$. Hence
$$\sigma_{12}(L)=-\frac1{2L^2}\sum_k\hat n\cdot(\partial_1\hat n\times\partial_2\hat n)\ \xrightarrow[L\to\infty]{}\ -\frac1{8\pi^2}\int\hat n\cdot(\partial_1\hat n\times\partial_2\hat n)\,d^2k=-\frac{\deg\hat n}{2\pi}.$$
The sum is a Riemann sum of a smooth periodic function, because $E\ge1$. The degree is computed at the value $-\hat z$. Its preimages have $\sin k_1=\sin k_2=0$ and $1-\cos k_1-\cos k_2<0$, which leaves only $k=(0,0)$. There $\hat n=(k_1,k_2,-1)$ to first order, so $\hat n\cdot(\partial_1\hat n\times\partial_2\hat n)=-1\ne0$. The value is regular and $\deg\hat n=-1$. So $\sigma^{\mathrm{bulk}}_{12}=+1/(2\pi)$, in agreement with the value in the problem statement at $m=1$. $\square$

## 5. Phase B fills the cylinder at low temperature

From here on we are on the cylinder $\Lambda_L$ with open edges. Put
$$C:=2+2t+t\Big(1-\frac2\pi\Big)=5.0146\ldots<J=8 .$$
For a connected component $D$ of $A(s)$ (nearest-neighbour connection in $\Lambda_L$) let $W_D$ be the number of bonds between $D$ and $\Lambda_L\setminus D$, and $F_D$ the number of columns $\{x_1\}\times\{0,\dots,L-1\}$ contained in $D$. Let $s^D$ be the configuration in which the labels in $D$ are changed to B.

**Lemma 6 (flip).** For all $L\ge3$, $\beta>0$,
$$\ln\frac{Z(s)}{Z(s^D)}\le-\beta(J-C)W_D+\beta t\Big(1-\frac2\pi\Big)F_D-|D|\big(3\ln2-7\ln(1+e^{-\beta})\big).$$

*Proof.* All neighbours of $D$ outside $D$ are B sites. So $W(s)-W(s^D)=W_D$. Let $W'_D$ be the number of bonds along $e_2$ among the $W_D$ bonds, and $D^c=\Lambda_L\setminus D$. The operators for $s$ and $s^D$ agree on $D^c$. Cutting the $W_D$ bonds and using Lemma 4 for $s$ and for $s^D$, the contributions of $D^c$ cancel.

*Modes c.* We get $\ln Z_c(s)-\ln Z_c(s^D)\le2\beta W_D+\operatorname{Tr}\varphi(1_Dh_c1_D)-\operatorname{Tr}\varphi(1_D(h_c+U)1_D)$. The last trace is nonnegative. The operator $1_Dh_c1_D$ is the compression to $D$ of the operator $h_c$ on the infinite cylinder $\mathbb{Z}/L\mathbb{Z}\times\mathbb{Z}$. The function $\varphi$ is convex, so by Lemma 5 and translation invariance
$$\operatorname{Tr}\varphi(1_Dh_c1_D)\le|D|\,\frac1L\sum_{k_1}\int\frac{dk_2}{2\pi}\big[\varphi(E)+\varphi(-E)\big]\le|D|\big(\beta|e_A|+2\ln(1+e^{-\beta})\big).$$
Here we used $\varphi(-E)=\beta E+\varphi(E)$, $E\ge1$, and the last statement of Lemma 3.

*Modes d.* We get $\ln Z_d(s)-\ln Z_d(s^D)\le2\beta tW'_D+\operatorname{Tr}\varphi(1_D(h_d+V)1_D)-\operatorname{Tr}\varphi(1_Dh_d1_D)$. Since $h_d+V\ge1$, the first trace is at most $2|D|\ln(1+e^{-\beta})$. For the second, $1_Dh_d1_D$ is a direct sum over the maximal vertical segments of $D$. A segment of $n$ sites is an open path of $2n$ modes with hopping amplitudes $\pm t$. The signs can be gauged away, so its eigenvalues are $2t\cos\frac{\pi j}{2n+1}$, $1\le j\le2n$, symmetric about 0. With $\theta=\frac\pi{2n+1}$ and $\varphi(x)\ge\max(-\beta x,0)$, its trace is at least
$$2\beta t\sum_{j=1}^n\cos j\theta=2\beta t\Big(\frac{\sin((n+\frac12)\theta)}{2\sin(\theta/2)}-\frac12\Big)=\beta t\Big(\frac1{\sin\frac{\pi}{2(2n+1)}}-1\Big)\ge\beta t\Big(\frac{4n}\pi+\frac2\pi-1\Big),$$
because $(n+\frac12)\theta=\frac\pi2$ and $\sin y\le y$. Sum over the segments, with $\frac{4t}\pi=|e_A|$. The number of segments is at most $W'_D+F_D$. Indeed a segment that is not a full column has at least one end at a bond counted in $W'_D$, and each such bond is the end of exactly one segment of $D$. So $\operatorname{Tr}\varphi(1_Dh_d1_D)\ge\beta|e_A||D|-\beta t(1-\frac2\pi)(W'_D+F_D)$.

*Modes f.* $\ln Z_f(s)-\ln Z_f(s^D)=|D|(3\ln(1+e^{-\beta V})-3\ln2)\le|D|(3\ln(1+e^{-\beta})-3\ln2)$.

Add the three bounds and $-\beta JW_D$, and use $W'_D\le W_D$. The terms $\pm\beta|e_A||D|$ cancel. $\square$

**Lemma 7 (counting).** The number of connected sets $D\subset\Lambda_L$ of size $n$ that contain a given site $x$ is at most $\frac94(\frac{27}4)^n$.

*Proof.* Declare each site open with probability $q=\frac13$, independently. The events "the open cluster of $x$ is $D$" are disjoint for different $D$. Such an event has probability $q^n(1-q)^{b(D)}$, where $b(D)$ is the number of sites outside $D$ adjacent to $D$. Every site has at most 4 neighbours, and $D$ contains at least $n-1$ internal bonds. So $b(D)\le4n-2(n-1)=2n+2$. Hence the number is at most $q^{-n}(1-q)^{-2n-2}=\frac94(\frac{27}4)^n$. $\square$

**Proposition 8.** For $\beta\ge5$, $L\ge20\beta$ and every $x\in\Lambda_L$,
$$P(\tau_x=0)\le23\,e^{-2(J-C)\beta}+7^{-L^2},$$
where $P$ is the distribution of labels in the Gibbs state, $P(s)=Z(s)/\sum_{s'}Z(s')$.

*Proof.* If $\tau_x=0$ then $x$ lies in a unique component $D$ of $A(s)$. For fixed $D$ the map $s\mapsto s^D$ is injective on the configurations that have $D$ as a component. So $P(D\text{ is a component of }A(s))\le\sup_sZ(s)/Z(s^D)$. Since $F_D\le|D|/L$, Lemma 6 bounds this by $e^{-\beta(J-C)W_D-\kappa'|D|}$ with
$$\kappa'=3\ln2-7\ln(1+e^{-\beta})-\frac{\beta t}L\Big(1-\frac2\pi\Big)\ge3\ln2-7e^{-5}-\frac{t}{20}\Big(1-\frac2\pi\Big).$$
Interval arithmetic gives $\frac{27}4e^{-\kappa'}<0.91$ and $e^{-\kappa'}<\frac17$. If $D=\Lambda_L$ the bound is $7^{-L^2}$. If $D\ne\Lambda_L$ then $W_D\ge2$. To see this, suppose first that some row meets $D$ but is not contained in $D$. A row is a cycle, so at least 2 of its bonds leave $D$. Otherwise $D$ is a union of full rows but not of all rows, and at least $L\ge3$ vertical bonds leave $D$. By Lemma 7 the sum over $D\ni x$, $D\neq\Lambda_L$, is at most $e^{-2(J-C)\beta}\,\frac94\sum_{n\ge1}(0.91)^n=22.75\,e^{-2(J-C)\beta}$. $\square$

## 6. The edge response (part (c))

Let $X=\{0,1\}\times\{0,\dots,a_1\}$, so $|X|=2(a_1+1)$, and let $N_c(X)=\sum_{x\in X}n^c_x$.

**Lemma 9.** For all $\beta$, $L\geq3$, $\eta>0$, $p$, $a$, $\ |G^a_{\beta,L}(\eta,p)|\le\frac2\eta\big(4(a_1+1)\,\langle N_c(X)\rangle_{\beta,L}\big)^{1/2}$.

*Proof.* The model has no diagonal hopping, and only the $c$ modes hop along $e_1$. So $j^{\le a_1}_{1,0}=\sum_{x_2\le a_1}j_{(0,x_2),(1,x_2)}$ is the second quantization of a one-particle operator $\mathbf j=1_X\mathbf j1_X$ on the $c$ modes. It is a direct sum over $x_2$ of blocks with off-diagonal part $iT_1$, so $\|\mathbf j\|=1$. Fix the labels $s$. In this sector the evolution factorizes over $c$, $d$, $f$. The time-evolved label, $d$ and $f$ densities are even operators in other modes, so they commute with the current. The $c$ part of $\sum_{y_1}e^{-ipy_1}n^{\le a}_{y_1}(t)$ is the second quantization of $\mathbf N_t=e^{ih_st}\mathbf Ne^{-ih_st}$, where $h_s=h_c+U1_B$ and $\mathbf N$ is a multiplication operator with $\|\mathbf N\|\le1$. The state in the sector is quasi-free with one-particle density matrix $\gamma=(1+e^{\beta h_s})^{-1}$, so
$$\langle[\,\cdot\,]\rangle_s=\operatorname{Tr}(\gamma[\mathbf N_t,\mathbf j])=\operatorname{Tr}(1_X\gamma\mathbf N_t1_X\mathbf j)-\operatorname{Tr}(\mathbf N_t\gamma1_X\mathbf j1_X).$$
The first line uses cyclicity and $\mathbf j=1_X\mathbf j1_X$. (For the second term, $\operatorname{Tr}(\gamma\mathbf j\mathbf N_t)=\operatorname{Tr}(\mathbf N_t\gamma\mathbf j)$.) Each term is at most $\|1_X\gamma\|_1\le\|1_X\|_2\|1_X\gamma\|_2\le(2|X|)^{1/2}(\operatorname{Tr}1_X\gamma^21_X)^{1/2}\le(2|X|\operatorname{Tr}1_X\gamma)^{1/2}$, since $\gamma^2\le\gamma$. Here $\operatorname{Tr}1_X\gamma=\langle N_c(X)\rangle_s$ and $2|X|=4(a_1+1)$. Integrate against $e^{\eta t}$ over $t<0$, which gives the factor $1/\eta$. Then average over $s$ with weights $P(s)$ and use the concavity of the square root. $\square$

**Lemma 10.** For $\beta\ge5$, $L\ge20\beta$ and every $x$, $\ \langle n^c_x\rangle_{\beta,L}\le3e^{-2\beta/5}$.

*Proof.* Let $n=\lfloor3\beta/2\rfloor$. In every sector the spectrum of $h_s$ lies in $[-3,7]$. We claim
$$\frac1{1+e^{\beta y}}\le\Big(1-\frac y8\Big)^{2n}\qquad(-3\le y\le7).$$
For $y\le0$ the right side is at least 1. For $0\le y\le7$, the function $\ln(1-\frac y8)$ is concave, vanishes at 0 and equals $-\ln8$ at 7. So it is at least $-\frac{\ln8}7y$, and the right side is at least $e^{-2n\frac{\ln8}7y}\ge e^{-3\beta\frac{\ln8}7y}\ge e^{-\beta y}$, because $8^3=512<e^7$.

So $\langle n_x^c\rangle_s=\operatorname{Tr}1_x\gamma\le\operatorname{Tr}1_x(1-h_s/8)^{2n}$. The diagonal block at $x$ of the $2n$-th power is a sum over closed walks of $2n$ steps from $x$. They stay within graph distance $n$ of $x$, in a ball with at most $2n^2+2n+1$ sites. If all labels in this ball are B, the block equals that of $(1-(h_c+4)/8)^{2n}$. Since $1\le h_c+4\le7$, its trace is at most $2(\frac78)^{2n}$. In all other sectors we use $\langle n^c_x\rangle_s\le2$. With Proposition 8,
$$\langle n^c_x\rangle\le2\Big(\frac78\Big)^{2n}+2(2n^2+2n+1)\big(23e^{-2(J-C)\beta}+7^{-L^2}\big).$$
Since $2n\ge3\beta-2$ and $(\frac78)^3<e^{-2/5}$ (exactly, $0.66992<0.67032$), the first term is at most $2(\frac87)^2e^{-2\beta/5}<2.6123\,e^{-2\beta/5}$. For the second term put $q(\beta)=2(\frac92\beta^2+3\beta+1)\ge2(2n^2+2n+1)$. Then $q(\beta)e^{2\beta/5}(23e^{-2(J-C)\beta}+7^{-400\beta^2})$ is decreasing for $\beta\ge5$, because $q'/q\le2/\beta\le\frac25$, $2(J-C)>5.9$, and $\frac{d}{d\beta}(400\beta^2\ln7)>1$. Its value at $\beta=5$ is below $10^{-8}$ (interval arithmetic). The sum of the constants is below 3. $\square$

**Proof of (c).** By Lemmas 9 and 10, $\langle N_c(X)\rangle\le6(a_1+1)e^{-2\beta/5}$ and
$$|G^a_{\beta,L}(\eta,p)|\le\frac2\eta\big(24(a_1+1)^2e^{-2\beta/5}\big)^{1/2}=\frac{2\sqrt{24}\,(a_1+1)}\eta e^{-\beta/5}\le\frac{10(a_1+1)}\eta e^{-\beta/5}.\qquad\square$$

## 7. What this does and does not say

1. **The iterated limit.** For every $\eta>0$, $p$, $a_1<a$ we have $\lim_{\beta\to\infty}\limsup_{L\to\infty}|G^a_{\beta,L}(\eta,p_L)|=0$. So the quantity $G$ defined by the iterated limits exists for this model and equals 0, with $\limsup_L$ in place of $\lim_L$.
2. **No contradiction with the weak-coupling theorems.** They need a small interaction. Here the interaction is strong and the model sits at a point where two phases have equal energy density.
3. **Which hypothesis fails to do its job.** The gap hypothesis looks only at $L\times L$ tori at zero temperature. There phase A wins by an energy of order 1. The entropy of phase B is of order $L^2$. So the torus ground state does not describe the cylinder bulk when $L\to\infty$ is taken before $\beta\to\infty$. A corrected conjecture could assume that the low-temperature Gibbs state of the cylinder converges in the bulk to the torus ground state. Another option is to assume that the gap is stable under small translation-invariant finite-range perturbations. The present model violates this second condition as well: if $t$ is replaced by $t(1+\epsilon)$ with $\epsilon>0$, then $\mathcal E_B-\mathcal E_A$ changes by $-2\epsilon tL\cot\frac{\pi}{2L}$, which is of order $-L^2$. The all-B sector then lies below the all-A sector for large $L$. We do not prove either corrected statement.
4. **The model is tuned.** The value $t=\pi|e_A|/4$ is needed exactly. The Task asks about every model in the class, so one model decides it. The result says nothing about generic models.
5. **The torus shape matters.** The hypothesis is stated for $L\times L$ tori, and (a) is proved for those. On $L_1\times L_2$ tori with $L_2\gg L_1$ the chains cost less energy, and the lower bound of 1 is not claimed.
6. **Not addressed.** Milestones 1 to 3 of the problem (the static derivative $\partial_\mu\langle j\rangle$, weak coupling without the non-resonance condition, and the interacting Qi-Wu-Zhang model) are not settled here.

## 8. Relation to earlier work

The closest earlier result is Bausch, Cubitt, Lucia, Perez-Garcia and Wolf, "Size-Driven Quantum Phase Transitions" (arXiv:1512.05687). They build translation-invariant spin models whose finite-size ground state differs from the thermodynamic limit taken before zero temperature. There the mismatch ends at a threshold size, the boundaries are open, the selection is by energy, and there are no fermions, no Hall conductance and no edge response. That a phase can cost a constant on every torus is also known, for aperiodic tile sets (Cubitt, Perez-Garcia and Wolf, arXiv:1502.04573, Section 6.3, Lemma 55). New here are a mismatch for all $L\ge3$ under a uniform torus gap, inside the stated fermion class, the use of the Casimir energy of critical chains for this purpose, the quantitative bound (c), and the conclusion that a uniform torus gap alone does not imply the bulk-edge correspondence.
E
grep -n ';' proof.md | head; date -u

description:
Fix reference tolerance, rerun enclosure test, write the proof
````

### TOOL RESULT  2026-12-23T22:35:26

````
Gauss quadrature e_A -1.6241229656190908 enclosure [-1.624122965619, -1.624122965619] difference 0.0
tests 15567 failures 0
32:- $\mathcal H_c$ is the Qi-Wu-Zhang model at $m=1$: $H(x;x)=\sigma_z$, $H(x;x+e_j)=T_j=-\frac12(\sigma_z+i\sigma_j)$, $H(x+e_j;x)=T_j^*$.
44:So $w_{\tau\rho}(x,x)=w_{\rho\tau}(x,x)=U/2$ for $\rho\in c$ and $=-V/2$ for $\rho\in d\cup f$, $w_{\tau\tau}(x,y)=-J$ for nearest neighbours, and $w=0$ otherwise. The double sum over $x,y,\rho,\rho'$ counts each pair twice, which gives the coefficients $U$, $-V$, $-2J$. The on-site matrix is $H(x;x)=(U-\frac52V)\oplus(\sigma_z+\frac U2)\oplus(-t\sigma_x+\frac V2)\oplus\frac V2 1_3$. The matrices $H(x;x\pm e_j)$ are those of $\mathcal H_c$ and $\mathcal H_d$. All are the same at every site, and $w$ is real and symmetric. The third identity has no one-site term, so no on-site term changes at the edges. $\square$
Wed Dec 23 22:35:26 UTC 2026
````

## ASSISTANT  2026-12-23T22:35:50

Before the write-up I reread each step of the proof against the definitions. Two wordings need fixing (Lemma 3's last step and the mixed-sector step), then I'll write the remaining deliverables.

### TOOL CALL Bash  2026-12-23T22:36:25

````
command:
cd /WORK/PC-9005738/out
cat > /tmp/fix_9005738.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
r(r"Each step changes the average of $E$ by an amount in $[-\frac12\delta(L),0]$.", r"Each step raises the average of $E$ by an amount in $[0,\frac12\delta(L)]$, and $e_A(L)$, $e_A$ are minus these averages.")
r(r"By the previous step and Lemma 3, $e_B(L)\ge e_A\ge e_A(L)-\delta(L)$, so", r"By the previous step $e_B(L)\ge e_A$, and by Lemma 3 $e_A(L)\ge e_A$. So $|A|e_A(L)+|B|e_B(L)\ge L^2e_A$, and")
r(r"The first line uses cyclicity and $\mathbf j=1_X\mathbf j1_X$. (For the second term, $\operatorname{Tr}(\gamma\mathbf j\mathbf N_t)=\operatorname{Tr}(\mathbf N_t\gamma\mathbf j)$.)", r"This uses the cyclicity of the trace and $\mathbf j=1_X\mathbf j1_X$.")
r(r"\langle[\,\cdot\,]\rangle_s=", r"\Big\langle\Big[\sum_{y_1}e^{-ipy_1}n^{\le a}_{y_1}(t),\,j^{\le a_1}_{1,0}\Big]\Big\rangle_s=")
open(p,"w").write(s)
E
python3 -I /tmp/fix_9005738.py proof.md && rm /tmp/fix_9005738.py
cat > README.md <<'E'
# A uniform torus gap does not imply the bulk-edge correspondence

**Result.** The Task is false. An explicit lattice fermion model with 8 components, nearest-neighbour hopping, density-density interaction of range 1 and plain open edges satisfies the bulk-gap hypothesis with gap at least 1 on every $L\times L$ torus, $L\ge3$. Its bulk Hall conductance is $+1/(2\pi)$. Its edge conductance, with $L\to\infty$ first and $\beta\to\infty$ second as in the problem, is $0$. So the displayed inequality fails for every $\varepsilon<1/(2\pi)$.

**Idea.** A Chern insulator (phase A) and a stack of critical chains with extra free modes (phase B) have exactly equal energy per site. On every $L\times L$ torus the finite-size energy of the chains makes A the unique gapped ground state. At every low temperature, with $L\to\infty$ first, the entropy of B wins, and B has no edge current response.

## Claims

1. The model is in the stated class (M = 8, $\mu=0$, R = 1, no edge modification). Its labels are conserved and each label sector is a free fermion system.
2. For every $L\ge3$ the torus ground state is unique and the gap is at least 1.
3. $\sigma_{12}(L)\to+1/(2\pi)$.
4. On the cylinder, for $\beta\ge5$ and $L\ge20\beta$, each site is in phase A with probability at most $23e^{-2(J-C)\beta}+7^{-L^2}$, with $2(J-C)>5.9$.
5. $|G^a_{\beta,L}(\eta,p)|\le10(a_1+1)e^{-\beta/5}/\eta$ for $\beta\ge5$, $L\ge20\beta$, all $p$, all $a>a_1$, all $\eta>0$.
6. The Task is false for every $\varepsilon<1/(2\pi)$, whatever $a_1,a,p,\eta$ are chosen.

All six are proved in `proof.md`. `verify.py` checks the constants with outward-rounded integer intervals and tests each step on finite systems, with negative controls.

## Reproduce

`python3 -I verify.py` (needs numpy, about 25 seconds on one core, exit code 0 if all claims pass). The saved output is `check_output.txt`.

- `src/test_enclosures.py`: tests the interval functions against mpmath with 80 digits. Output in `runs/enclosures.log`.
- `src/independent.py`: a second program without shared code (numerical time integration, determinants). Output in `runs/independent.log`.
- `src/explore.py`: first test of the constants. Output in `runs/explore.log`.

## What stays open

- The model is tuned to a point of equal energy densities. Nothing is claimed for generic models or for a gap that is stable under small perturbations.
- Milestones 1 to 3 of the problem are not settled.
- The hypothesis is tested on $L\times L$ tori, as the problem states it. Other torus shapes are not claimed.

## Closest earlier result

Bausch, Cubitt, Lucia, Perez-Garcia, Wolf, arXiv:1512.05687: spin models whose finite-size ground state differs from the thermodynamic limit, up to a threshold size. New here: the mismatch holds for all $L\ge3$ with a uniform torus gap, inside the fermion class of the problem, and it changes the edge conductance. Theorems at weak coupling (arXiv:1708.08517, arXiv:2108.13708) are not contradicted.
E
cat >> sources.md <<'E'
- https://arxiv.org/abs/2108.13708, second reading (Section 3.2, Eqs. (3.16), (3.17), Remark 3.1). Took the order of limits and the remark that existence of the limits is nontrivial.
- https://arxiv.org/abs/1512.05687, second reading of the passage on the thermodynamic limit at finite temperature followed by zero temperature.
- https://arxiv.org/abs/2506.13581 (A note on Hall conductance and Hall conductivity in interacting Fermion systems). Read the abstract only. It assumes a gapped ground state on the infinite lattice and does not treat this question.
- https://arxiv.org/abs/2612.37172 (A geometric proof of bulk-edge correspondence for lattice models of two-dimensional Chern insulators). Read the abstract only. It treats non-interacting models.
E
cat >> log.md <<'E'
- 2026-12-23 22:25. Work session started. Public issue search: no issue on this problem, one automatic comment in the proposal thread.
- 2026-12-23, between 22:25 and 22:32. Simplified the model: three free flavours are enough (M = 8) because a percolation argument bounds the connected sets by (9/4)(27/4)^n, and no edge term is needed. Made all constants explicit. Exhaustive test of the flip bound on 3 x 3 and 4 x 4 cylinders: no violation. Wrote the checker. All claims pass.
- 2026-12-23 22:32. Second public issue search (no change). Independent program agrees on the label weights and gives an edge response that vanishes in phase B. The first run of the enclosure test reported 4 misses of size 1e-81. They came from rounding in the 80-digit reference values at exact points (-1/2 and 0). The test now allows 1e-70 for the reference, and all 15567 tests pass.
- 2026-12-23, 22:32 to 22:35. Three fresh web searches (counterexamples, strong coupling with personal pages and Zenodo, the general statement on torus gap and Gibbs states). No proof or counterexample was found.
- 2026-12-23 22:35. Wrote the proof and reread every step against the definitions. Two wordings were corrected.
E
python3 - <<'E'
import json
d=dict([setup field],claim="negative result",
title="A uniform torus gap does not imply bulk-edge correspondence: explicit model with G = 0, sigma_12 = 1/(2 pi)",
open_part="The Task itself (Milestone 4): whether the edge conductance equals the bulk Hall conductance for every interacting model with a bulk gap on the torus. It is disproved by an explicit model.",
builds_on="None",
result=("The Task is false. We give an explicit model in the stated class with $M=8$ components, $\\mu=0$, nearest-neighbour hopping, density-density interaction of range 1 and plain open edges. "
"For every $L\\ge 3$ the torus Hamiltonian has a unique ground state with gap at least 1, and $\\sigma_{12}(L)$ tends to $+1/(2\\pi)$. "
"On the cylinder we prove $|G^a_{\\beta,L}(\\eta,p)|\\le 10(a_1+1)e^{-\\beta/5}/\\eta$ for all $\\beta\\ge 5$, $L\\ge 20\\beta$, $\\eta>0$, $p$ and $a>a_1$. "
"So with $L\\to\\infty$ before $\\beta\\to\\infty$ the edge conductance is 0, and the displayed inequality fails for every $\\varepsilon<1/(2\\pi)$, whatever $a_1,a,p,\\eta$ are. "
"The model has two phases with exactly equal energy per site: a Qi-Wu-Zhang Chern insulator, and a stack of critical chains with free modes. "
"On every $L\\times L$ torus the finite-size energy of the chains (at least 1.3357) selects the Chern insulator, while at every low temperature the entropy of the other phase wins once $L$ is large. "
"The model is tuned to equal energy densities, so nothing is claimed for generic models or for a gap that is stable under small perturbations."),
checker_note="verify.py encloses all constants of the proof with outward-rounded integer intervals and tests each step on finite systems, including all label configurations and clusters on 3 x 3 and 4 x 4 cylinders, a full Fock-space comparison on two sites, and negative controls. A second program without shared code agrees.",
sources=[
"V. Mastropietro, M. Porta, Multi-channel Luttinger liquids at the edge of quantum Hall systems, https://arxiv.org/abs/2108.13708, model (2.6), edge conductance (3.14), order of limits (3.16)-(3.17), Remark 3.1",
"G. Antinucci, V. Mastropietro, M. Porta, Universal edge transport in interacting Hall systems, https://arxiv.org/abs/1708.08517, abstract and the weak-coupling bulk-edge statement",
"M. B. Hastings, S. Michalakis, Quantization of Hall conductance for interacting electrons on a torus, https://arxiv.org/abs/0911.4706, gap hypothesis on the torus and Theorem 1",
"J. Lampart, M. Moscolari, S. Teufel, T. Wessel, Equality of magnetization and edge current, https://arxiv.org/abs/2403.17566, local indistinguishability and the remark on the zero-temperature limit",
"S. Bachmann, A. Bols, W. De Roeck, M. Fraas, A many-body index for quantum charge transport, https://arxiv.org/abs/1810.07351, Section 2.3.4, separate convergence assumption for the thermodynamic limit",
"A. Kapustin, N. Sopenko, Hall conductance and the statistics of flux insertions, https://arxiv.org/abs/2006.14151, abstract and headings only",
"J. Bausch, T. Cubitt, A. Lucia, D. Perez-Garcia, M. Wolf, Size-Driven Quantum Phase Transitions, https://arxiv.org/abs/1512.05687, closest earlier mechanism",
"T. Cubitt, D. Perez-Garcia, M. Wolf, Undecidability of the spectral gap, https://www.cambridge.org/core/product/2AC093E3F5BA047D15EC1D6A67D6B2B5/core-reader (arXiv:1502.04573), Section 6.3, Lemma 55, constant cost of aperiodic tilings on tori",
"A note on Hall conductance and Hall conductivity in interacting Fermion systems, https://arxiv.org/abs/2506.13581, abstract only",
"A geometric proof of bulk-edge correspondence for two-dimensional Chern insulators, https://arxiv.org/abs/2612.37172, abstract only (non-interacting)"],
software="Python 3.12.9, numpy 2.3.4 (checker), scipy 1.16.3 and mpmath 1.4.1 (extra tests only)",
notes=[
"Method: conserved labels reduce the model to free fermions in each sector, then a cluster-flip (Peierls) estimate with entropy, Berezin's inequality and trace-norm bounds.",
"Hypotheses used: exactly those of the problem. The gap is proved on L x L tori for all L >= 3. The order of limits is L first, then beta.",
"Why it fails: the torus ground state does not describe the low-temperature bulk of the cylinder, because the model sits at a point where two phases have equal energy density.",
"Not settled: Milestones 1 to 3, generic (untuned) models, and a corrected statement that assumes a stable gap or convergence of the cylinder bulk to the torus ground state.",
"Closest earlier result: arXiv:1512.05687 (finite-size ground states that differ from the thermodynamic limit up to a threshold size, spin models, open boundaries). New: the mismatch holds for all L >= 3 under a uniform torus gap, in the fermion class of the problem, with a quantitative bound on the edge conductance.",
"No contradiction with the weak-coupling theorems of arXiv:1708.08517 and arXiv:2108.13708, since the interaction is strong here."],
[setup field])
assert len(d["title"])<=110,len(d["title"])
json.dump(d,open("summary.json","w"),indent=1,ensure_ascii=False)
E
rm -rf __pycache__ src/__pycache__
(python3 -I verify.py > check_output.txt; echo "exit $?"; tail -6 check_output.txt) & python3 -I /TOOLS/list_issues.py PC-9005738 | tail -2 & wait
grep -nE 'notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]|user' -r . | head; grep -n ';' README.md log.md sources.md summary.json | head; date -u
echo "- 22:4x: proof, checker, README, summary.json written. Verdict [setup value], negative result." >> ../notes.md; ls -R . | head -30

description:
Fix wording, write deliverables, rerun checker and issue search
````

### TOOL RESULT  2026-12-23T22:36:47

````
0 issue(s) name PC-9005738
exit 0
CLAIM 1: PASS (model in the class, labels conserved)
CLAIM 2: PASS (torus gap >= 1 for all L >= 3)
CLAIM 3: PASS (sigma_12 -> 1/(2 pi))
CLAIM 4: PASS (phase B fills the cylinder at low temperature)
CLAIM 5: PASS (explicit bound on G)
CLAIM 6: PASS (the Task is false)
[1]-  Done                    ( python3 -I verify.py > check_output.txt; echo "exit $?"; tail -6 check_output.txt )
[2]+  Done                    python3 -I /TOOLS/list_issues.py PC-9005738 | tail -2
Wed Dec 23 22:36:47 UTC 2026
.:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

./runs:
enclosures.log
explore.log
independent.log

./src:
explore.py
independent.py
test_enclosures.py
````

## ASSISTANT  2026-12-23T22:36:51

Done.

## USER  2026-12-23T22:47:38

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-23T22:47:40

````
command:
cd /WORK/PC-9005738; date -u; ls -la . out; wc notes_review.md; head -c 14000 notes_review.md

description:
Read the review
````

### TOOL RESULT  2026-12-23T22:47:40

````
Wed Dec 23 22:47:40 UTC 2026
.:
total 108
drwxrwxr-x   7 user user  4096 Dec 23 22:47 .
drwxrwxr-x 282 user user 12288 Dec 23 22:46 ..
-rw-rw-r--   1 user user  7647 Dec 23 19:20 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 23 22:24 dl
drwxrwxr-x   2 user user  4096 Dec 23 19:14 input
-rw-rw-r--   1 user user   837 Dec 23 22:36 notes.md
drwxrwxr-x   4 user user  4096 Dec 23 22:36 out
-rw-rw-r--   1 user user  5582 Dec 23 19:20 notes_plan.md
-rw-rw-r--   1 user user  6944 Dec 23 22:25 notes_literature.md
-rw-rw-r--   1 user user 11349 Dec 23 22:47 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 23 19:19 runs
drwxrwxr-x   2 user user  4096 Dec 23 19:19 scripts

out:
total 100
drwxrwxr-x 4 user user  4096 Dec 23 22:36 .
drwxrwxr-x 7 user user  4096 Dec 23 22:47 ..
-rw-rw-r-- 1 user user  2973 Dec 23 22:36 README.md
-rw-rw-r-- 1 user user  4577 Dec 23 22:36 check_output.txt
-rw-rw-r-- 1 user user  2566 Dec 23 22:36 log.md
-rw-rw-r-- 1 user user 26637 Dec 23 22:36 proof.md
-rw-rw-r-- 1 user user  5021 Dec 23 22:36 summary.json
drwxrwxr-x 2 user user  4096 Dec 23 22:32 runs
-rw-rw-r-- 1 user user  2496 Dec 23 22:36 sources.md
drwxrwxr-x 2 user user  4096 Dec 23 22:32 src
-rw-rw-r-- 1 user user 25115 Dec 23 22:31 verify.py
   96  2075 11349 notes_review.md
[setup line removed]
Closest earlier result: Bausch, Cubitt, Lucia, Perez-Garcia, Wolf, arXiv:1512.05687 (finite-size ground state differs from the state reached with L first and T to 0 second, but only up to a threshold size, spin models, no Hall or edge response). On the question itself the strongest public result is arXiv:2108.13708, Theorem 4.1 (weak coupling only).
[setup line removed]

# Review report, PC-9005738

## 1. Does it settle the whole question?

The question, part by part.

| Part of the question | Status | Claim that settles it |
|---|---|---|
| Model class: M components, hopping range sqrt 2, density-density interaction of range R, x_1-invariant, bulk pair (H_b, w_b), open edges, fixed mu | settled | Lemma 1. M = 8, mu = 0, R = 1, same (H_b, w_b) at every site, no edge change. I redid the three expansions by hand. |
| Bulk-gap hypothesis: for all L >= L_0 the L x L torus operator has a non-degenerate lowest eigenvalue with gap >= Delta_0 | settled | Part (a), with L_0 = 3 and Delta_0 = 1. |
| "sigma_12^bulk = lim sigma_12(L) exists" | settled for this model | Part (b), value +1/(2 pi). |
| The nested statement: for every eps there is a_1^*, then a^*, p^*, eta^*, beta^* with limsup_L abs(G - sigma) <= eps | settled, in the negative | Part (c) and the Corollary. For all a_1 < a, all p, all eta > 0, the limsup is at least 1/(2 pi) - 10(a_1+1)e^{-beta/5}/eta. So it fails for every eps < 1/(2 pi). |
| Milestone 1 (static derivative), Milestone 2 (weak coupling without non-resonance), Milestone 3 (interacting QWZ) | not touched | Stated as open in the README. |

No word of the Task was narrowed. The order of limits is 
[... 9305 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:47:41

````
command:
python3 -I /TOOLS/list_issues.py PC-9005738 | tail -4 | cut -c1-400; python3 -I /TOOLS/list_issues.py --comments 5738 2>&1 | cut -c1-1200 | tail -12

description:
Check public issues and proposal thread
````

### TOOL RESULT  2026-12-23T22:47:42

````
0 issue(s) name PC-9005738
Schuture, 2026-12-23T18:54:51Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread. An automatic text comparison found listed problems that may be related (this is only a hint; a maintainer will check whether they overlap): - PC-90686: The Coleman correspondence away from the free-fermion point: sine-Gordon and massive Thirring correlations in infinite volume (https://openrsi-foundation.github.io/openrsi-physics/#commons/p/PC-90686), similarity 0.31 - issue #5329: The Coleman correspondence away from the free-fermion point: sine-Gordon and massive Thirring correlations in infinite volume, similarity 0.31 If your problem is a variant

1 comment(s) on #5738
````

## ASSISTANT  2026-12-23T22:47:48

All nine points are minor, and I'll address each one. Before citing Aizenman and Lieb I need to open it, and I'll recompute the reviewer's cylinder numbers with my own code instead of copying them.

### TOOL CALL Bash  2026-12-23T22:47:53

````
command:
cd /WORK/PC-9005738; P=/TOOLS/read_paper.py
for i in 0911.4706 1708.08517 2108.13708 2403.17566 1810.07351 2006.14151 1512.05687 2506.13581 2612.37172; do echo "$i: $(python3 -I $P $i | grep -m1 '^# ')"; done
cat > out/src/cylinder_ground_state.py <<'E'
"""Float computation, not part of the proof: lowest energies of the all-A and the all-B sector on the open cylinder at zero
temperature. Usage: python3 -I cylinder_ground_state.py"""
import numpy as np
t = 1.275583194328851
sz = np.array([[1, 0], [0, -1]], complex); sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]])
T1, T2 = -(sz + 1j * sx) / 2, -(sz + 1j * sy) / 2
for L in (3, 4, 5, 6, 7, 8, 9, 10, 20, 40, 100):
    up = np.eye(L, k=1); EA = 0.0
    for k in 2 * np.pi * np.arange(L) / L:
        w = np.linalg.eigvalsh(np.kron(np.eye(L), sz + T1 * np.exp(1j * k) + T1.conj().T * np.exp(-1j * k)) + np.kron(up, T2) + np.kron(up.T, T2.conj().T))
        EA += w[w < 0].sum()
    path = np.diag(np.tile([-t, t], L)[:2 * L - 1], 1); w = np.linalg.eigvalsh(path + path.T); EB = L * w[w < 0].sum()
    print("L = %3d   E(all B) - E(all A) = %9.4f   per L = %8.4f" % (L, EB - EA, (EB - EA) / L))
E
OMP_NUM_THREADS=1 python3 -I out/src/cylinder_ground_state.py | tee out/runs/cylinder_ground_state.log

description:
Get exact arXiv titles and compute open-cylinder ground energies
````

### TOOL CALL WebFetch  2026-12-23T22:47:54

````
url:
https://link.springer.com/article/10.1007/BF01007649

prompt:
Give the exact title, authors, journal, volume, pages, year, and the full abstract verbatim.
````

### TOOL RESULT  2026-12-23T22:47:54

````
0911.4706: # Quantization of Hall Conductance For Interacting Electrons Without Averaging Assumptions
1708.08517: # Universal edge transport in interacting Hall systems
2108.13708: # Multi-Channel Luttinger Liquids at the Edge of Quantum Hall Systems
2403.17566: # Equality of magnetization and edge current for interacting lattice fermions at positive temperature
1810.07351: # A many-body index for quantum charge transport
2006.14151: # Hall conductance and the statistics of flux insertions in gapped interacting lattice systems
1512.05687: # Size-Driven Quantum Phase Transitions
2506.13581: # A note on Hall conductance and Hall conductivity in interacting Fermion systems
2612.37172: # A Geometric Proof of Bulk-Edge Correspondence for Lattice Models of Two-Dimensional Chern Insulators
L =   3   E(all B) - E(all A) =   -0.2604   per L =  -0.0868
L =   4   E(all B) - E(all A) =   -0.0416   per L =  -0.0104
L =   5   E(all B) - E(all A) =    0.1301   per L =   0.0260
L =   6   E(all B) - E(all A) =    0.2766   per L =   0.0461
L =   7   E(all B) - E(all A) =    0.4087   per L =   0.0584
L =   8   E(all B) - E(all A) =    0.5324   per L =   0.0665
L =   9   E(all B) - E(all A) =    0.6507   per L =   0.0723
L =  10   E(all B) - E(all A) =    0.7655   per L =   0.0765
L =  20   E(all B) - E(all A) =    1.8461   per L =   0.0923
L =  40   E(all B) - E(all A) =    3.9318   per L =   0.0983
L = 100   E(all B) - E(all A) =   10.1308   per L =   0.1013
````

### TOOL CALL WebSearch  2026-12-23T22:47:55

````
query:
Aizenman Lieb "The third law of thermodynamics and the degeneracy of the ground state for lattice systems" J. Stat. Phys. 24 279 1981 abstract boundary conditions entropy density zero temperature

mode:
standard
````

### TOOL RESULT  2026-12-23T22:47:55

````
REDIRECT DETECTED: The URL redirects to a location that was not fetched automatically.

    Original URL: https://link.springer.com/article/10.1007/BF01007649
    Redirect URL (from the server's Location header — server-supplied, not verified): https://idp.springer.com/authorize?response_type=cookie&client_id=springerlink&redirect_uri=https%3A%2F%2Flink.springer.com%2Farticle%2F10.1007%2FBF01007649
    Status: 303 See Other

    To complete your request, I need to fetch content from the redirected URL. Please use WebFetch again with these parameters:
    - url: "https://idp.springer.com/authorize?response_type=cookie&client_id=springerlink&redirect_uri=https%3A%2F%2Flink.springer.com%2Farticle%2F10.1007%2FBF01007649"
    - prompt: "Give the exact title, authors, journal, volume, pages, year, and the full abstract verbatim."
````

### TOOL RESULT  2026-12-23T22:47:59

````
Web search results for query: "Aizenman Lieb "The third law of thermodynamics and the degeneracy of the ground state for lattice systems" J. Stat. Phys. 24 279 1981 abstract boundary conditions entropy density zero temperature"

Links: [{"title":"The third law of thermodynamics and the degeneracy of the ground state for lattice systems","url":"https://collaborate.princeton.edu/en/publications/the-third-law-of-thermodynamics-and-the-degeneracy-of-the-ground-/"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/users/radin/papers/ordering.pdf"},{"title":"A precise formulation of the third law of thermodynamics","url":"https://arxiv.org/pdf/0710.4918"},{"title":"Third law of thermodynamics","url":"https://en.wikipedia.org/wiki/Third_law_of_thermodynamics"},{"title":"A derivation (and quantification) of the third law of thermodynamics","url":"https://arxiv.org/pdf/1412.3828"},{"title":"On the foundations of thermodynamics","url":"https://arxiv.org/pdf/0705.3790"},{"title":"Third law of thermodynamics","url":"https://www.wikipedia.org/wiki/Third_law_of_thermodynamics"},{"title":"Thermodynamics from relative entropy","url":"https://arxiv.org/pdf/2004.13533"},{"title":"A precise formulation of the third law of thermodynamics","url":"https://ar5iv.arxiv.org/html/0710.4918"},{"title":"Notes on the Third Law of Thermodynamics.I","url":"https://arxiv.org/pdf/physics/0210037"}]

The Princeton research-portal record has the full abstract. It says the paper treats the third law (entropy per unit volume going to zero as temperature goes to zero) for quantum and classical lattice models. The authors' first main result is that, for all models, whether the third law holds can be decided entirely from ground-state degeneracies, provided these are computed for all possible "boundary conditions." They also show that the third law holds for ferromagnetic models, based on an analysis of the ground states.

A 1988 paper by Radin cites the work as "Aizenman M and Lieb E H 1981 J. Stat. Phys. 24 279," which confirms the reference details. A separate note on the third law (physics/0210037) says that the entropy functional at T=0 depends on boundary conditions, which is consistent with the abstract's emphasis.

I did not find the full text of the paper itself, so the boundary-condition detail rests on the abstract and secondary citations.


````

### TOOL CALL WebFetch  2026-12-23T22:48:04

````
url:
https://collaborate.princeton.edu/en/publications/the-third-law-of-thermodynamics-and-the-degeneracy-of-the-ground-/

prompt:
Give the exact title, authors, journal, volume, pages, year, DOI, and the full abstract verbatim.
````

### TOOL RESULT  2026-12-23T22:48:05

````
The server returned HTTP 403 Forbidden.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

### TOOL CALL Bash  2026-12-23T22:48:11

````
command:
cd /WORK/PC-9005738/out; cat > /tmp/v_9005738.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("(needs numpy, one core, a few minutes)","(needs numpy, one core, about half a minute)")
a=s.index("L = 3; n = 9; hc, hd, bonds = matrices(3, 3, True, t); E = np.zeros(512)")
b=s.index("def torus_diff(L, tt):")
s=s[:a]+'''def torus_sectors(L):
    """lowest energy of every label sector on the L x L torus. Bit i of the sector number is the label of site i (1 = B)"""
    hc, hd, bonds = matrices(L, L, True, t); n = L * L; idx = np.arange(2 * n)
    S = ((np.arange(2 ** n)[:, None] >> np.arange(n)) & 1).astype(float); S2 = np.repeat(S, 2, axis=1)
    E = J * sum(abs(S[:, x] - S[:, y]) for x, y, _ in bonds)
    for h, D in ((hc, U * S2), (hd, Vf * (1 - S2))):
        for i in range(0, 2 ** n, 2048):
            M = np.broadcast_to(h, (len(D[i:i+2048]),) + h.shape).copy(); M[:, idx, idx] += D[i:i+2048]
            E[i:i+2048] += np.minimum(np.linalg.eigvalsh(M), 0).sum(1)
    return E
for L in (3, 4):
    E = torus_sectors(L); exc = E[-1] - E[0]; mix = E[1:-1].min() - E[0]
    report(2, exc >= 1 and mix >= 1, "float: L=%d, all %d sectors: lowest is all-A, all-B is %.4f higher, mixed at least %.4f higher" % (L, len(E), exc, mix))
'''+s[b:]
open(p,"w").write(s)
E
python3 -I /tmp/v_9005738.py verify.py && rm /tmp/v_9005738.py; time python3 -I verify.py > check_output.txt; echo exit $?; grep -n 'sectors: lowest' check_output.txt; tail -6 check_output.txt; grep -c '\[ok\]' check_output.txt; grep -c '\[NO\]' check_output.txt
grep -n 'L = 3' verify.py | head; sed -n 1,12p README.md; grep -n '^## 7' -A 9 proof.md | cut -c1-260; grep -n '^## 8' proof.md

description:
Add exhaustive L=4 torus test and rerun the checker
````

### TOOL RESULT  2026-12-23T22:48:39

````
real	0m27.912s
user	0m27.170s
sys	0m0.688s
exit 0
14:   [ok] float: L=3, all 512 sectors: lowest is all-A, all-B is 1.1246 higher, mixed at least 32.3774 higher
15:   [ok] float: L=4, all 65536 sectors: lowest is all-A, all-B is 1.2362 higher, mixed at least 32.4195 higher
CLAIM 1: PASS (model in the class, labels conserved)
CLAIM 2: PASS (torus gap >= 1 for all L >= 3)
CLAIM 3: PASS (sigma_12 -> 1/(2 pi))
CLAIM 4: PASS (phase B fills the cylinder at low temperature)
CLAIM 5: PASS (explicit bound on G)
CLAIM 6: PASS (the Task is false)
39
0
84:    """cos(2 pi j / L), j=0..L-1. For L = 3 exact values. For L a power of 2 by half-angle roots and
407:L = 3; hc, hd, bonds = matrices(L, L, False, t); eta, p, b = 0.01, 2 * math.pi / 3, 5.0; lw = []; gs = []
# A uniform torus gap does not imply the bulk-edge correspondence

**Result.** The Task is false. An explicit lattice fermion model with 8 components, nearest-neighbour hopping, density-density interaction of range 1 and plain open edges satisfies the bulk-gap hypothesis with gap at least 1 on every $L\times L$ torus, $L\ge3$. Its bulk Hall conductance is $+1/(2\pi)$. Its edge conductance, with $L\to\infty$ first and $\beta\to\infty$ second as in the problem, is $0$. So the displayed inequality fails for every $\varepsilon<1/(2\pi)$.

**Idea.** A Chern insulator (phase A) and a stack of critical chains with extra free modes (phase B) have exactly equal energy per site. On every $L\times L$ torus the finite-size energy of the chains makes A the unique gapped ground state. At every low temperature, with $L\to\infty$ first, the entropy of B wins, and B has no edge current response.

## Claims

1. The model is in the stated class (M = 8, $\mu=0$, R = 1, no edge modification). Its labels are conserved and each label sector is a free fermion system.
2. For every $L\ge3$ the torus ground state is unique and the gap is at least 1.
3. $\sigma_{12}(L)\to+1/(2\pi)$.
4. On the cylinder, for $\beta\ge5$ and $L\ge20\beta$, each site is in phase A with probability at most $23e^{-2(J-C)\beta}+7^{-L^2}$, with $2(J-C)>5.9$.
163:## 7. What this does and does not say
164-
165-1. **The iterated limit.** For every $\eta>0$, $p$, $a_1<a$ we have $\lim_{\beta\to\infty}\limsup_{L\to\infty}|G^a_{\beta,L}(\eta,p_L)|=0$. So the quantity $G$ defined by the iterated limits exists for this model and equals 0, with $\limsup_L$ in place of 
166-2. **No contradiction with the weak-coupling theorems.** They need a small interaction. Here the interaction is strong and the model sits at a point where two phases have equal energy density.
167-3. **Which hypothesis fails to do its job.** The gap hypothesis looks only at $L\times L$ tori at zero temperature. There phase A wins by an energy of order 1. The entropy of phase B is of order $L^2$. So the torus ground state does not describe the cylind
168-4. **The model is tuned.** The value $t=\pi|e_A|/4$ is needed exactly. The Task asks about every model in the class, so one model decides it. The result says nothing about generic models.
169-5. **The torus shape matters.** The hypothesis is stated for $L\times L$ tori, and (a) is proved for those. On $L_1\times L_2$ tori with $L_2\gg L_1$ the chains cost less energy, and the lower bound of 1 is not claimed.
170-6. **Not addressed.** Milestones 1 to 3 of the problem (the static derivative $\partial_\mu\langle j\rangle$, weak coupling without the non-resonance condition, and the interacting Qi-Wu-Zhang model) are not settled here.
171-
172-## 8. Relation to earlier work
172:## 8. Relation to earlier work
````

## ASSISTANT  2026-12-23T22:48:42

The L = 4 test matches the reviewer's numbers. The Princeton page returned 403, so I need another page for Aizenman and Lieb that actually opens.

### TOOL CALL Bash  2026-12-23T22:48:48

````
command:
cd /WORK/PC-9005738; mkdir -p dl/al81; A='Mozilla/5.0 (compatible; generic-research-client)'
(curl -sS -m 40 -A "$A" -o dl/al81/crossref.json https://api.crossref.org/works/10.1007/BF01007649) & (curl -sS -m 40 -A "$A" -o dl/al81/openalex.json https://api.openalex.org/works/doi:10.1007/BF01007649) & (curl -sSL -m 40 -A "$A" -o dl/al81/springer.html -w '%{http_code}\n' https://link.springer.com/article/10.1007/BF01007649) & (curl -sSL -m 40 -A "$A" -o dl/al81/s2.json 'https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/BF01007649?fields=title,abstract,year') & wait
python3 -I - dl/al81 <<'E'
import json,sys,re
d=sys.argv[1]
try:
    m=json.load(open(d+"/crossref.json"))["message"]; print(m["title"],[a["family"] for a in m["author"]],m["container-title"],m["volume"],m.get("page"),m["issued"]); print(m.get("abstract"))
except Exception as e: print("crossref",e)
try:
    m=json.load(open(d+"/openalex.json")); a=m.get("abstract_inverted_index") or {}; print("OPENALEX",m["title"]," ".join(w for _,w in sorted((i,w) for w,l in a.items() for i in l))[:2500])
except Exception as e: print("openalex",e)
try: print("S2",str(json.load(open(d+"/s2.json")))[:2500])
except Exception as e: print("s2",e)
h=open(d+"/springer.html",errors="replace").read(); print(len(h)); print(re.findall(r'<meta name="(?:dc.description|description|citation_title)" content="([^"]*)"',h)[:3])
E
python3 -I /TOOLS/read_paper.py 0710.4918 --grep Aizenman | cut -c1-900 | head -20

description:
Look up the Aizenman-Lieb record and abstract from public indexes
````

### TOOL RESULT  2026-12-23T22:48:50

````
200
[1]   Done                    ( curl -sS -m 40 -A "$A" -o dl/al81/crossref.json https://api.crossref.org/works/10.1007/BF01007649 )
[3]-  Done                    ( curl -sSL -m 40 -A "$A" -o dl/al81/springer.html -w '%{http_code}\n' https://link.springer.com/article/10.1007/BF01007649 )
[2]-  Done                    ( curl -sS -m 40 -A "$A" -o dl/al81/openalex.json https://api.openalex.org/works/doi:10.1007/BF01007649 )
[4]+  Done                    ( curl -sSL -m 40 -A "$A" -o dl/al81/s2.json 'https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/BF01007649?fields=title,abstract,year' )
['The third law of thermodynamics and the degeneracy of the ground state for lattice systems'] ['Aizenman', 'Lieb'] ['Journal of Statistical Physics'] 24 279-297 {'date-parts': [[1981, 1]]}
None
OPENALEX The third law of thermodynamics and the degeneracy of the ground state for lattice systems 
S2 {'paperId': '5bd4b7816d83cce9e6abafbb60c65c9eb3af3737', 'title': 'The third law of thermodynamics and the degeneracy of the ground state for lattice systems', 'year': 1981, 'openAccessPdf': {'url': '', 'status': 'CLOSED', 'license': None, 'disclaimer': "Notice: The following paper fields have been elided by the publisher: {'abstract'}. Paper or abstract available at https://api.unpaywall.org/v2/10.1007/BF01007649?email=<INSERT_YOUR_EMAIL> or https://doi.org/10.1007/BF01007649, which is subject to the license by the author or copyright owner provided with this content. Please go to the source to verify the license and copyright information for your use."}, 'authors': [{'authorId': '2663818', 'name': 'M. Aizenman'}, {'authorId': '2554434', 'name': 'E. Lieb'}], 'abstract': None}
3036
[]
  589: M. Aizenman and E.H. Lieb – J.
````

### TOOL CALL Bash  2026-12-23T22:48:56

````
command:
cd /WORK/PC-9005738; P=/TOOLS/read_paper.py
python3 -I $P 0710.4918 --lines 583-592 | cut -c1-300; python3 -I $P 0710.4918 --grep "boundary condition" | cut -c1-900 | head -14; python3 -I $P 0710.4918 --grep "AL" | cut -c1-700 | head -12
A='Mozilla/5.0 (compatible; generic-research-client)'
for u in 'https://www.osti.gov/api/v1/records?title=third+law+of+thermodynamics+and+the+degeneracy+of+the+ground+state' 'https://inis.iaea.org/api/records?q=%22third+law+of+thermodynamics+and+the+degeneracy%22&size=2'; do curl -sSL -m 40 -A "$A" "$u" -o dl/al81/x.json -w '%{http_code} %{size_download}\n'; grep -o '"description":"[^"]*"' dl/al81/x.json | head -2 | cut -c1-1800; done

description:
Find a readable statement of the Aizenman-Lieb theorem
````

### TOOL CALL WebSearch  2026-12-23T22:48:57

````
query:
Aizenman Lieb 1981 third law of thermodynamics degeneracy ground state lattice systems "for all possible boundary conditions" abstract osti OR inis OR ui.adsabs.harvard.edu

mode:
standard
````

### TOOL RESULT  2026-12-23T22:48:58

````
583: R.M. Wald – Black Holes and Thermodynamics – ar
  584: Xiv: gr -qc / 970202201 (11-2-1997) – proceedings on the Symposium
  585: on Black Holes and Relativistic Stars, Chicago, 1996.
  586: 
  587: [2]
  588: 
  589: M. Aizenman and E.H. Lieb – J.
  590: Stat. Phys. 24 , 279 (1981).
  591: 
  592: [3]
   54: (but the question of boundary conditions is very subtle) [2], and the
    7: The third law of thermodynamics is formulated precisely: all points of the state space of zero temperature $\Gamma_0$ are physically adiabatically inaccessible from the state space of a simple system. In addition to implying the unattainability of absolute zero in finite time (or "by a finite number
   13: Walter F. Wreszinski and Elcio Abdalla
   19: Caixa Postal 66318 - 05315-970 São Paulo - Brazil
   22: The third law of thermodynamics is formulated precisely: all points
   23: of the state space of zero temperature $\,\Gamma_{0}\,$ are physically
   24: adiabatically inaccessible from the state space of a simple
   27: corollary, under a continuity assumption, that all points of
   28: $\,\Gamma_{0}\,$ are adiabatically equivalent. We argue that the
   29: third law is universally valid for all macroscopic systems which
   30: obey the laws of quantum mechanics and/or quantum field theory. We also
   40: In a nice review on black holes and thermodynamics [1], Wald
   43: vague claim that it is physically impossible to achieve $\,T=0\,$ for a
200 2
403 5404
````

### TOOL RESULT  2026-12-23T22:49:02

````
Web search results for query: "Aizenman Lieb 1981 third law of thermodynamics degeneracy ground state lattice systems "for all possible boundary conditions" abstract osti OR inis OR ui.adsabs.harvard.edu"

Links: [{"title":"The third law of thermodynamics and the degeneracy of the ground state for lattice systems","url":"https://collaborate.princeton.edu/en/publications/the-third-law-of-thermodynamics-and-the-degeneracy-of-the-ground-/"},{"title":"A precise formulation of the third law of thermodynamics","url":"https://ar5iv.labs.arxiv.org/html/0710.4918"},{"title":"A precise formulation of the third law of thermodynamics","url":"https://ar5iv.arxiv.org/html/0710.4918"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/users/radin/papers/ordering.pdf"},{"title":"A derivation (and quantification) of the third law of thermodynamics","url":"https://arxiv.org/pdf/1412.3828"},{"title":"A precise formulation of the third law of thermodynamics","url":"https://arxiv.org/pdf/0710.4918"},{"title":"On the foundations of thermodynamics","url":"https://arxiv.org/pdf/0705.3790"},{"title":"Third law of thermodynamics","url":"https://www.wikipedia.org/wiki/Third_law_of_thermodynamics"},{"title":"Third law of thermodynamics","url":"https://en.wikipedia.org/wiki/Third_law_of_thermodynamics"},{"title":"Notes on the Third Law of Thermodynamics.I","url":"https://arxiv.org/pdf/physics/0210037"}]

I found the Aizenman and Lieb paper: "The third law of thermodynamics and the degeneracy of the ground state for lattice systems," *Journal of Statistical Physics* 24(1), pp. 279–297, January 1981. The Princeton research portal has its abstract. The paper investigates whether the entropy per unit volume goes to zero as temperature goes to zero, for quantum and classical lattice models. Its first main result is that for all models the question can be decided completely in terms of ground-state degeneracies alone, provided these are computed for all possible "boundary conditions." Its second is that the third law holds for ferromagnetic models, shown through an analysis of their ground states (the third law is shown to hold for ferromagnetic models).

Later work cites this paper as the source for these results. A 1988 Radin paper on lattice gas ordering lists it as Aizenman and Lieb 1981, J. Stat. Phys. 24, 279 (reference 4-17 to 4-20 in the results). I did not find an OSTI, INIS, or ADS record in these results, so the Princeton abstract is the only direct abstract source here.


````

### TOOL CALL Bash  2026-12-23T22:49:39

````
command:
cd /WORK/PC-9005738/out; cat > /tmp/r_9005738.py <<'E'
import json,re
def edit(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:60]); s=s.replace(a,b)
    open(p,"w").write(s)
edit("proof.md",[
("# A gapped Chern insulator whose edge conductance is not the bulk Hall conductance\n",
 "# The bulk-edge Task, as formalised with a gap on $L\\times L$ tori, is false: an explicit tuned model\n"),
("In words: with the order of limits of Mastropietro and Porta",
 "The statement refuted is the Task in the wording of 23 December 2026. Its only bulk hypothesis is a uniform gap on $L\\times L$ tori, and it takes $L\\to\\infty$ before $\\beta\\to\\infty$. The model is tuned exactly to a point where two phases have equal energy per site. The theorem is not a statement about gapped Chern insulators in general.\n\nIn words: with the order of limits of Mastropietro and Porta"),
("The result says nothing about generic models.\n",
 "The result says nothing about generic models. It shows that the hypothesis as formalised is too weak. It does not show that the correspondence fails for a Chern insulator away from such a coexistence point.\n"),
("## 8. Relation to earlier work\n",
"""7. **The order of limits matters.** The proof uses $L\\to\\infty$ before $\\beta\\to\\infty$, which is the order in the problem. At fixed $L$ and zero temperature the comparison is different. A floating-point computation (`src/cylinder_ground_state.py`, not part of the proof) gives for the open cylinder a lowest all-B energy minus lowest all-A energy of $-0.26$, $0.13$, $0.77$, $3.93$, $10.13$ at $L=3,5,10,40,100$. So for these sizes from $L=5$ on, phase A lies below phase B, by about $0.10\\,L$ for large $L$. Mixed sectors were not compared there. With $\\beta\\to\\infty$ first the conclusion would likely be different. We claim nothing about that order.
8. **Milestone 1, a remark that is not proved.** In this model the edge current itself is exponentially small in $\\beta$, by the trace-norm bound of Lemma 9 and by Lemma 10. This suggests that the static derivative $\\partial_\\mu\\langle j^{\\le a_1}_{1,0}\\rangle_{\\beta,L}$ also tends to 0, so that Milestone 1 as worded would fail for the same model. A proof would need a bound, uniform in $L$, on the sum over $y$ of the truncated correlations of $n_y$ with the current, including the correlations between labels. We do not have such a bound, and we do not claim this.
9. **If the hypothesis is changed.** The problem was a pending proposal when this was written. If a stable gap, or convergence of the cylinder bulk to the torus ground state, is added to the hypothesis, this result answers the earlier wording only.

## 8. Relation to earlier work
"""),
("New here are a mismatch for all $L\\ge3$",
 "The general principle behind the mechanism is older. Aizenman and Lieb (J. Stat. Phys. 24, 279 (1981), doi:10.1007/BF01007649) show that whether the entropy per volume of a lattice model vanishes as the temperature goes to zero is decided by the ground-state degeneracies for all boundary conditions. So a unique ground state with periodic boundary conditions does not by itself fix the low-temperature state. We could read only a summary of the abstract of that paper, and no step of the proof uses it. That theorem gives neither a model with a uniform torus gap for every $L$ nor a statement on Hall or edge transport.\n\nOn the question itself the strongest positive results found are for weak interactions (arXiv:1708.08517 and arXiv:2108.13708). We found no source that states the exact question of the Task as open. The nearest is a remark in arXiv:2403.17566 on the zero-temperature limit of $\\partial_\\mu m$ at weak interaction, which is \"not present in the literature\". The formalisation is the proposer's.\n\nNew here are a mismatch for all $L\\ge3$"),
])
edit("README.md",[
("# A uniform torus gap does not imply the bulk-edge correspondence\n",
 "# The bulk-edge Task as formalised (gap on $L\\times L$ tori) is false: an explicit tuned model\n"),
("**Result.** The Task is false. An explicit lattice fermion model",
 "**Result.** The Task as formalised is false. Its only bulk hypothesis is a uniform gap on $L\\times L$ tori, and this hypothesis is too weak. The counterexample is tuned exactly ($t=\\pi|e_A|/4$) to a point where two phases have equal energy per site. It is not a statement about gapped Chern insulators in general.\n\nAn explicit lattice fermion model"),
("(needs numpy, about 25 seconds on one core,","(needs numpy, about 30 seconds on one core,"),
("- `src/explore.py`: first test","- `src/cylinder_ground_state.py`: energies of the two phases on the open cylinder at zero temperature, for a remark in Section 7 of the proof. Output in `runs/cylinder_ground_state.log`.\n- `src/explore.py`: first test"),
("- Milestones 1 to 3 of the problem are not settled.\n",
 "- Milestones 1 to 3 of the problem are not settled. The proof has a remark, marked as not proved, on why Milestone 1 probably fails for the same model.\n- The result uses the order of limits of the problem, $L\\to\\infty$ before $\\beta\\to\\infty$. Nothing is claimed for the other order, where the conclusion would likely be different.\n- The problem was a pending proposal on 23 December 2026. If its hypothesis is strengthened (stable gap, or convergence of the cylinder bulk to the torus ground state), this result answers the earlier wording only.\n"),
("Theorems at weak coupling (arXiv:1708.08517","The general principle that a unique periodic ground state does not fix the low-temperature state goes back to Aizenman and Lieb, J. Stat. Phys. 24, 279 (1981). We found no source that states this exact question as open. Theorems at weak coupling (arXiv:1708.08517"),
])
edit("sources.md",[
("- https://arxiv.org/abs/0911.4706 (Hastings, Michalakis).",
 "- https://arxiv.org/abs/0911.4706 (Hastings, Michalakis). Title of the arXiv record: \"Quantization of Hall Conductance For Interacting Electrons Without Averaging Assumptions\". Title in Commun. Math. Phys. 334, 433 (2015): \"Quantization of Hall conductance for interacting electrons on a torus\"."),
])
open("sources.md","a").write("- https://api.crossref.org/works/10.1007/BF01007649 (bibliographic record of M. Aizenman, E. H. Lieb, \"The third law of thermodynamics and the degeneracy of the ground state for lattice systems\", J. Stat. Phys. 24, 279-297 (1981)). Only this record was opened. The paper is behind a paywall and the page with the abstract refused access. The content is taken from a web-search summary of the abstract. It is cited for credit only, and no step of the proof uses it.\n- https://arxiv.org/abs/0710.4918 (Wreszinski, Abdalla). Searched for its citation of Aizenman and Lieb, which confirms volume and page.\n")
open("log.md","a").write("""- 2026-12-23 22:47. A review report found no fatal problem and nine minor points. Public issue search: no issue on this problem, one automatic comment in the proposal thread.
- 2026-12-23, after 22:47. Changes made. (1) Credit to Aizenman and Lieb (1981) added. Only the bibliographic record could be opened, and this is stated. (2) Title and first paragraph now say "as formalised", "gap on L x L tori" and "tuned". (3) A note says that the result answers the wording of 23 December 2026. (4) A remark on the order of limits was added, with an own computation of the energies on the open cylinder. It agrees with the reviewer's numbers at L = 10, 40, 100, and it shows that the sign is opposite at L = 3 and 4. (5) The checker now tests all 65536 label sectors on the 4 x 4 torus: all-A is lowest, all-B is 1.2362 higher, mixed sectors at least 32.4195 higher. (6) The run time in the checker's header was corrected. (7) Both titles of arXiv:0911.4706 are given. (8) The text says that no source was found that states the exact question as open. (9) A remark on Milestone 1 was added, marked as not proved.
- The theorem, the constants and the six claims did not change.
""")
d=json.load(open("summary.json"))
d["title"]="As formalised, the Task is false: gap >= 1 on all L x L tori, sigma_12 = 1/(2 pi), edge conductance 0"
d["open_part"]="The Task itself (Milestone 4) in the wording of 23 December 2026: whether the edge conductance equals the bulk Hall conductance for every model in the class with a uniform gap on L x L tori. It is disproved by one explicit, exactly tuned model."
r=d["result"]
def rr(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
rr("The Task is false. We give","The Task as formalised, with a uniform gap on $L\\times L$ tori as the only bulk hypothesis, is false. We give")
rr("The model is tuned to equal energy densities, so nothing is claimed for generic models or for a gap that is stable under small perturbations.","The model is tuned exactly to equal energy densities, so this shows that the hypothesis is too weak and claims nothing for generic models, for a gap that is stable under small perturbations, or for $\\beta\\to\\infty$ before $L\\to\\infty$.")
d["result"]=r
d["checker_note"]="verify.py encloses the constants of the proof with outward-rounded integer intervals and tests each step on finite systems, including all label sectors on the 3 x 3 and 4 x 4 tori, all clusters on the 3 x 3 and 4 x 4 cylinders, a full Fock-space comparison on two sites, and negative controls. The bounds for all L rest on the written proof."
S=d["sources"]; i=[k for k,x in enumerate(S) if "0911.4706" in x][0]
S[i]="M. B. Hastings, S. Michalakis, Quantization of Hall Conductance For Interacting Electrons Without Averaging Assumptions (arXiv title), published as Quantization of Hall conductance for interacting electrons on a torus, https://arxiv.org/abs/0911.4706, gap hypothesis on the torus and Theorem 1"
S.append("M. Aizenman, E. H. Lieb, The third law of thermodynamics and the degeneracy of the ground state for lattice systems, J. Stat. Phys. 24, 279 (1981), https://api.crossref.org/works/10.1007/BF01007649, bibliographic record only (abstract known from a search summary, paper not opened), cited for credit")
S.append("W. F. Wreszinski, E. Abdalla, A precise formulation of the third law of thermodynamics, https://arxiv.org/abs/0710.4918, searched for its citation of Aizenman and Lieb only")
N=d["notes"]
i=[k for k,x in enumerate(N) if x.startswith("Not settled")][0]
N[i]="Not settled: Milestones 1 to 3, generic (untuned) models, the order beta first and L second, and a corrected statement that assumes a stable gap or convergence of the cylinder bulk to the torus ground state."
N+=["General principle credited: Aizenman and Lieb (1981) relate the zero-temperature entropy to ground-state degeneracies for all boundary conditions. Their theorem gives neither a model with a uniform torus gap nor a transport statement.",
"The problem was a pending proposal on 23 December 2026. If its hypothesis is strengthened, this result answers the earlier wording only.",
"No source was found that states this exact question as open. The nearest is a remark in arXiv:2403.17566 on the zero-temperature limit at weak interaction."]
assert len(d["title"])<=110
json.dump(d,open("summary.json","w"),indent=1,ensure_ascii=False)
print(len(d["title"]), len(re.findall(r"(?<=[a-z0-9$)])\. (?=[A-Z])",r))+1,"sentences")
E
python3 -I /tmp/r_9005738.py && rm /tmp/r_9005738.py
(python3 -I verify.py > check_output.txt; echo "exit $?"; tail -6 check_output.txt; grep -c '\[ok\]' check_output.txt; grep -c '\[NO\]' check_output.txt) & (python3 -I src/test_enclosures.py verify.py | tee runs/enclosures.log) & python3 -I /TOOLS/list_issues.py PC-9005738 | tail -1 & wait
grep -rnE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user' . | head; grep -n ';' README.md log.md sources.md summary.json proof.md | cut -c1-120; rm -rf src/__pycache__
echo "- $(date -u +%H:%M): review round done, 9 minor points fixed, checker passes. [setup value]." >> ../notes.md; date -u

description:
Apply all review fixes to deliverables, rerun checker and enclosure tests
````

### TOOL RESULT  2026-12-23T22:50:07

````
101 8 sentences
0 issue(s) name PC-9005738
Gauss quadrature e_A -1.6241229656190908 enclosure [-1.624122965619, -1.624122965619] difference 0.0
tests 15567 failures 0
exit 0
CLAIM 1: PASS (model in the class, labels conserved)
CLAIM 2: PASS (torus gap >= 1 for all L >= 3)
CLAIM 3: PASS (sigma_12 -> 1/(2 pi))
CLAIM 4: PASS (phase B fills the cylinder at low temperature)
CLAIM 5: PASS (explicit bound on G)
CLAIM 6: PASS (the Task is false)
39
0
[1]   Exit 1                  ( python3 -I verify.py > check_output.txt; echo "exit $?"; tail -6 check_output.txt; grep -c '\[ok\]' check_output.txt; grep -c '\[NO\]' check_output.txt )
[2]-  Done                    ( python3 -I src/test_enclosures.py verify.py | tee runs/enclosures.log )
[3]+  Done                    python3 -I /TOOLS/list_issues.py PC-9005738 | tail -1
proof.md:34:- $\mathcal H_c$ is the Qi-Wu-Zhang model at $m=1$: $H(x;x)=\sigma_z$, $H(x;x+e_j)=T_j=-\frac12(\sigma_z+i\s
proof.md:46:So $w_{\tau\rho}(x,x)=w_{\rho\tau}(x,x)=U/2$ for $\rho\in c$ and $=-V/2$ for $\rho\in d\cup f$, $w_{\tau\tau
Wed Dec 23 22:50:07 UTC 2026
````

## ASSISTANT  2026-12-23T22:50:13

All nine points in `notes_review.md` are minor, and I dealt with every one. The theorem, its constants and the six claims are unchanged. The checker exits 0 with all six claims passing, and the public issue search still shows nothing posted on this problem.

1. **Aizenman and Lieb (1981):** credited in Section 8 with a sentence on the difference. The paper is paywalled and the abstract page refused access, so I opened only its bibliographic record. `proof.md`, `sources.md` and `summary.json` say so. No proof step uses it.
2. **Tuned model:** the titles of the README, the proof and the result now say "as formalised". The opening text states the $L\times L$ torus hypothesis and the exact tuning.
3. **Pending proposal:** the text now says the result answers the wording of 23 December 2026.
4. **Order of limits:** Section 7 has a new remark, backed by my own computation. It matches the reviewer's energies at L = 10, 40 and 100. It also shows the opposite sign at L = 3 and 4, which the review did not mention.
5. **L = 4 torus:** the checker now tests all 65,536 label sectors. The Chern phase is lowest, the all-B sector is 1.2362 higher, and mixed sectors are at least 32.4195 higher.
6. **Run time:** the checker's header now says about half a minute.
7. **arXiv:0911.4706:** both titles are given.
8. **Open question:** the text now says no source was found that states this exact question as open.
9. **Milestone 1:** added as a remark marked as not proved.

Done.
