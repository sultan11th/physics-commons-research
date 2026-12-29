# Search code

These programs found the data in `certificate.json`. They are not needed to check the result, and `verify.py` imports none of them.
Every program takes this folder as its first argument, for example `python3 -I lift2.py .`, and writes its results into it.

1. `run1.py`, `lift2.py`: part A (multipliers of the identity that excludes order 3), arithmetic modulo a large prime and rational reconstruction.
2. `quot.py`, `sel.py`, `star.py`, `dual2.py`, `shrink.py`, `exactdual.py`, `mult.py`: part B (exact optimum for order-2 states).
3. `all0.py`, `allsdp2.py`, `greedy2.py`, `alldual.py . 2e-7`: part C (bound for all states).
4. `mkcert.py . certificate.json`: collects the three parts.

`run1.py` writes only a log and a pickle, and it is the first exploration of part A.
