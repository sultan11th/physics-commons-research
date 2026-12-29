# Protocol, fixed before any new chain was run

Block H10 of PC-4354. Periodic 16x16 lattice, t=1, t'=0, U=8, 112+112 electrons, N=256.

- Base function psi: published state `proj16x16-t0-nv4` (SHA-256 b3f30b14f474b9ef3f20b30ab2d3e43631c8b3744048ea3ccb01de1980e2a73c), with its own activation (tanh form of GELU).
- Eref = -0.760115*256, h = H - Eref, e(x) = (h psi)(x)/psi(x), f(e) = e/sqrt(1+(e/8)^2).
- State: phi(x) = (1 - 0.03 f(e(x))) psi(x). It is one fixed function.
- Start configurations: public chains 6926 to 8191 (1266 chains). No earlier result used them.
- Pass A: 3 own Metropolis sweeps per chain (224 proposals each, one of 224 electrons and one of 4 directions, both uniform, a blocked move is a rejection, acceptance min(1, psi'^2/psi^2)), then one measurement. Seed 2026122901.
- Pass B: 1 more sweep from the last configuration of pass A, then a second measurement. Seed 2026122902.
- Both passes are always run in full: 2532 measurements. No energy is looked at before pass B has ended.
- Measurement: e(x) over all hops, and K neighbours y drawn with probability |w_xy|/Z(x). K = 1, 3, 6, 12, 20 for |e| below 2, 3, 4, 6 and above.
- A = e + 2a f e + a^2 f(x) [(V-Eref) f(x) + mean over draws of Z sign(w) f(y)], B = (1+a f)^2, a = -0.03.
- PRIMARY: E1 = Eref + mean(A - b1 (e-m1))/mean(B), b1 = 1.0263, m1 = mean energy of the published measurement minus Eref.
- SECOND: also - b2 (e^2-m2), with b1 = 1.0064, b2 = -0.02667, m2 = second moment of the published measurement about Eref.
- m1 and m2 come from the 64 published sweeps (`series.npz`). Their joint error is the standard error of the fixed combination b1 e + b2 e^2 over 16 blocks of 4 sweeps: 1.09e-5 (primary) and 1.39e-5 (second) per site.
- Statistical error: linearised ratio with the two measurements of one chain averaged first (1266 independent units), added in quadrature to the outside error.
- PRIMARY passes if E1/256 + 3 sigma < -0.7603. SECOND passes if E2/256 + 3 sigma < -0.7604.
- Reported without pass or fail: the raw value without outside input, the linear states a = -0.03 and a = -0.04 from the same samples with controls (b1, b2) = (0.9707, -0.08477) and (0.9493, -0.12399), and the difference of the last one from the published -0.76072(13).
- The coefficients were fitted only on the public archive of #9755 (chains 0 to 6911).
