# Proved: Clifford+T on dual-rail pairs under amplitude damping, threshold at least 1/848 per step

**Status: partial result.** The problem has four parts.
- Settled, under the hypotheses in "Limits": a code and a universal gate set that keep a damping fault in a specified class, the support and the order of this class, and a positive circuit-level threshold with a number.
- Partly settled: the advantage over a generic scheme. Proved is the exponent of the error, at least $`d`$ against at most $`(d+1)/2`$ for the same circuit on bare qubits, and a ratio of qubits in the limit of target error to 0, which is proved to exceed 1 only for $`p\le2\cdot10^{-7}`$.
- Open: a better threshold than a generic scheme, and a saving of qubits at finite targets and realistic damping.

**What was known.** That dual-rail gates can keep damping detectable and preserve the structure of the noise is public (arXiv:2208.05461, Sec. III). That fewer than $`d`$ losses seen only at the final measurement can be corrected is proved for an atom-loss memory (arXiv:2603.04156, Theorem 2). See "What is new and what is not".

**Answer.** Each qubit of a planar-code cluster state is stored in a pair of bare qubits ($`|10\rangle`$, $`|01\rangle`$). All gates conserve the excitation number of every pair: exchange inside a pair, rail phase, and a controlled phase between one rail of each of two pairs. Damping acts at all times on all bare qubits, also inside every gate, preparation and measurement. There is no separate loss flag. A loss is read from the final measurement of the pair.

**Error class, support and order.** The no-jump term is exactly trivial on the code at every order in the damping rate. A jump during any gate is the loss of one pair. Its support is the pair and its graph neighbours (at most 5), and it acts on the neighbours only by operators diagonal in Z. Every set of at most $`d-1`$ losses in a distance $`d`$ memory is corrected exactly.

## Results

With $`p=1-e^{-\gamma\tau}`$ the damping probability per time step $`\tau`$:

1. **Exact law.** Discard the records of all lost pairs and of their neighbours. The remaining records have exactly the law of the noise-free circuit, for adaptive circuits too (`proof.md`, Lemmas 1 and 2).
2. **Decoding.** Logical outcomes can be read exactly from the remaining records unless a chain of $`d`$ losses occurs (Lemmas 3 to 7).
3. **Threshold.** Positive and proved. The threshold for universal computation is at least $`1/848\gt 0.1179`$ percent per step, with a logical CNOT allowed on every layer once the blocks are born. The threshold for a memory (one basis, logical X stored and read, the mirrored circuit does the same for logical Z) is at least $`1/392\gt 0.2551`$ percent per step. In loss per pair lifetime the two values are at least $`1/82\gt 1.219`$ percent and $`1/42\gt 2.38`$ percent.
4. **Universal gates without distillation.** $`T|+\rangle`$ is grown from one pair to distance $`d`$ in stages. The birth is accepted with probability at least 0.420 at $`p=10^{-4}`$ and 0.958 at $`p=10^{-5}`$, for every $`d`$. The rule of acceptance looks only at how wide the clusters of losses near the growth steps are, and it is monotone: removing losses never turns an accepted birth into a rejected one. The bound on the error after acceptance needs this. An accepted state is exact unless a chain of $`d`$ losses occurs. The cost is $`O(\log^4(N/\varepsilon))`$ pairs per gate.
5. **Bare qubits, any decoder (discrete model: ideal gates, each followed by one step of damping).** The same circuit with one bare qubit per node, at the same $`\gamma`$ and the same gate times, has logical error at least $`p^{(d+1)/2}/(4(d+1))`$ for a distance $`d`$ memory. A bare T state grown in the same way has infidelity above $`p/4`$ (average over two phases that differ by $`\pi`$) at every distance and for every acceptance rule. With damping during the gates both statements hold with a positive constant that depends on the readout pulse, and no explicit value is claimed.
6. **Advantage.** The error exponent in $`p`$ is at least $`d`$ against at most $`(d+1)/2`$, in both models. For a memory with target error $`\varepsilon\to0`$ the bare version needs at least $`R(p)`$ times as many bare qubits, with both rails counted, where $`R(p)\to2`$ as $`p\to0`$ and $`R(p)\gt 1`$ for all $`p\le2\cdot10^{-7}`$. The limit 2 holds in both models, the formula for $`R(p)`$ and its range in the discrete model. At finite targets the proved ratio is below 1 in 13 of the 15 cases in `check_output.txt`, for example 0.50 at $`p=10^{-6}`$ and target $`10^{-15}`$. Example for T states at $`p=10^{-4}`$, $`d=15`$: the failure bound is below $`10^{-16}`$ for each pair used, while a bare birth on this circuit has infidelity above $`2.5\cdot10^{-5}`$, averaged over the phases $`\varphi`$ and $`\varphi+\pi`$. This is a statement about births on this circuit, not about other ways to make T states.

## Reproduce

`python3 -I verify.py` (Python 3 with numpy, about one minute, one core). It prints one line for each of the six claims and exits with 0 only if all pass. The output is in `check_output.txt`. The general statements for all distances are proved in `proof.md`. The program checks the exact integer statements on explicit circuits, the constants, the inequalities, and negative controls. All random tests have fixed seeds and fixed counts. Decodability after the rejection rule is tested with three blocks up to distance 3 and logical CNOTs earlier than the proof allows, with three blocks at distance 4 and two blocks at distance 5 and CNOTs as in the proof, and with one block at distances 5, 9 and 17, where the rule for larger windows matters. The monotonicity of the rule is tested on random nested sets, and a rule with shortest path distances, which is not monotone, serves as a negative control.

## What is new and what is not

Known before:
- The code itself. Two uses of the amplitude damping channel with a suitable encoding simulate an erasure channel, and erasure codes can be used as outer codes (arXiv:1001.2356).
- Dual-rail damping is a heralded erasure (arXiv:2208.05461, Eq. 3). A damping error at any time during their one- and two-qubit gates is detectable, and the structure of the noise is preserved (Sec. III there, thresholds by simulation).
- The mechanism of Lemma 1. Number-conserving universal gates with detected jumps are in quant-ph/0206025. The general condition for subspaces that decay uniformly, with dual-rail qubits and number-conserving Hamiltonians as an application, is in arXiv:2403.00163.
- The existence of some positive threshold is not new in itself. Threshold theorems cover generic stochastic noise (quant-ph/0504218, quant-ph/0610063) and leakage faults (quant-ph/0511065).
- The cluster state and its loss threshold of 24.9 percent from percolation (arXiv:1005.2456, quant-ph/0703143).
- The exponents $`d`$ and $`d/2`$ as heuristics or fits (arXiv:2408.00829, arXiv:2412.07841, arXiv:2504.02935), and transversal gates with few rounds (arXiv:2406.17653, which assumes reliable T states).
- Proved circuit-level thresholds for cluster states with local stochastic noise, for example arXiv:2209.09774 (long-range entanglement with Clifford gates). A universal gate set for erasures without measurements is studied numerically in arXiv:2612.26230.

**Loss seen only at the final measurement.** This is the closest recent work.
- arXiv:2603.04156 treats atom loss that removes all later gates of the atom, with a surface-code memory. It proves that its decoder corrects every set of fewer than $`d`$ losses (Theorem 2), and that the error scales with exponent $`d`$ below an unspecified constant (Theorem 3). So for a memory, neither the absence of a loss flag nor Theorem A.3 is new as an idea.
- arXiv:2607.29443 uses a three-state readout at the end and no erasure checks in between, for a surface code in which a leaked qubit makes its gates trivial. It finds a minimum uncorrectable weight $`\ell`$ for an $`\ell\times\ell`$ code, and thresholds by simulation.
- arXiv:1409.4880, arXiv:2502.20558 and arXiv:2609.02428 study late detection by simulation.
- quant-ph/0507036 is the earliest result of this kind that we know. It shows that computation with tree-encoded cluster states is possible below 50 percent loss of qubits, with destructive measurements only. In its model the cluster state is made first, and then each qubit is lost with a fixed independent probability. There are no errors on partners from unfinished gates and no damping during the construction. So its number is far higher than ours and it does not give the present result.
- What these papers do not contain: a jump in the middle of a gate with the no-jump term under the damping master equation, an explicit proved number for the threshold per time step with damping in the gates, a proof for a universal circuit with T states in this model, and a lower bound for bare qubits.

**The erasure threshold 0.292 of quant-ph/0312190.** That theorem covers universal computation and its number is far higher than ours. It does not give the present result. It assumes that an operation is free of errors if no error is detected, and that prepared states with a detected error are discarded before use. Both need a loss flag at the time of the operation. It also allows gates between any two qubits without delay. Here a loss is seen only when the lost pair itself is measured, after it has acted on its partners. Our proved value of $`1/82`$ (1.219 percent) loss per pair lifetime is far below 0.292 and below simulated loss thresholds, for example 2.6 percent in arXiv:2412.07841 (other circuits and other definitions of the rate).

**T states under loss.** arXiv:1005.2456 discards a T state if any loss occurs in a $`d\times d\times d`$ volume, with acceptance about $`(1-p_{\rm loss})^{d^3}`$. There $`d`$ is a small constant, and distillation follows. It asks for methods with lower overhead. It also expects, without a proof, that losses during construction leave a substantial threshold.

New here, all with proofs:
1. The records outside the lost pairs and their neighbours have exactly the noise-free law, with damping inside all gates and for adaptive circuits with T states.
2. A threshold of at least $`1/848`$ per step for universal computation without loss flags, and $`1/392`$ for a memory.
3. A birth of T states with an acceptance that is bounded below for every $`d`$ and with no error floor.
4. A lower bound for the same circuit on bare qubits, for the damping channel itself and any decoder.

The earlier public submission on this problem, issue #3116 (partial result), uses a dual-rail Steane code and assumes ideal loss flags. Nothing is taken from it.
For orientation only, since circuits and noise models differ: the pseudothreshold quoted in arXiv:2503.22108 for the 4-qubit damping code is $`1.5\cdot10^{-4}`$, and a proved threshold for generic stochastic noise is $`1.94\cdot10^{-4}`$ (quant-ph/0610063).

## Limits

- All bare qubits have the same damping rate. Other noise (dephasing, control errors, wrong readout) is not included.
- The preparation of a pair is an ideal $`|10\rangle`$ followed by one step of damping, or a resonant pulse of one step with damping during the pulse. In the second case the loss probability of this step is at most $`p`$ (`proof.md`, Lemma 0), and all bounds hold.
- Logical CNOT gates need stacked patches (connectivity between two layers) or couplers of longer range. The schedule has no time for moving patches. With $`m`$ extra steps per layer for moves the proved threshold is $`1/(848+64m)`$. Classical processing is free of errors.
- No threshold advantage is shown, and the comparison is with one scheme only. The thresholds are lower bounds. The saving in qubits is proved only for very small $`p`$. At $`p=10^{-6}`$ the proved ratio is 0.927, so there the proof gives no saving for a memory. The doubled exponent and the missing floor for T states hold in the whole proved range.
