# The best deflection law is a single deflection cosine

## 0. Statement

A law is a Borel probability measure `p` on `[-1,1]` with `p((-1,1))>0`. The particle, the density `2u` of the entrance cosine `U`, the exit cosine `V` and `Z(p)=(3/4)(1/2+E_p[UV])` are as in the problem.

**Theorem.** `inf_p Z(p) = min_{-1<t<1} Z(delta_t)`. The minimum over `t` is attained at exactly one point `t0`, with `|t0+0.3823895894| <= 1.12e-5`, and its value lies in `[0.7042258149, 0.7042258155]`. The laws with `Z(p)=inf Z` are exactly `a delta_{t0}+(1-a) delta_1` with `0<a<=1`. An atom at `1` means a collision without deflection, so these laws describe the same motion after a change of the length unit.

So the equality asked for in the problem is true. The proof is computer assisted. The analysis is in sections 1 to 7. The finitely many numerical inequalities are listed where they are used and are checked by `verify.py`. Only the constants of section 5 (CLAIM 1) are computed in interval arithmetic. The other inequalities are evaluated in double precision with allowances for rounding and quadrature that are derived in section 8.

**What is taken from elsewhere.** That the expected exit cosine solves (1.1), that this solution is unique among bounded functions, and that `h-h_inf` lies in `L^2`, is taken from sections 3 to 5 of `proof.md` in the proposers' public repository DelicateNorman/milne-cone-minimum (commit 921ebfa). That text is not refereed. Section 1 repeats its argument only as a sketch. The theorem depends on these facts. Everything after them is proved here, with the published inequalities that are cited where they are used.

**Notation.** `P_l` is the Legendre polynomial, `phi_l=sqrt(2l+1)P_l`, `lam_l=l(l+1)`, `r_l(t)=1-P_l(t)`. `H=L^2((0,infinity),dx)`. For functions of `(x,mu)` put `<f,g>=(1/2) int_{-1}^1 (f,g)_H dmu`, with norm `|f|`. The `phi_l` are orthonormal for `(1/2)dmu`. `f_l` is the coefficient of `phi_l`, a function of `x`. `f_e`, `f_o` are the even and odd parts in `mu`, and `Rf(mu)=f(-mu)`. `M` is multiplication by `mu`, a prime on `u`, `h`, `b` is `d/dx`. In the basis `phi_l`, `M` has the entries `g_l=l/sqrt(4l^2-1)` between `l-1` and `l`. `K_t` is the averaging operator over the circle of angle `arccos t`, `K_t phi_l=P_l(t)phi_l`. For a finite positive measure `p` put `a_l=int r_l dp` and `A_p phi_l=a_l phi_l`. Zonal functions on the sphere are identified with functions of `mu`, and `|grad f|^2=(1-mu^2)f_mu^2`.

## 1. Reduction to a variational problem

Let `h(x,mu)` be the expected exit cosine of a particle at depth `x` whose velocity has cosine `mu` towards the surface. Then `0<=h<=1` and

(1.1) `mu h_x + A_p h = 0` for `x>0`, `h(0,mu)=mu` for `mu>0`.

The walk returns almost surely because the depth process is a recurrent centred process when `p((-1,1))>0`. The bounded solution of (1.1) is unique, by the energy identity below applied to a difference of two solutions. An entering particle with `U=u` has `mu=-u`, so `E_p[UV]=2 int_0^1 u^2 h(0,-u)du`. Write `a`, `b` for the even and odd parts of `h`, and `a0`, `b0` for the traces at `x=0`. With

`J(p):=int_0^1 mu^2 b0(mu) dmu`

we have `b0(u)=(u-h(0,-u))/2`, so `J=1/8-E_p[UV]/4=1/4-Z/3`. **Minimising `Z` is maximising `J`.** The definition makes sense for every finite positive measure `p` with `p((-1,1))>0`. Replacing `x` by `x/c` shows `J(cp)=J(p)`. The mass of `p` at `t=1` does not enter `a_l`.

**Existence and identification.** These facts are due to the proposers of the problem (repository DelicateNorman/milne-cone-minimum, commit 921ebfa, `proof.md`, sections 3 to 5), and we rely on them. In short. `x+mu/a_1` is a martingale along the flight, which gives almost sure exit. Conditioning on the first flight gives (1.1) for the expected exit cosine, and iteration of the first flight formula gives uniqueness among bounded solutions. The row `l=0` of (1.1) gives `h_1'=0`, and boundedness gives `h_1=0`. The row `l=1` gives `h_0=h_inf-(2/sqrt5)h_2` with a constant `h_inf`. The identity `d/dx (1/2)int mu h^2 dmu=-2(1/2)int h A_p h dmu` and `inf_{l>=1}a_l>0` (since `r_l>0` on `(-1,1)` and `P_l(t)->0`) give `h-h_inf` in `L^2`. All partial integrations below are first done on `(0,L)`, and then `L` tends to infinity along a sequence on which the boundary term at `L` vanishes.

The functional `F_p` below, the bound `J<=F_p(u)`, the exact quadratic remainder and the use of one trial for all mixtures are also theirs (sections 9 and 10 there). They are repeated here because the sequel needs the exact form.

**Trials.** A trial is a function `u=c+w` with a constant `c` and a function `w(x,mu)`, even in `mu`, with `|w|<infinity`, weakly differentiable in `x` with `|Mw'|<infinity`. Then `int_0^1 mu u(0,mu)^2dmu` is finite, because `mu w(0,mu)^2<=2|w(.,mu)|_H |mu w'(.,mu)|_H`. As `0<=a_l<=2p([-1,1])` and `inf_{l>=1}a_l>0`, all terms of `F_p(u)` below are finite. The even part `a` of `h` is itself a trial, with `c=h_inf`, since `Ma'=-A_p b`.

**Lemma 1 (upper bound).** For a trial `u` put

`F_p(u)=int_0^1 mu(mu-u(0,mu))^2 dmu + <A_p u,u> + <A_{p,o}^{-1}Mu',Mu'>`.

Here `A_{p,o}^{-1}` acts on the odd rows with `a_l>0`. Then `F_p(u)-J(p)=int_0^1 mu (u(0)-a0)^2 dmu+<A_p d,d>+<A_{p,o}^{-1}Md',Md'> >= 0`, `d=u-a`.

*Proof.* `mu-a0=b0` on `mu>0`, `Ma'=-A_p b`, `Mb'=-A_p a`. Expanding, the terms linear in `d` are `-2 int_0^1 mu b0 d(0)+2<A_p a,d>-2<b,Md'>`. Here `2<A_p a,d>=-2<Mb',d>=2 int_0^1 mu b0 d(0)dmu+2<b,Md'>`, because `mu b0 d(0)` is even in `mu`. So the linear terms cancel. The constant term is `int_0^1 mu b0^2+<A_p h,h>`, and `<A_p h,h>=-<Mh',h>=(1/4)int_{-1}^1 mu h(0,mu)^2 dmu=int_0^1 mu a0 b0 dmu`. The sum is `int_0^1 mu b0(a0+b0)=int_0^1 mu^2 b0=J(p)`. QED

Since `x -> 1/x` is convex and the `a_l` are linear in `p`, **`F_p(u)` is a convex function of `p` for fixed `u`**.

**Lemma 2 (exact expansion).** Let `p0` have solution `h*`, let `delta` be a function with `delta(0,mu)=0` for `mu>0`, put `w=mu delta_x+delta`, and let `h~=h*-q delta`. With `K=1-A_{p0}`, `res=mu h~_x+A_p h~` and `u=h~_e`,

`F_p(u)=J(p0)+<(A_p-A_{p0})h~,Rh~>+q^2<w-K delta,R delta>+<A_{p,o}^{-1}res_o,res_o>`.

*Proof.* Let `j=h~_o`. Then `A_{p,o}^{-1}Mu'=A_{p,o}^{-1}res_o-j`, so the last term of `F_p(u)` is `<A_{p,o}^{-1}res_o,res_o>-2<Mu',j>-<A_p j,j>`, and `<A_p u,u>-<A_p j,j>=<A_p h~,Rh~>`. On `mu>0`, `mu-u(0)=j(0)`. Integration by parts gives `-2<Mu',j>=-<Mu',j>+<Mj',u>+int_0^1 mu u(0)j(0)=<Mh~',Rh~>+int_0^1 mu u(0) j(0)`. Hence `F_p(u)=int_0^1 mu^2 j(0)dmu+<Mh~'+A_p h~,Rh~>+<A_{p,o}^{-1}res_o,res_o>`. Now `Mh~'+A_p h~=(A_p-A_{p0})h~-q(w-K delta)`. The terms linear in `q` that remain are `-q[int_0^1 mu^2 delta_o(0)+<w-K delta,Rh*>]`. Since `w-K delta=M delta'+A_{p0}delta`, partial integration and `MRh*'=RA_{p0}h*` give `<w-K delta,Rh*>=-(1/2)int_{-1}^1 mu delta(0,mu)h*(0,-mu)dmu=(1/2)int_0^1 m^2 delta(0,-m)dm`, and `delta_o(0,m)=-delta(0,-m)/2` for `m>0`. So the bracket is zero. QED

**Lemma 3 (virial).** For the solution `h` of (1.1), `<A_p a,a>=<A_p b,b>`.
*Proof.* Pair (1.1) with `R(x h')`. `<Mh',xRh'>=0` because the integrand is odd in `mu`. `<A_p h,xRh'>=-(1/2)<A_p h,Rh>`. So `<A_p h,Rh>=0`. QED

## 2. Reduction to two parameters and a size

Put `tc=-0.3823895894` and `s1=0.999`. Let `omega(t)=sum_{even 2<=l<=1400} e_l r_l(t)` with fixed numbers `e_l>0` (the squared norms of the numerical solution of section 4), and replace `omega(t)` by `max(omega(t),0.05 omega(tc))` for `t<-1/2`. Then `omega>0` on `[-1,s1]`.

Given `p`, drop the atom at `1` and write `p=rho+sigma` with `rho` on `[-1,s1]` and `sigma` on `(s1,1)`. Fix `t_*` in `[-1,s1]`. If `rho` is not zero, scale `p` so that `int omega d rho=omega(t_*)`. Put

`rho_t=(omega(t_*)/omega(t)) delta_t`, `sigma_s=delta_s/(1-s)`, `tau=int(1-s)d sigma(s)`.

Then `rho` is an average of the `rho_t` and `sigma` is `tau` times an average of the `sigma_s`. By convexity, for one common trial `u`,

(2.1) `J(p) <= F_p(u) <= sup_{t in [-1,s1], s in (s1,1)} F_{rho_t+tau sigma_s}(u)`.

If `rho=0`, then `J(p)<=sup_s F_{c sigma_s}(u)` for every `c>0`. So it suffices to find for each `tau` a trial `u` for which the right side is at most `J*:=max_t J(delta_t)`. Section 3 does this for `tau>=tau1=7e-7`, sections 4 to 6 for `0<=tau<=tau1`. In section 3 `t_*=tc`, and in sections 5 and 6 `t_*=t0`. The two values of `tau` differ by the factor `omega(t0)/omega(tc)`, which is within `1.001` of one, and the program covers `tau<=1.001 tau1` in the second part.

**Tools on cells.** Bernstein's inequality in the sharp form of Antonov and Kholshevnikov, `|P_l(t)|<=sqrt(2/(pi(l+1/2)))(1-t^2)^{-1/4}`, gives

(2.2) `|phi_l(mu)|<=1.12838(1-mu^2)^{-1/4}` for `l>=1`,

and with `(1-t^2)P_l'=l(P_{l-1}-tP_l)` and Legendre's equation bounds for `P_l'`, `P_l''`, `P_l'''`. Also `|P_l'|<=lam_l/2`, `|P_l''|<=lam_l(lam_l-2)/8`. With `R_l(s)=(1-P_l(s))/(1-s)` we have `0<=R_l<=lam_l/2`, `|R_l'|<=lam_l(lam_l-2)/16`, `|R_l''|<=lam_l(lam_l-2)(lam_l-6)/144`, since these derivatives are averages of derivatives of `P_l` over `[s,1]`. For odd `l>=5` and `t<=0`, `r_l(t)>=0.27`. Indeed put `t=-cos(theta)`. If `(l+1/2)sin(theta)>=2.55` then (2.2) gives `|P_l|<0.5`. Otherwise `sin(theta)<=0.464`, so `cos(theta)>=0.885`, and `P_l(cos theta)>=1-lam_l(1-cos theta)/2>=1-2.55^2/(2*1.885)>=-0.73`. All suprema over `t` and `s` below are taken over cells with these remainder terms.

## 3. Large forward part, `tau>=tau1`

Let `uhat` be the even part of the numerical solution of section 4 and `u_theta=T_theta uhat` with `T_theta phi_l=e^{-theta lam_l}phi_l`. The component `l=0` is adjusted so that `(Mu')_1=0`. Rescaling the depth of `u` by `Lambda` gives

`F=S+Lambda sum_even a_l |u_l|^2+(1/Lambda) sum_odd |(Mu')_l|^2/a_l`, `S=int_0^1 mu(mu-u(0))^2`.

By `J(cp)=J(p)` the same number is `F_{Lambda p}(u)`. With `Lambda=1/(1+c tau)` and `p=rho_t+tau sigma_s` the measure `Lambda p` runs through the segment from `rho_t` to `sigma_s/c`. So for fixed `theta`, `c`, `t`, `s` the value is convex along the segment, and **on an interval of `tau` only its two endpoints have to be checked**. `tau=infinity` is the endpoint `sigma_s/c`, which also settles `rho=0`.

**Numerical fact A (CLAIM 3).** With `J0=0.0152580615`, for each of 13 intervals that cover `[tau1,infinity]` with parameters `theta`, `c` listed in the program, both endpoints satisfy `F-J0<0` for all `t` in `[-1,s1]` and all `s` in `(s1,1)`.

For the largest `K` the trial has rows `l>K` as well. There `r_l(t)<=1+b` and, for odd `l`, `r_l(t)>=max(1-b,0.35)`, with `b` the envelope in (2.2) divided by `sqrt(2l+1)`. The value `0.35` is only used where `b>0.65`. By (2.2) this means `(l+1/2)sin(theta)<1.51`, `cos(theta)=|t|`. This happens only for `t` near `-1`, because `b<=0.14` for `t<=0.999` and `t>0`, and there `P_l(cos theta)>=1-lam_l(1-cos theta)/2>=0.4`, so `r_l(t)>=1.4`. The program covers `t` near `tc` by cells with a second order Taylor bound, the other `t` by about 600 cells with first order bounds, and `s` by about 340 cells down to `s=1`. For the smallest `tau` the modes above `l=5900` of the trial are the explicit modes of section 4, and their contribution is bounded by `|eps_l|` and `|eps_l'|` below. Since `J0<=J(delta_tc)` (CLAIM 2), `J(p)<J*` whenever `tau>=tau1`.

## 4. The solution at the optimal cosine

**4.1 The singular part.** Let `eps(x,mu)=e^{-x/mu}` for `mu>0` and `0` for `mu<0`. Then `mu eps_x+eps=0`, `eps(0,mu)=1` for `mu>0`, `|eps(mu)|_H^2=mu/2`. By Parseval for the Mellin transform and `|Gamma(1/2+iy)|^2=pi/cosh(pi y)`,

(4.1) `|eps_l|^2=((2l+1)/(16(l-1/2)^2(l+3/2)^2)) E[1/((1+y^2/(l-1/2)^2)(1+y^2/(l+3/2)^2))]`, `|eps_l'|^2<=1/(2(2l+1))`,

where the expectation is over the probability density `2(1/4+y^2)/cosh(pi y)`, for which `E[y^2]=3/4`. So `|eps_l|^2` lies between `1-1.6/(l-1/2)^2` times and `1` times the first factor. (The Mellin transform of `P_l` on `(0,1)` is a quotient of Gamma functions whose arguments differ by integers, which gives the explicit factors.)

**4.2 The trial.** The program computes `rhat`, a combination of exponentials in `x` with coefficients in `l<=6001`, and a number `qhat=0.62896...`, from the `P_N` equations with `N=6000` for `r=h+q eps`, in which the source is `q K eps`. The function `eps_l` is replaced by `eps^q_l`, a Gauss quadrature in `theta`, `mu=sin(theta)`, on panels that are dyadic near `0`. Lemma 9 in section 8 bounds `|eps_l-eps^q_l|` and `|eps_l'-eps^q_l'|`, and these bounds are added to every norm in which `eps` occurs. Since `mu eps_x+eps=0` holds exactly, only `qhat P_l(t)eps_l` enters `Res`, and no derivative of `eps`. Nothing about the accuracy of `rhat` is assumed. Everything is deduced from residuals. Norms in `H` of exponential sums are computed with the trapezoidal rule in `log x`. Its relative error for `1/s=int e^{-sx}dx` is at most `2 sum_n |Gamma(1+2 pi i n/h)|` plus the tails, below `1e-26`, and `|Gamma(1+iy)|^2=pi y/sinh(pi y)`.

Two blends `chi_l` are used, a sharp one `chi^q` (a quintic step on `0.6N<=l<=0.95N`) and a heat blend `chi^h_l=1-(1-e^{-theta_N lam_l})^3`, `theta_N=(5.5/N)^2`. Put `hhat=chi rhat-qhat eps`, with `hhat_1=0` and `hhat_0=const-(2/sqrt5)hhat_2`, so that `(M hhat')_1=0`. Compared with the stored coefficients this changes `Res` only in row `2`, by `g_2` times the derivative of the change in row `1`. The norm of that change is added. The traces of rows `0` and `1` are then known exactly, `(chi rhat)_1(0)=qhat sqrt3/4`. Its residual `Res=mu hhat_x+A_t hhat` has `Res_0=Res_1=0`, and `Res_l=qhat P_l(t)eps_l` for `l>N+1`.

**4.3 Basic estimate.** Let `|t-tc|<=X:=1.12e-5`, `h=h_t`, `z=h-hhat`, `g=mu-hhat(0,mu)` for `mu>0`, `kappa=min_{l>=2} r_l(t)>=0.566`. Then `mu z_x+A_t z=-Res`, `z(0,mu)=g` for `mu>0`, `z_1=0`, `z_0=z_inf-(2/sqrt5)z_2`. Put `G=((1/4)int_0^1 mu g^2)^{1/2}`, `R=|A_t^{-1/2}Res|`. Multiplication by `z` gives `<A_t z,z>+(1/4)int_0^1 m z(0,-m)^2 dm=G^2-<Res,z>`, so

(4.2) `<A_t z,z>^{1/2}<=G+R` and `((1/4)int_0^1 m z(0,-m)^2dm)^{1/2}<=G+R`.

Hence `|z|_{l>=2}<=(G+R)/sqrt(kappa)`. The identity `d/dx (1/2)int mu^2 z=0` (rows 0 and 1) gives `|z_inf|<=1.5(2G+R)`. With Lemma 1, `0<=F_t(hhat_e)-J(delta_t)<=9(G+R)^2`, because `u-a=-z_e`, `int_0^1 mu z_e(0)^2<=2G^2+2(G+R)^2`, and `-A_o^{-1}Mu'-b=z_o-A_o^{-1}Res_o`.

For `t` different from `tc` a multiple `(t-tc)khat` of an approximate derivative is added to `hhat` in (4.2). The new residual is `Res_tc+(t-tc)[mu khat_x+A_tc khat-P_l'(tc)hhat]` up to terms with `(t-tc)^2`, which are bounded with (2.2). So `z=z'+(t-tc)khat` with `|z'|_{l>=2}<=Z` and explicit smooth `khat`.

**Numerical fact B (CLAIM 2).** `J(delta_tc)>=F_tc(hhat_e)-9(G+R)^2>J0`. The program computes a lower and an upper bound of `F_tc(hhat_e)`, with lower norms in the first and upper norms in the second. Their distance is `1.8e-11`. Let `Psihat(t)=F_{(omega(tc)/omega(t))delta_t}(hhat_e)-F_tc(hhat_e)`. Then `|Psihat'(tc)|<=1.9e-8`, `Psihat''<=-0.0142` for `|t-tc|<=0.0299` and `Psihat''<=-0.0172` for `|t-tc|<=0.001`, and `Psihat(t)<0` for the other `t` in `[-1,s1]`, by more than `9(G+R)^2`. The largest value of `Psihat` away from `tc` is about `-5.8e-6`, and `9(G+R)^2<=8.4e-13`. In this check the odd part uses the numbers `|(M hhat')_l|^2` of the trial itself, so its residual is included.

If `J(delta_t)>=J(delta_tc)`, then `J(delta_tc)<=J(delta_t)<=F_tc(hhat_e)+Psihat(t)<=J(delta_tc)+9(G+R)^2+Psihat(t)`. This gives `|t-tc|<=X`. Point masses at `t>s1` are covered by section 3 with `rho=0`. So the maximum of `J(delta_t)` is attained, and every maximiser satisfies `|t0-tc|<=1.09e-5<X`. It also gives `J*<=F_tc(hhat_e)+Psihat'(tc)^2/(2*0.0172)`, hence the interval for `Z`. The sums over `l>N` in `Psihat'(tc)` are computed with (4.1).

The estimates of 4.4 hold for every `t0` with `|t0-tc|<=X`. They do not use that `t0` is a maximiser. From here `t0` is a maximiser, `K=K_{t0}`, `A=1-K`, `h*=h_{t0}`, `J*=J(delta_{t0})`.

**4.4 Regular part.** Put `q0=qhat+d`, `r*=h*+q0 eps`, `zeta=r*-chi rhat=z+d eps`. Then

(4.3) `mu zeta_x+zeta=Kz-Res`, `zeta(0,mu)=g(mu)+d` for `mu>0`,

and `d` is chosen such that `n(mu):=mu zeta_x(0+,mu)=-(g+d)+Kz(0,mu)-Res(0,mu)` satisfies `n(0+)=0`. We need bounds for `p=zeta_x` and `y=grad zeta`. They use the heat blend first.

*(a) Integral norms.* `||f||_q` is the `L^q` norm on the sphere (normalised measure) of `|f(.)|_H`. The sharp Hardy-Littlewood-Sobolev inequality on the sphere, in Beckner's form, gives `||f||_q^2<=sum_l c_l(q)|f_l|^2`, `c_l(q)=Gamma(2/q)Gamma(l+2-2/q)/(Gamma(2-2/q)Gamma(l+2/q))`, for `q>=2`. It holds for `H`-valued functions because the dual inequality has a positive kernel. Since `c_l(3)P_l(t0)^2<=1` for all `l>=0`, `K` maps `L^2` to `L^3` and `L^{3/2}` to `L^2` with norm at most 1. (Compare the coefficients with the eigenvalues of `(1-w.v)^{-2/q}`, Corollary 4.3 of Frank and Lieb, and dualise (2.1) there with `N=2`, `lambda=4/q`.)
For large `l` the program uses `c_l(3)<=1.5165(l+0.63)^{2/3}` and `c_l(5/2)<=1.2684(l+0.63)^{2/5}`. Proof. Kershaw's second inequality `Gamma(x+1)/Gamma(x+s)<exp((1-s)psi(x+(s+1)/2))` with `(x,s)=(l+1/3,1/3)` and `(l+1/5,3/5)` gives `c_l(3)<=Gamma(2/3)/Gamma(4/3) e^{(2/3)psi(l+1)}` and `c_l(5/2)<=Gamma(4/5)/Gamma(6/5) e^{(2/5)psi(l+1)}`. Here `psi(l+1)=H_l-gamma=log(l+1/2)+sum_{k>l}(log((k+1/2)/(k-1/2))-1/k)<=log(l+1/2)+1/(24(l+1/2)^2)`, because each term is at most `1/(12k(k^2-1/4))<=(1/24)((k-1/2)^{-2}-(k+1/2)^{-2})`. This is at most `log(l+0.63)` for `l>=1`, and for `l=0` one has `e^{-gamma}<0.57`. QED

*(b) Pointwise bound.* `K` has the density `kappa_mu(nu)=(1/pi)((nu_+-nu)(nu-nu_-))^{-1/2}` with `nu_{+-}=t0 mu+-sqrt(1-t0^2)sqrt(1-mu^2)`. Hoelder's inequality gives `|Kf(mu)|_H<=C_3(mu)||f||_3` and `<=C_{5/2}(mu)||f||_{5/2}`, with explicit constants from `int((nu_+-nu)(nu-nu_-))^{-a}dnu=(nu_+-nu_-)^{1-2a}B(1-a,1-a)`, `a=3/4` and `a=5/6`.

*(c) Transport.* If `mu f_x+f=S` with inflow `f(0,mu)=i(mu)`, `mu>0`, then `|f(mu)|_H<=|S(mu)|_H+|i(mu)|sqrt(mu/2)`, and `|f(0,-nu)|<=|S(-nu)|_H/sqrt(2nu)`. This is the solution formula with a kernel of integral 1.

*(d) Bound of the trace.* Let `zt=z-z_inf`. Constants are fixed by `K`, so `mu zt_x+zt=K zt-Res` and `zt(0,mu)=g-z_inf` for `mu>0`. Write `Zh` for the bound of `|z|_{l>=2}` in 4.3 (heat blend).

1. `|zt|^2<=(1+4/5)Zh^2`, because `zt_0=-(2/sqrt5)z_2` and `z_1=0`. So `||K zt||_3<=1.35 Zh` by (a).
2. By (c), `||zt||_3<=z3:=1.35 Zh+||Res||_3+0.562 g3+|z_inf|((1/2)int_0^1(mu/2)^{3/2}dmu)^{1/3}`, where `g3=||g||_{L^2(0,1)}^{1/3}||g||_{L^4(0,1)}^{2/3}` bounds the `L^3(0,1)` norm of `g`, and `0.562>=2^{-1/2}2^{-1/3}` comes from `((1/2)int_0^1|g|^3(mu/2)^{3/2})^{1/3}`.
3. For `nu>0`, (c) and (b) give `|zt(0,-nu)|<=(C_3(nu)z3+|Res(-nu)|_H)/sqrt(2nu)`. Here `C_3(nu)=C_3(0)(1-nu^2)^{-1/6}`, and by (2.2) `|Res(nu)|_H<=Rsum(1-nu^2)^{-1/4}`, `Rsum=1.12838 sum_l|Res_l|`.
4. For `nu>0`, `z(0,nu)=g(nu)` and `|g(nu)|<=sw nu^{-1/2}<=1.19 sw W(nu)`, with `sw=sup_{0<nu<=1} sqrt(nu)|g(nu)|`, `W(nu)=|nu|^{-1/2}(1-nu^2)^{-1/4}` `>=nu^{-1/2}`. (The factor `1.19` is not needed. It is kept in the program and only enlarges the bound.) The supremum is taken over the polynomial `nu g(nu)^2` of degree `2N+3` at Chebyshev points, with the factor of Ehlich and Zeller.

As `W>=1`, this gives `|z(0,nu)|<=B W(nu)` for all `nu`, `B=max((C_3(0)z3+Rsum)/sqrt2, 1.19 sw)+|z_inf|`.

Suprema of polynomials are taken from values at Chebyshev points with the factor `1/cos(pi n/(2m))` for degree `n` and `m>n` points (Ehlich and Zeller). Proof of the factor. Let `f(theta)=p(cos theta)` have its maximum modulus `1` at `theta*` with `f(theta*)=1`. By the comparison lemma of M. Riesz for trigonometric polynomials of degree `n`, `f(theta)>=cos(n(theta-theta*))` for `|theta-theta*|<=pi/n`. The nodes, extended evenly and periodically, have spacing `pi/m`, so one of them is within `pi/(2m)` of `theta*`. QED

*(e) Hoelder bound.* If `|f|<=B W`, then `|Kf(mu)-Kf(0)|<=30 B sqrt(mu)` for `0<mu<=1/2`. Proof. For `|nu|<=0.3`, `W<=1.02|nu|^{-1/2}` and `kappa_mu<=0.505`, which contributes at most `1.13`. For `|nu|>0.3`, `W<=1.71(1-|nu|)^{-1/4}`, and since `1-nu>=rho(1-cos phi)` on the circle `nu=t0 mu+rho cos phi`, `rho>=0.8`, each sign contributes at most `1.485*1.71`. So `KW<=6.3` for `0<=mu<=1/2`, which settles `mu>=0.177`. Let `mu<0.177`. The two densities `kappa_mu`, `kappa_0` cross once inside their common support, at `nu=mu/(2t0)`. On `|nu|<=1/2` they differ by at most `0.25 mu` and `int W<=3.04`. On each side `nu>1/2`, `nu<-1/2` we have `W<=3.09`, and the integral of the difference is at most the difference of the distribution functions at `+-1/2`, at most `0.09 sqrt(mu)`, plus twice the mass of one density outside the support of the other, at most `0.36 sqrt(mu)` each. The sum is below `6 sqrt(mu)`. QED

*Bound of `d`.* At `x=0`, `mu->0+`, (4.3) gives `n(0+)=-(g(0+)+d)+Kz(0,0)-Res(0,0+)`. So `d=E(0)+Kz(0,0)` with `E(mu)=-(g(mu)+Res(0,mu))`. The density of `K` at `mu=0` is `kappa_0(nu)=(1/pi)(c^2-nu^2)^{-1/2}`, `c=sqrt(1-t0^2)`.
The half `nu<0` contributes at most `B int_0^c kappa_0 W dnu<=1.05 B`. With `nu=c sin(phi)`, `phi=v^2` the integrand becomes `(2/pi)c^{-1/2} v sin(v^2)^{-1/2}(1-c^2 sin^2(v^2))^{-1/4}`, a product of nondecreasing functions of `v`. Lower and upper sums with 200000 cells give the value `0.9909` (test program `src/test_rounding.py`).
The half `nu>0` contributes at most `(int_0^c kappa_0^{4/3})^{3/4}||g||_{L^4(0,1)}<=0.6||g||_{L^4(0,1)}`, because the integral is `pi^{-4/3}c^{-1/3}B(1/2,1/3)/2<=0.471` and `0.471^{3/4}<0.57`. So `|d|<=|E(0)|+1.05 B+0.6||g||_{L^4(0,1)}`. For `t0` instead of `tc`, `E(0)` changes by at most `|t0-tc| sum_l sup|P_l'||(chi rhat)_l(0)||phi_l(0)|`. The part `qhat K1_{mu>0}` of `Res(0,.)` equals `qhat/2` at `mu=0` for every `t`.

*Bound of `n`.* On `(0,1/2]`, `n(mu)=(E(mu)-E(0))+(Kz(0,mu)-Kz(0,0))`. The second bracket is at most `30 B sqrt(mu)` by (e). In the first, `E` at `tc` is a polynomial of degree at most `N+2` plus `-qhat K1_{mu>0}`, and `K1_{mu>0}(mu)=1/2+arcsin(t mu/(c sqrt(1-mu^2)))/pi`. This function is analytic and bounded by `2` in the disc `|mu|<=0.9`, so on `[0,1/2]` it is within `1e-50` of its Taylor polynomial of degree 200. So the suprema are found from Chebyshev points. The change from `tc` to `t0` is at most `Sx mu`, with `Sx=|t0-tc|(sum_l sup|P_l'||(chi rhat)_l(0)|sup|phi_l'|+3 qhat)`, because `|d/dt K_t1_{mu>0}(mu)|<=0.5 mu` on `[0,1/2]`. This gives

`nL=(int_0^{1/2}n^2 dmu/mu)^{1/2}<=(int_0^{1/2}(E-E(0))^2dmu/mu)^{1/2}+Sx/sqrt8+30B/sqrt2`, `nS=sup_{(0,1/2]}|n|/sqrt(mu)<=sup|E-E(0)|/sqrt(mu)+Sx/sqrt2+30B`.

On `[1/2,1]`, `|n|<=|g|+|Res(0,.)|+|d|+|Kz(0,.)|`, and `n2=(int_{1/2}^1n^2dmu/mu)^{1/2}` is at most `sqrt2` times the `L^2(1/2,1)` norm of the right side. Here `||Kz(0,.)||_2<=||z(0,.)||_{3/2}<=B||W||_{3/2}` by (a), and `||W||_{3/2}=((1/2)B(1/8,5/8))^{2/3}<2.75`. The norm of `Res(0,.)` is found by Parseval, where the coefficients of `1_{mu>0}` are known and are at most `sqrt(0.35)/l`.

*(f) Regularity.* `p` and `X zeta` are square integrable and satisfy the differentiated equations

(4.5) `mu p_x+A p=-Res_x-d K eps_x`, `p(0,mu)=n(mu)/mu` for `mu>0`,
(4.6) `mu (X zeta)_x+A X zeta=-X Res-d XK eps-(X mu)p`, `X zeta(0,mu)=X g` for `mu>0`,

for every rotation field `X`. (Insert `z=zeta-d eps` into (4.3) and differentiate.) `C` denotes constants that may depend on `N` but not on the step `k` or the angle `a`.

*Proof for `p`.* Put `S=Kz-Res`. The functions `z`, `Res`, `S` are bounded. By the solution formula, `z` satisfies `|z(x,nu)-z(0,nu)|<=C min(1,x/|nu|)`. For `nu>0` this follows from `z(x)-z(0)=(e^{-x/nu}-1)z(0)+int_0^x e^{-(x-y)/nu}S(y)dy/nu`. For `nu<0` it follows from `z(x)-z(0)=(1-e^{-x/|nu|})z(x)-int_0^x e^{-y/|nu|}S(y)dy/|nu|`. The function `eps` satisfies the same bound, and the rest of `Res` is smooth in `x`. By (b) with exponents `3/2` and `3`, and `||min(1,x/|.|)||_3<=C x^{1/3}`,

`|S(x,mu)-S(0,mu)|<=C x^{1/3}(1-mu^2)^{-1/6}` for `0<x<=1`.

Let `p^k=(zeta(.+k)-zeta)/k`. It satisfies (4.5) with `Res_x`, `eps_x` replaced by difference quotients, and for `mu>0` its inflow is

`q_k(mu)=k^{-1}(1-e^{-k/mu})n(mu)+k^{-1}int_0^k e^{-(k-y)/mu}(S(y,mu)-S(0,mu))dy/mu`.

The second term is at most `C k^{1/3}(1-mu^2)^{-1/6}min(1/k,1/mu)`. Its square integrates against `mu dmu` to at most `C k^{2/3}(1+log(1/k))`, which tends to `0`. The first term is dominated by `|n|/mu`, and `int_0^1 n^2dmu/mu` is finite by (e) and the bounds above. So `q_k->n/mu` in `L^2(mu dmu)`. The difference quotients of `Res` and of `K eps` converge in `L^2`, since `Res_x` and `K eps_x` are square integrable (`|P_l(t0)|^2|eps_l'|^2<=C/l^2`). The energy estimate below is linear, and applied to `p^k-p^j` it shows that `p^k` is a Cauchy sequence. The limit is `p=zeta_x` and satisfies (4.5).

*Proof for `X zeta`.* Let `R_a` be the rotation by the angle `a` that belongs to `X`, `f^a=f o R_a`, `y^a=(zeta^a-zeta)/a`. Since `K` commutes with rotations,

`mu y^a_x+A y^a=-(Res^a-Res)/a-d(K eps^a-K eps)/a-((mu^a-mu)/a)p^a`.

`y^a` has no component `l=0`, because rotations keep the mean. The right side converges in `L^2`, since `p^a->p` in `L^2`. Consider the inflow on `mu>0`. Where `mu^a>0` it is `(g^a-g)/a`, and `g` is a polynomial there, so it converges boundedly to `X g`. The remaining set is contained in `0<mu<=a`, `-a<=mu^a<=0`. Its contribution to `int mu|y^a(0)|^2` is at most `C sup|zeta(0,omega^a)-zeta(0,omega)|^2` over this set. This tends to `0`, because `zeta(0,.)` is continuous at `mu=0`. Indeed `S(0,.)` is continuous at `mu=0`. (For the part `Kz(0,.)` split the integral at `|nu|=0.3`. For `|nu|<0.3` the densities `kappa_mu` converge uniformly and `W` is integrable. For `|nu|>0.3` the bound `W` is bounded on the supports and `kappa_mu` converges in `L^1`.) From the side `mu<0`, `zeta(0,-nu)=int_0^inf e^{-y/nu}S(y,-nu)dy/nu` tends to `S(0,0)` by the bound for `S(x,.)-S(0,.)`, and from the inside `zeta(0,0+)=g(0+)+d`, which is the same number because `n(0+)=0`. As before, `y^a` is Cauchy by the energy estimate, and the limit satisfies (4.6). QED

*Energy estimate for `p`.* From `z_1=0`, `z_0=z_inf-(2/sqrt5)z_2` and rows `0`, `1` of `mu eps_x=-eps` one gets `p_1=d eps_1'` and `p_0=-(2/sqrt5)p_2-sqrt3 d eps_1`. Pair (4.5) with `p` and let `Xp=<A p,p>^{1/2}`. The boundary term is `(1/4)int_0^1 n^2dmu/mu<=PB^2`, `PB=(nL+n2)/2`. So

`Xp^2<=PB^2+(AR1+d kE+(2/sqrt(5 r_2))|eps_0'|d)Xp+d^2(sqrt3|eps_0'||eps_1|+|t0||eps_1'|^2)`,

with `AR1=|A^{-1/2}Res_x|`, `kE^2=sum_{l>=2}P_l(t0)^2|eps_l'|^2/r_l(t0)`, `|eps_0'|^2=(ln 2)/2`. Since `X^2<=a^2+bX+c^2` implies `X<=a+b+c`, this bounds `Xp`. Then `|p|_{l>=2}<=Xp/sqrt(kappa)` and `|p|<=sqrt(1.8)|p|_{l>=2}+d(sqrt3|eps_1|+|eps_1'|)`.

*Energy estimate for `y=grad zeta`.* Sum (4.6) over the three rotation fields `X_i`. Here `sum_i|X_i mu|^2=1-mu^2<=1`, there is no component `l=0`, and `r_1(t0)>kappa`. This gives `Y_2:=|grad zeta|<=Xy/sqrt(kappa)`, `Xy<=GW/2+ARg+d kEy+|p|/sqrt(kappa)`, with `GW^2=int_0^1 mu|grad g|^2dmu`, `ARg=|A^{-1/2}grad Res|`, `kEy^2=sum_{l>=1}P_l(t0)^2lam_l|eps_l|^2/r_l(t0)`.

*Norms in `L^{5/2}`.* Write (4.5) as `mu p_x+p=Kp-Res_x-dK eps_x` and use (c). By (a), `||Kp||_{5/2}<=|p|`. For `mu<=1/2` the inflow contributes at most `((1/2)int_0^{1/2}(n^2/(2mu))^{5/4}dmu)^{2/5}<=((1/2)2^{-5/4}nL^2nS^{1/2})^{2/5}`. For `mu>1/2` use `mu p=-zeta+Kz-Res=-zt+K zt-d eps-Res`, hence `|p|<=2(|zt|+|K zt|+|Res|+d)`. The same steps for (4.6) bound `||y||_{5/2}`, with `GW^2` and `sup sqrt(mu)|grad g|` in place of `nL^2` and `nS`.

*Pointwise.* For `|mu|<=0.1`, (c) and (b) give

`|p(mu)|_H<=C_{5/2}(mu)||p||_{5/2}+|Res_x(mu)|_H+1.4 d+nS/sqrt2`, `|y(mu)|_H<=C_{5/2}(mu)||y||_{5/2}+|p(mu)|_H+|grad Res(mu)|_H+4d+sup sqrt(mu)|grad g|/sqrt2`.

The numbers `1.4` and `4` bound `|K eps_x|_H` and `|grad K eps|_H` there. See (g). The local norms of `Res` are split into the commutator part, a sum over `l<=N+1`, and `qhat K(1-chi^h)eps`, which is (g). In the sum, `|phi_l|<=1.12838(1-mu^2)^{-1/4}` and `|grad phi_l|<=1.09 sqrt(lam_l)1.12838(1-mu^2)^{-1/4}` for `|mu|<=0.1`. The second bound holds because `f=P_l^2+(1-mu^2)P_l'^2/lam_l` satisfies `f'=2mu P_l'^2/lam_l<=2mu f/(1-mu^2)` for `mu>0`, so `f(mu)<=f(0)/(1-mu^2)`. For even `l`, `f(0)=P_l(0)^2` is at most the envelope `2/(pi(l+1/2))`. For odd `l`, `f(0)=(l/(l+1))P_{l-1}(0)^2` is at most `1.05` times the envelope for `l>=3`, and `1.179` times for `l=1`. Finally `sqrt(1.179)(0.99)^{-1/4}<1.09`.

*(g) The tail `K(1-chi^h)eps=(1-T)^3 K eps`, `T=e^{theta_N Laplacian}`.* For `|mu|<=0.13` the function `K eps_x` is analytic in `mu`. Indeed `K f(mu)=(1/2 pi)` times the integral of `f(nu)((nu_+-nu)(nu-nu_-))^{-1/2}` over a path from `0` around `nu_+` back to `0`, inside `Re nu>0`, where `|e^{-x/nu}/nu|_H=(2Re nu)^{-1/2}` and `|e^{-x/nu}|_H=|nu|(2Re nu)^{-1/2}`. Take complex `mu'` with `|mu'-mu|<=1/4`. Then `|mu'|<=0.38`, and `nu_{+-}` lie within `0.215` of `+-0.924`. Use the segment from `0` to `0.524` twice and the circle of radius `0.4` around `0.924`. On the circle `|(nu_+-nu)(nu-nu_-)|>=0.185*1.233>=0.228`, `Re nu>=0.524` and `|nu|^2/(2Re nu)<=0.663`. So the circle contributes at most `0.82` for `K eps_x` and `0.69` for `K eps`. On the segment the product is at least `0.503-nu^2`. Splitting at `nu=0.3` gives at most `0.56` and `0.12`. So `|K eps_x|_H<=1.4` and `|K eps|_H<=1` for these `mu'`. By Cauchy's estimates, `|Lap K eps_x|<=2*1.4*16+0.26*1.4*4<=50`, and the gradient of `Lap K eps` is at most `6*64+0.52*2*16+2*4<=450`. 

Now let `f` be `K eps_x` or `grad K eps`, `|mu|<=0.1`, and `(1-T)^3f=sum_{k=1}^3(-1)^k C(3,k)(T^k f-f)`. Let `B_s` be the diffusion on the sphere with generator `Lap` started at the point, `mu_s` its `mu` coordinate, and `sigma` its exit time from the strip `|mu|<0.13`. For `s=k theta_N`, `T^kf-f` is the sum of `E int_0^{min(s,sigma)}Lap f(B_r)dr`, which is at most `s sup|Lap f|`, and of `E[f(B_s)-f(B_sigma)]` on `{sigma<s}`. The sum of the first parts is at most `(3+6+3)theta_N sup|Lap f|=12 theta_N sup|Lap f|`.
For the second parts, `mu_s` has drift `-2mu_s` and quadratic variation at most `2s`, and `3 theta_N<=2.53e-6`. To leave the strip its martingale part must exceed `0.0299` in modulus, which by the exponential inequality has probability at most `2exp(-0.0299^2/(4*2.53e-6))<=2e^{-88}`. By Cauchy and Schwarz, `E[|f(B_s)|_H 1_{sigma<s}]<=(2e^{-88})^{1/2}(sup k_s)^{1/2}|f|`, where the heat kernel satisfies `k_s<=sum(2l+1)e^{-lam_l s}<=1+2/s` and `|f|<1` by (4.1) and `P_l^2<=0.7/l`. This is below `1e-14`, and so is the term with `f(B_sigma)`, where `|f|<=4`.
So the two local norms of `qhat K(1-chi^h)eps` are at most `0.63*12*8.41e-7*450+1e-13<0.003`. The program uses `0.004`.

Finally the sharp blend is obtained by adding `(chi^h-chi^q)rhat`. The result is, for the sharp blend,

(4.4) `|z'|_{l>=2}<=Z`, `|grad zeta|<=Y_2`, `sup_{|mu|<=0.1}|grad zeta(mu)|_H<=Y`, `|q0-qhat|<=d`.

The program finds `Z<=6.4e-7`, `Y<=0.43`, `Y_2<=0.036`, `d<=2.4e-4`, for all `t0` with `|t0-tc|<=X`.

## 5. The local layer

For `v` real and `xi>0` put `m=v+(sqrt(v^2+a^2)-v)k(v)` and

`e=e^{-xi/m}` for `v>0`, `e=(1+(v/b)^2)^{-c}k(|v|)e^{-xi/a}` for `v<0`,
`phi(v)=sgn(v)(1/2)[1-(1-B)k(|v|)]e^{-xi/n}`, `n=|v|+(sqrt(v^2+a2^2)-|v|)k(|v|)`, `B=(|v|/sqrt(v^2+b2^2))(1+c2/(1+(v/d2)^2))`,

with `(a,b,c,a2,b2,c2,d2)=(0.15,0.24,1.3,0.77,0.65,-0.2,1.2)` and `k` the cubic step that is `1` up to `4` and `0` from `40`. So `e=eps` for `v>=40`, `e=0` for `v<=-40`, `e(0,v)=1` for `v>0`, and `phi=sgn(v)eps(|v|)/2` for `|v|>=40`. For `tau>0` use `e(x/sqrt(tau),mu/sqrt(tau))`, and the same for `phi`. Put `delta=e-eps`, `w=mu e_x+e`, `psi=e_e-phi`. Then `mu delta_x+delta=w` and `delta(0,mu)=0` for `mu>0`.

For `s` in `(s1,1)` let `A_s=tau(1-K_s)/(1-s)`. Its eigenvalues lie in `[0,tau lam_l/2]`.

**Lemma 4.** For `f`, `g` on the sphere, `|<(1-K_s)f,g>|<=((1-s)/(1+s)) sup_{s<=r<=1}<K_r|grad f|,|grad g|>`.
*Proof.* Legendre's equation says `((1-t^2)K_t')'=Lap K_t`. So `1-K_s=int_s^1 K_t'dt=-int_s^1 (1-t^2)^{-1} int_t^1 Lap K_r dr dt`. Rotation fields commute with `K_r`, hence `-<Lap K_r f,g>=sum_i<K_r X_i f,X_i g><=<K_r|grad f|,|grad g|>`. The total mass is `int_s^1(1-t)/(1-t^2)dt=log(2/(1+s))<=(1-s)/(1+s)`. QED

**Lemma 5 (gain).** `<A_s e,Re><=-gmin tau` for every `s` in `(s1,1)`.
*Proof.* For zonal functions `(d/dt)<K_t f,g>=(2 pi(1-t^2))^{-1} int int f'(mu)g'(nu)sqrt(D_+)dmu dnu`, `D=1-t^2-mu^2-nu^2+2t mu nu`. (Differentiate the average over pairs of points at angle `arccos t`. For Legendre polynomials it is the addition theorem for `P_l^1`.) Take `f=e`, `g=Re`. The function `e` is nondecreasing in `mu` for every `x`, so `(e_mu(mu),e_mu(nu))_H>=0` and the integrand has one sign. Put `nu'=-nu`. Then `D=(1-t^2)-(mu+nu')^2+2(1-t)mu nu'`. Let `mu=v sqrt(tau)`, `nu'=v' sqrt(tau)`, `y=v+v'`.

*Lower bound of `D`.* If `v v'>=0`, then `D>=(1-t^2)-tau y^2`. If `v v'<0` and `|y|<=6`, the integrand vanishes unless `v,v'>=-40`, so `|v v'|<=40*46=1840`, and `2(1-t)|mu nu'|=(1-t^2)(2/(1+t))tau|v v'|<=1.3e-3(1-t^2)` for `t>=0.999`, `tau<=tau1`. For `|y|>6` only the pairs with `v,v'>=0` are kept. So in all cases `D>=(1-theta)(1-t^2)-tau y^2`, `theta=1.3e-3`. The weight that this leaves is even in `y` and has integral `(1-theta)/4`, so `-<A_s e,Re>` is at least `tau(1-theta)min_{y>=0}(g(y)+g(-y))/4` with `g(y)=(1/2)int(e_v(v),e_v(y-v))_H dv`, and for `y>6` with this integral over `0<=v<=y` only.

*The minimum.* For `0<=y<=6` the program bounds `g(y)+g(-y)` from below by quadrature with an error bound. For `y>=6` and `v>=0`, `e=e^{-xi/m(v)}` with `v<=m<=sqrt(v^2+a^2)` and `(e_v(v),e_v(v'))_H=2m m_v m'm'_v/(m+m')^3`. Here `m m_v>=v(1-1.2e-4)`. Indeed, with `S=sqrt(v^2+a^2)` one has `(v+(S-v)k)(1-k(1-v/S))-v=(S-v)(k(1-v/S)-k^2(1-v/S))>=0`, and the term `m(S-v)k'` is at least `-v*1.0008*(a^2/8)*(1.5/36)>=-1.2e-4 v`, because `k'=0` for `v<=4`. This gives the lower bound `(1-2.4e-4)int_0^1 th(1-th)(sqrt(th^2+a^2/y^2)+sqrt((1-th)^2+a^2/y^2))^{-3}dth` for `g(y)`, and the integral increases with `y`, so `y=6` is the worst case. The program multiplies the smaller of the two minima by `1-2e-3`, which covers `(1-1.3e-3)(1-2.4e-4)`. QED

**Numerical fact C (CLAIM 1).** By interval arithmetic, `<w,R delta><=q2 tau`, `(1/2)|grad(e_o-phi)|^2<=g`, `|w_o|^2<=w2 tau`, `|w_o-(tau/2)phi''|^2<=t tau`, `|delta|^2<=d2 tau`, `|Lap psi|<=c1/sqrt(tau)`, and `(1/2)int|(1+v d_v+xi d_xi)d_v psi|dv<=C`, together with bounds of the `L^1` norms of `delta`, `w_o`, `phi''`. One has `q2+g+w2+t-gmin<=0.010`, `gmin>=0.0400`, `c1<=1.41`, `C<=0.38`. The program treats `gmin` by quadrature with an explicit bound of the quadrature error. The curvature of the sphere changes `phi''` into `phi''-mu^2 phi''-2mu phi'`, whose last two terms have norm at most `cq sqrt(mu)` and are added.

**Lemma 6 (pairing).** For `z'`, `zeta` as in (4.4) and every `s0` in `[sqrt(tau),1.3e-3]` with `s0>=1e-4`,

`(2q0/tau)|<A_s psi,zeta>|<=1.001 q0[c1 Z/s0+2C(sqrt(s0)-tau^{1/4})Y]+0.36 q0|t0-tc||Lap khat|+q0 d[(gpsi+0.7)^{1/2}(N1/2+0.7)^{1/2}+c1 sqrt(d2)]`,

where `gpsi` and `N1/2` are the parts of `|grad psi|^2` and `|grad e|^2` from `|v|<40`.
*Proof.* Let `psi_r(x,mu)=psi(x/r,mu/r)` in the local variables, so `psi=psi_{sqrt(tau)}`. Split `psi=psi_{s0}+(psi-psi_{s0})`.

*First part.* `zeta=z'+(t0-tc)khat+d eps`, and `A_s<=-(tau/2)Lap` on every `l`.
(i) `|<A_s psi_{s0},z'>|<=(tau/2)|Lap psi_{s0}||z'|_{l>=2}<=(tau/2)(c1/s0)Z`. Here `z'_1=0`, and `A_s` kills `l=0`.
(ii) `|<A_s psi_{s0},khat>|<=(tau/2)|psi_{s0}||Lap khat|`, and `|psi_{s0}|^2=|(e_{s0})_e|^2+|phi_{s0}|^2<=(1/4+|delta_{s0}|)^2+0.0629<0.36^2`, because `|eps_e|^2=|eps_o|^2=1/16`.
(iii) `eps=e_{s0}-delta_{s0}`. The part with `e_{s0}` is at most `(tau/2)|grad psi_{s0}||grad e_{s0}|`, and the part with `delta_{s0}` is at most `(tau/2)|Lap psi_{s0}||delta_{s0}|<=(tau/2)(c1/s0)s0 sqrt(d2)`. For `|mu|>=40s0` one has `|eps_mu|_H^2=1/(4mu)`. So the parts of `|grad psi_{s0}|^2` and of `|grad e_{s0}|^2` from there are at most `(1/8)log(1/(40s0))<=0.7` for `s0>=1e-4`.

*Second part.* It vanishes for `|mu|>=40s0`, because `psi_r=eps_e-sgn(mu)eps(|mu|)/2` there, which does not depend on `r`. By Lemma 4, with `1/(1+s)<=1.001/2`, its pairing with `zeta` is at most `1.001(tau/2)` times the `L^1` norm (for `(1/2)dmu`) of `|grad(psi-psi_{s0})|_H` times the supremum of `|grad zeta|_H` over points at angle at most `arccos(0.999)<0.0448` from the strip. As `40s0<=0.052`, this is inside `|mu|<=0.1`, where (4.4) gives `Y`. Next, `(d/dr)(psi_r)_mu=-r^{-2}((1+v d_v+xi d_xi)d_v psi)(x/r,mu/r)`. The `H` norm gives a factor `r^{1/2}` and `dmu=r dv`, so the `L^1` norm of `(d/dr)grad psi_r` is at most `C r^{-1/2}`. The `L^1` norm of the difference is at most `int_{sqrt(tau)}^{s0}C r^{-1/2}dr=2C(sqrt(s0)-tau^{1/4})`. QED

## 6. Small forward part, `0<=tau<=1.001 tau1`

Let `p=rho_t+tau sigma_s`, `w_t=omega(t0)/omega(t)`, and use the trial `h~=r*-q0 e=h*-q0 delta`. By Lemma 2 with `p0=delta_{t0}`,

(6.1) `F_p(h~_e)=J*+<A_s h~,Rh~>+<(A_rho-A)h~,Rh~>+q0^2<w-K delta,R delta>+<A_{p,o}^{-1}res_o,res_o>`,
`res=A_s r*-q0(A_s e+w)+q0 K delta+(A_rho-A)h~`.

**Lemma 7.** For commuting `A1>0`, `A2>=0`, `<(A1+A2)^{-1}(A2 f+g),A2 f+g><=<A2 f,f>+<A1^{-1}g,g>`. (For numbers this is `(alpha f+g)^2<=(alpha+beta)(alpha f^2+g^2/beta)`, which is Cauchy-Schwarz.)

Write `res_o=A_s f+g` with `f=zeta_o-q0(e_o-phi)` and

`g=A_s chi rhat_o-q0(w_o+A_s phi)+q0(K delta)_o+((A_rho-A)h~)_o`.

*Derivation of (6.2).* Lemma 7 with `A2=A_s`, `A1=A_rho` gives `<A_{p,o}^{-1}res_o,res_o><=<A_s f,f>+<A_{rho,o}^{-1}g,g>`. Insert `r*=chi rhat+zeta`, `h~=chi rhat+zeta-q0 e` into (6.1) and collect.

1. *Terms quadratic in `zeta`.* `<A_s zeta,R zeta>=<A_s zeta_e,zeta_e>-<A_s zeta_o,zeta_o>` from `<A_s h~,Rh~>`, and `+<A_s zeta_o,zeta_o>` from `<A_s f,f>`. The odd terms cancel. What remains is at most `(tau/2)|grad zeta|^2<=tau Y_2^2/2`.
2. *Terms linear in `zeta`.* With `chi rhat` there is `2<A_s chi rhat,R zeta><=tau|Lap chi rhat||zeta|_{l>=1}`. With `e` there is `-2q0<A_s zeta,Re>-2q0<A_s zeta_o,e_o-phi>=-2q0(<A_s zeta_e,e_e>-<A_s zeta_o,phi>)=-2q0<A_s psi,zeta>`. Lemma 6 bounds it.
3. *Terms with `e` only.* `q0^2(<A_s e,Re>+<A_s(e_o-phi),e_o-phi>)<=q0^2 tau(-gmin+g)` by Lemma 5 and fact C.
4. *Terms with `chi rhat`.* `<A_s chi rhat,R chi rhat>-2q0<A_s chi rhat,R eps>-2q0<A_s chi rhat,R delta>`. The first two are `tau W(s)`, and the last is at most `tau q0|Lap chi rhat||delta|`.
5. *The term `q0^2<w-K delta,R delta>`* is at most `q0^2(q2 tau+sum_l|P_l(t0)|d_l^2)`, `d_l=|delta_l|`.
6. *Terms with `A_rho-A`.* Put `B_l=w_t r_l(t)-r_l(t0)`, `x_l=|h*_l|` and `g'=g-((A_rho-A)h*)_o`, that is

`g'=(A_s chi rhat)_o-q0(w_o+A_s phi)+q0(K delta)_o-q0((A_rho-A)delta)_o`.

Then `<(A_rho-A)h~,Rh~><=sum_l(-1)^lB_lx_l^2+sum_l|B_l|(2q0x_ld_l+q0^2d_l^2)`, and
`<A_{rho,o}^{-1}g,g><=sum_odd(B_l^2x_l^2+2|B_l|x_lg'_l+g'_l^2)/(w_tr_l(t))`, where `g'_l` now stands for the norm. For odd `l` put `alpha=w_tr_l(t)`, `beta=r_l(t0)`. Then `-(alpha-beta)+(alpha-beta)^2/alpha=-beta+beta^2/alpha`. So the terms quadratic in `x_l` add up to `w_tE_t-E_{t0}+D_t/w_t-sum_odd r_l(t0)x_l^2`. By Lemma 3 the last sum is `E_{t0}`, and the total is `Psi(t)` below.

The result is

(6.2) `F_p(h~_e)-J* <= Psi(t)+tau{W(s)+Y_2^2/2+|Lap chi rhat|(|zeta|_{l>=1}+q0|delta|)+q0^2(g-gmin+q2)} + 2q0|<A_s psi,zeta>| + q0^2 sum_l|P_l(t0)|d_l^2 + E(t)`,

`W(s)=(<A_s chi rhat,R chi rhat>-2q0<A_s eps,R chi rhat>)/tau`,
`Psi(t)=w_t E_t+D_t/w_t-2E_{t0}`, `E_t=sum_even r_l(t)x_l^2`, `D_t=sum_odd r_l(t0)^2x_l^2/r_l(t)`,

and `E(t)` has exactly these four terms:

* (E1) `2q0 sum_l|w_tr_l(t)-r_l(t0)|x_ld_l`,
* (E2) `q0^2 sum_l|w_tr_l(t)-r_l(t0)|d_l^2`,
* (E3) `(1/w_t)sum_odd g'_l^2/r_l(t)`,
* (E4) `2 sum_odd|1-r_l(t0)/(w_tr_l(t))|x_lg'_l`.

Lemmas 1 to 3 and the inequality (6.2) before the estimates of its single terms are also tested in a model with finitely many directions, where they hold exactly (`src/test_algebra.py`).

*Bounds of the pieces.* `|zeta|_{l>=1}<=Z+|t0-tc||khat|+d/sqrt8`, since `|eps|^2=1/8`. For `d_l`, `|delta|^2<=d2 tau`, and (2.2) gives `d_l<=1.1284 L1d tau^{3/4}` for each `l`, with `L1d` the scaled `L^1` norm of `(1-mu^2)^{-1/4}|delta|_H`. For `g'_l` use the triangle inequality. The first part is at most `(tau/2)lam_l|(chi rhat)_l|`. For the second part let `theta_l tau lam_l/2` be the eigenvalue of `A_s`, `0<=theta_l<=1`. A convex function of `theta_l` is largest at an endpoint, and the squares of both endpoint values are summable, so `|w_o+A_s phi|^2<=|w_o|^2+|w_o-(tau/2)Lap phi|^2<=(w2+t)tau` up to the curvature correction. **This holds for every `s`, so no case distinction in `s` is needed.** For a single `l` the `L^1` norms give `|(w_o+A_s phi)_l|<=1.1284(L1w+L1F)tau^{3/4}`. The third and fourth parts are at most `q0|P_l(t0)|d_l` and `q0|B_l|d_l`. The bounds for single `l` are used up to a cut in `l`, and the `L^2` bounds beyond it. For `l>6001`, `x_l<=q0|eps_l|+|zeta_l|` and `sum lam_l|zeta_l|^2<=Y_2^2`.

**The point `t0`.** `Psi(t0)=0` by Lemma 3. Also `Psi'(t0)=0`.

*Proof.* For `t'` in `I=[tc-X,tc+X]` let `x_l(t')=|(h_{t'})_l|`, and let `Psi^{t'}` be `Psi` with `t0` replaced by `t'` everywhere. With `tau=0` and `q=0` in (6.2) one has `J(delta_t)<=J(delta_{t'})+Psi^{t'}(t)`. By Lemma 3 the derivatives of `omega` cancel, and

`(Psi^{t'})'(t')=D(t'):=-sum_{l>=2}(-1)^lP_l'(t')x_l(t')^2`.

The bounds (4.4) hold for every `t'` in `I`, so `x_l(t')^2<=2q^2|eps_l|^2+2|zeta_l|^2` with `|eps_l|^2<=C l^{-3}` and `sum lam_l|zeta_l|^2<=Y_2^2`, uniformly in `t'`. As `|P_l'|<=C l^{1/2}` and `|P_l''|<=C l^{3/2}` near `I`, the series `D` converges uniformly and `|(Psi^{t'})''|<=C'` near `I` with a common `C'`. Each `x_l(t')` is continuous. Indeed `v=h_{t'}-h_{t''}` satisfies `mu v_x+A_{t'}v=(A_{t''}-A_{t'})h_{t''}` with inflow `0`, and the energy estimate (4.2) bounds `|v|_{l>=2}` by `C|t'-t''|(sum_l l x_l(t'')^2)^{1/2}`, which is finite. So `D` is continuous on `I`.
By CLAIM 2, `t0` is an interior point of `I`. For `t'` in `I`, `J*=J(delta_{t0})<=J(delta_{t'})+Psi^{t'}(t0)<=J*+D(t')(t0-t')+C'(t0-t')^2`. So `D(t')(t0-t')>=-C'(t0-t')^2`. For `t'<t0` this gives `D(t')>=-C'|t0-t'|`, and for `t'>t0` it gives `D(t')<=C'|t0-t'|`. Letting `t'` tend to `t0` from both sides gives `D(t0)=0`. QED

**Dependence on `tau`.** Write the right side of (6.2) as `Psi(t)+tau B(tau)+E(t)`, where `B` contains the braces, the pairing and the term with `d_l^2`. The program bounds `B(tau)` by a nondecreasing function on each cell (in the pairing `tau^{1/4}` is taken at the lower end of the cell), and `E(t)<=X(h,tau)` with `h=|t-t0|` and `X` nondecreasing in `h` and `tau`. By Taylor's formula `Psi(t)<=-c h^2`, where `-2c` bounds `Psi''` on the interval. The quotient `X/tau` is not monotone in `tau`, since `X` contains terms like `h tau^{3/4}`. Two arguments are used.

*(i) Cells `ta<tau<=tb` with `ta>0`.* `(X(h,tau)-c h^2)/tau` is at most the larger of `V/ta` and `V/tb`, `V=X(h,tb)-c h^2`.

*(ii) The last cell `0<tau<=tb`.* Say that a function `Q(h,tau)>=0` has weight `a` if `Q(sqrt(lambda)h,lambda tau)<=lambda^a Q(h,tau)` for all `h,tau>=0` and `0<lambda<=1`. A constant has weight `0`, `h` and `sqrt(tau)` have weight `1/2`, `tau^{3/4}` has weight `3/4`, and `tau` has weight `1`. Weight `a` implies every smaller weight. Sums, minima, suprema and square roots of sums of squares of functions of weight `a` have weight `a`, and the weights of factors add up. In this cell the program uses the following bounds, where `C` stands for numbers that depend on `l` only.

* `|B_l|<=C h` and `|1-r_l(t0)/(w_tr_l(t))|<=C h`, weight `1/2`. The slopes hold for all `l`, with `C<=C0 sqrt(l)`. The factors `1/w_t` and `1/r_l(t)` are replaced by their suprema over `|h|<=0.0299`.
* `d_l<=min(C tau^{3/4},(d2 tau)^{1/2})`, weight `1/2`.
* `g'_l`, each part of weight `1/2` at least: `C tau`, `min(C tau^{3/4},C sqrt(tau)+C tau)`, `C d_l`, `C h d_l`. The square sum of `g'` and its tail sums also have weight `1/2` as norms.

So (E1) has weight `1/2+1/2`, (E2) at least `1/2+1`, (E3) `2(1/2)` and (E4) `1/2+1/2`. The cuts in `l` in the tail sums are free parameters, and a minimum over them keeps the weight. Hence the bound `X` of `E(t)` has weight `1`. With `tau=lambda tb` and `h=sqrt(lambda)h'` this gives `(X(h,tau)-c h^2)/tau<=(X(h',tb)-c h'^2)/tb`. So it suffices to bound the right side for all `h'>0`. The program does this on cells for `h'<=0.0299`. In `X` the powers of `h` are at most `h^2`, so `X(h',tb)/h'^2` is nonincreasing in `h'`, and one inequality `X<c h'^2` at the largest cell settles all larger `h'`.

**Numerical fact D (CLAIM 4).** `W(s)<=-0.0144` for `s` in `(s1,1)`. `Psi''<=-0.0134` for `|t-tc|<=0.0299`. For every cell of a partition of `(0,1.001 tau1]` in ratio `1.03` with last cell `(0,1e-10]`, and every `t` with `|t-t0|<=0.0295`, the right side of (6.2) is at most `-0.0012 tau`. In this range of `t` the lower bounds of `r_l(t)` are minima over the cells themselves. (The number `kappa` of 4.3 is a bound for `|t-tc|<=X` only, and `r_3` falls to `0.556` for `|t-tc|<=0.03`.) In (6.2) the product `q0^2(g-gmin)` has a negative second factor and is evaluated with the lower bound `qhat-d` of `q0`. The other factors `q0` stand with nonnegative bounds and are replaced by `qhat+d`. For the other `t` in `[-1,s1]`, `Psi(t)<0` and `Psi(t)+E(t)<0` with `E(t)` taken at `1.001 tau1`, where `E` is largest, and `B(tau)<0`.

## 7. Conclusion

Let `p` be a law. If `rho=0` or `tau>=tau1`, section 3 gives `J(p)<J0<=J*`. If `0<tau<tau1`, section 6 and (2.1) give `J(p)<J*`. If `tau=0`, then `p` without its atom at `1` is a multiple of an average of the `rho_t`. The trial `h*_e` gives `J(p)<=J*+(average of Psi)`, and `Psi(t)<0` for `t` different from `t0`. So `J(p)<=J*`, with equality only if `p` without its atom at `1` is a multiple of `delta_{t0}`. In that case equality holds by scaling. A second maximiser of `J(delta_t)` would contradict this, so `t0` is unique. With `Z=3/4-3J` the theorem follows. QED

## 8. Rounding, quadrature and what is certified

CLAIM 1 is computed with outward rounded interval arithmetic, in which rational constants such as `1/36` or `4c(c+1)` are intervals too, except for the quadrature of `gmin`, which has an explicit error bound. CLAIMS 2 to 4 are **not** interval arithmetic. They are double precision evaluations (extended precision where stated) with allowances. This section states where each allowance comes from. `u=2^{-53}` and `uL=2^{-64}` are the unit roundoffs of the two formats.

**Lemma 8 (three term recurrence).** Let `P_l(t)`, `|t|<1`, be computed by `P_{l+1}=((2l+1)tP_l-lP_{l-1})/(l+1)` with unit roundoff `u` and `l u<1e-6`. The error is at most `11.1(l+1)u min(l+1,(1-t^2)^{-1/2})`.
*Proof.* One step adds an error of at most `11u max(|P_l|,|P_{l-1}|)`, namely `2*4u` from the first product and the common operations and `3u` from the second. Let `e_j` be the response of the recurrence to a unit error at index `m`, so `e_m=1`, `e_{m-1}=0`. Put `t=cos(theta)`, `D_j=e_j-e^{i theta}e_{j-1}`. The recurrence gives `D_{j+1}=e^{-i theta}D_j-Re(e^{-i theta}D_j)/(j+1)`. This only shortens the real part, so `|D_j|<=|D_m|=1`. The imaginary part of `D_j` is `-sin(theta)e_{j-1}`, so `|e_{j-1}|<=1/sin(theta)`. Also `|e_j|<=|e_{j-1}|+1`, so `|e_j|<=j-m+1`. Sum over `m<=l`. QED

**Lemma 8a (recurrence for `R_l`).** Let `R_l=(1-P_l(1-y))/y`, `0<y<=10^{-3}`, be computed in double precision by `R_0=0`, `R_1=1`, `R_{l+1}=((2l+1)((1-y)R_l+1)-lR_{l-1})/(l+1)`, for `l<=6001`. The error of `R_l` is at most `1.1 u'(lam_l/2)(l+2)^2` with `u'=1.2e-16>2^{-53}`.
*Proof.* One has `0<=R_l<=L_l:=lam_l/2`, and `L_l` satisfies the recurrence with `y=0`, that is `(l+1)L_{l+1}=(2l+1)(L_l+1)-lL_{l-1}`. The step from `l` to `l+1` has four operations on the first product, one on `lR_{l-1}`, and the subtraction and the division. Up to a factor `1+2e-8`, treated below, its rounding error is at most `4u(2l+1)(L_l+1)/(l+1)+u lL_{l-1}/(l+1)+2uL_{l+1}`. As `(2l+1)(L_l+1)/(l+1)=L_{l+1}+lL_{l-1}/(l+1)<=2L_{l+1}`, this is at most `11u L_{l+1}`. The homogeneous recurrence is the one of Lemma 8, so a unit error at index `m` has at index `l` a response of at most `l-m+1`. Steps `m=2,...,l` give the error `11u sum_{m=2}^l (l-m+1)m(m+1)/2<=11u l(l+1)(l+2)(l+3)/24=0.917u(lam_l/2)(l+2)(l+3)`. This is at most `u(lam_l/2)(l+2)^2(0.917*1.2)` for `l>=3`, since `(l+3)/(l+2)<=1.2`, and `0.917*1.2<=1.1005`. The factor `u'/u>=1.08` covers the last digit and the higher order terms: by induction the computed `R_l` are at most `L_l(1+1e-8)`, because the bound just found is below `4e-9 L_l` for `l<=6001`, so each step error is at most `11u L_{l+1}(1+2e-8)`. For `l=2` the sum is `33u<=1.1u*3*16`. QED

**Lemma 9 (quadrature for `eps_l`).** `eps_l=(1/2)sqrt(2l+1)int_0^{pi/2}F(theta)dtheta`, `F=P_l(sin theta)cos(theta)e^{-x/sin theta}`. Consider a panel with centre `m`, half length `h` and `n` nodes, and an ellipse with foci at its ends and parameter `rho>1`, contained in `0<Re theta<pi`. If `|F|_H<=M` in the ellipse, the error of the Gauss rule on the panel is at most `8hM rho^{-2n}/(1-1/rho)` in `H`. In the ellipse `|P_l(sin theta)|<=e^{l|Im theta|}`, and `|e^{-x/zeta}|_H=|zeta|(2Re zeta)^{-1/2}`, `|e^{-x/zeta}/zeta|_H=(2Re zeta)^{-1/2}`.
*Proof.* The Chebyshev coefficients of `F` on the panel are at most `2M rho^{-k}`. The rule is exact for degree `2n-1`, and the integral and the rule are each at most `2h` times the supremum. This gives `4h sum_{k>=2n}2M rho^{-k}`. The bound of `P_l` is Laplace's integral, since `cos(zeta)+i sin(zeta)cos(phi)` is a convex combination of `e^{i zeta}` and `e^{-i zeta}`. QED
The first panel `(0,h0)`, `h0=2^{-54}`, is not analytic at `0`. There the integral and the rule are bounded separately, together by `(2/3)h0^{3/2}` for `eps_l` and `(2h0)^{1/2}` for `eps_l'`, both times `sqrt(2l+1)`. (For `mu^{-1/2}` the Gauss sum is at most the integral, because all even derivatives are positive.) The nodes and `P_l` at the nodes are computed in extended precision. Their errors are bounded by Lemma 8 with `uL`, by the node errors `h dl` of Lemma 10 times `|P_l'|<=l(1-mu^2)^{-1/2}`, and by the weight errors of Lemma 10 times the integrand. For `N=6000` the sum of all these errors is at most `3.2e-13` for `|eps_l-eps^q_l|` and `1.2e-6` for the derivatives, at `l=6001`, and much smaller for small `l`.

**Lemma 10 (Gauss rules).** The nodes are found by Newton's method in extended precision. Let `beta` be the computed `|P_n|` at a node plus the bound of Lemma 8. Since `P_n` changes sign within `dl=1.01 beta/|P_n'|+4uL` of the node and the nodes are farther apart than that, these are all the zeros. The relative error of the weight `2/((1-x^2)P_n'(x)^2)` is at most `4.1n beta/((1-x^2)|P_n'|)+4.1dl/(1-x^2)+40uL`, because `(1-x^2)P_n''=2xP_n'` at a zero. The program asserts `dl<1e-16` and a weight error below `1e-5` (largest near the ends, about `1e-11` in the middle). Integrals with positive integrands are multiplied by `1+1e-5`. The surface term `S` uses the weight errors node by node.

**Lemma 11 (stored exponentials).** Let `f(x)=sum_k|c_k|e^{-kx}` with `k>0`. Then `|x f'|_H<=2^{-1/2}|f|_H`. Let the trapezoidal rule use the points `y_n=y_0+n h` with `y_0<=y_n<=y_1`, and put `Y=(y_1-y_0)+max(|y_0|,|y_1|)`. If the library exponential is correct to 4 units in the last place, the errors of the stored values of `e^{-k e^y}e^{y/2}h^{1/2}` change the discrete norm of an exponential sum with coefficients `c_k` by at most `(1.21Y+40)u` times the discrete norm of `f`.
*Proof.* `|xf'|^2=sum|c_k c_j|2kj/(k+j)^3<=(1/2)sum|c_k c_j|/(k+j)=(1/2)|f|^2`, because `kj<=(k+j)^2/4`. A computed point differs from `y_n` by at most `Yu`. So the computed exponent `k e^y` has the relative error at most `(Y+9)u`, and `e^{-k e^y}` has the relative error at most `(Y+9)u k e^y+8u`. The factors `e^{y/2}`, `h^{1/2}` and the products add `(Y/2+11)u`. With `x=e^y` the first part has a norm of at most `(Y+9)u|xf'|<=(Y+9)2^{-1/2}u|f|`. The sum is at most `(1.2072Y+25.4)u|f|`. The rest up to `1.21Y+40` covers the terms of second order and the difference between the discrete and the exact norms, which is below `1e-13` relative. (Where `k e^y>745` the stored value is `0` and the exact value is below `1e-320`.) QED
The program asserts `1.21Y+40<=400`. In the final run `Y` is about `205`.

**List of the allowances in CLAIMS 2 to 4.**

| Quantity | Allowance | Origin |
|---|---|---|
| `H` norms of exponential sums | `(n+400)u` times the norm of the sum of absolute values, plus `1e-13` relative, `1e-26` for the trapezoidal rule | `n` products and additions, `400u` by Lemma 11. The rule starts at `log x=-(log s_max+62)`, so truncation (`1.2e-27`) and aliasing (`8.6e-28`) together are below `2.2e-27`, against the `1e-26` that is used |
| Coefficients of `hhat` and of the residuals | `8u` and `44u` of the sum of absolute values | at most `8` and `44` operations per coefficient, counted |
| `P_l(tc)` in the residuals | Lemma 8 with `uL`, times the norm of row `l` of `hhat` | the error multiplies `hhat_l` |
| `eps_l`, `eps_l'` | Lemma 9 | added to each norm |
| Lower bounds | separate lower norms, reduced by the same allowances | used in `F_tc>=`, in `Psihat` and in the sums that are subtracted |
| Traces at `x=0` | `bE_l=1.1e-19 n sum_k|c_{lk}|+2u|b_l|` | summation in extended precision |
| Surface term `S` | `sum_i w_i x_i(2|f_i|de_i+de_i^2)` with `f` the defect and `de_i=sum_l bE_l sqrt(2l+1)|P_l(x_i)|` plus rounding of `P_l` and of the nodes | exact, sharp weights `|P_l(x_i)|`. The value is `1.1e-12` |
| Rows `l>N+1` | the factors `1+b`, `1/(1-b)`, `b` the envelope (2.2) at the row and `t` in question. In the search over all `t` in section 6 `1-b` is replaced by `max(1-b,0.35)` | (2.2), and `r_l(t)>=0.35` for odd `l` where `b>0.65` (section 3). Even rows do not occur in a denominator. At `N=6000`, `t=tc` one has `b<=0.0108` |
| Rows `l>K` in section 3 | `w(1+b)`, `(1+c tau)/(w(1-b))` and `min(tau,1/c)lam_l/2` | eigenvalues of `Lambda p`, section 3 |
| Truncation at `4e5` and `2e5` terms | integral comparison | `|eps_l|^2<=1/(8(l-1/2)^2(l+3/2))` |
| `Psihat'(tc)` | slope of `omega` times the bound of `|E-D|`, computed as `|omega'/omega|<=0.576` | product rule |
| `R_l(s)` in section 3 and in `W` | `1.1 u'(lam_l/2)(l+2)^2`, `u'=1.2e-16` | Lemma 8a |
| Sums in section 3 | `1.2e-12` times the sum of the absolute values, at least `1e-12`, and `1e-10` for `tau=infinity` | fewer than `1e4` terms |
| Sum for `W` | `1e-6` | far more than the rounding of a sum with fewer than `1e4` terms and absolute sum below `1` |

Remaining rounding, in the final additions of a few numbers, is below `1e-13` relative and is covered by the round-ups in the table. The smallest margins are the following. In CLAIM 2, `lo-J0>=1.0e-10` and `J1-hi>=7.2e-11`, where the two bounds of `F_tc(hhat_e)` differ by `1.8e-11`. The far part of CLAIM 2 is `-5.8e-6`. The stored decimals that stand for exact numbers are rounded in the direction the proof needs, which `src/test_constants.py` checks against 50 digits. Products of a few such numbers in CLAIM 1 are covered by its final round-up of `1e-5`. In CLAIM 3 the smallest absolute margin is `0.0040 tau` at `tau=7e-7`, about `2.8e-9`. In CLAIM 4 it is `0.0012 tau` near `t0`, and `4.1e-6` away from `t0`. In CLAIMS 2 and 4 the margins depend on analytic constants more than on rounding. Section 6 has little room near `t0`. The leading terms of (6.2) give about `-0.011 tau` to `-0.0125 tau`, and all but `0.0012 tau` of this is spent on the bounds of the other terms. The direct value of the functional in `src/test_section6.py` is about `-0.019 tau` to `-0.026 tau` at `tau=2e-5`. Two constants are also close to their bounds: `min_l r_l=0.5662` against `kappa=0.566`, and `gmin>=0.04012` against `0.0400`.

**What this is.** A computer assisted proof whose numerical part relies on IEEE arithmetic and on the allowances above. It is not a formal proof in a proof assistant.

**Tests that are not part of the proof.**

* `src/independent_tests.py` shares no code with `verify.py`. It solves (1.1) by discrete ordinates for random laws and recomputes the local constants on grids.
* `src/test_bounds.py` and `src/test_rounding.py` compare the bounding functions of `verify.py` with 50 to 80 digit arithmetic. The second covers Lemmas 8 to 11 with 8a, the contour bounds of 4.4 (g), the surface term, the two sided norms and three analytic constants of 4.4.
* `src/test_constants.py` compares 47 stored decimals with 50 digit values, each with the direction that the proof needs.
* `src/test_directions.py` evaluates the functionals of sections 3, 4 and 6 directly at random parameters and compares them with the bounds as coded. It is meant to find bounds that point the wrong way.
* `src/test_algebra.py` tests Lemmas 1 to 3 and (6.2) in a model with finitely many directions.
* `src/test_section6.py` evaluates `F_p` of section 6 directly for the trial `h~` and compares it with the leading terms of (6.2). `src/compare_resolutions.py` compares the solutions for two values of `N`.
* Negative controls. The test of section 3 used at `tau=1e-9`, and the test of section 6 without the gain `gmin`, must fail, and the program checks that they do.
