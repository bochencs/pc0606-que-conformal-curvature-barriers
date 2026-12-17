# Moving Conformal Curvature Barriers and Quantitative Non-Concentration on Negatively Curved Surfaces (`PC-606`)

## Summary

This repository contains a self-contained mathematical proof and symbolic verification script addressing `PC-606` (*Quantum unique ergodicity in negative curvature*) via a quantitative non-concentration theorem for exact Laplace–Beltrami eigenfunctions on closed smooth orientable surfaces of strictly negative curvature.

Given any smooth reference metric $g_0$ on a closed connected orientable surface $M$ with curvature bounds $-b^2 \le K_{g_0} \le -a^2 < 0$, any compact flow-invariant subset $E \subset S^*_{g_0} M$ of topological entropy $h < a/2$ (allowing $E = \emptyset$ with $h = 0$), and any exponent $0 < \beta < 1/2 - h/a$:

- For every sufficiently small $r > 0$, there exists a smooth strictly negatively curved conformal metric $g_r = e^{2 f_r} g_0$ with $\|f_r\|_{C^1} \to 0$ as $r \to 0$ such that every sequence of $L^2$-normalized Laplace–Beltrami eigenfunctions $-\Delta_{g_r} u = \lambda u$ (and hence the base projection $\pi_* \mu$ of every semiclassical defect measure $\mu$ of $g_r$) satisfies
  $$\limsup_{\lambda \to \infty} \sup_{-\Delta_{g_r} u = \lambda u,\ \|u\|_2 = 1} \int_{d_{g_r}(x, F(g_r)) \le r} |u|^2 \, dV_{g_r} \le 4 b \, r^\beta,$$
  where $F(g_r) = S(g_r) \cup \pi E(g_r)$ contains **all** complete simple geodesics of $g_r$ simultaneously together with the ideal-endpoint continuation of $E$.
- The proof establishes the exact invariant-measure Riccati identity
  $$\int U \, d\mu - \int \sqrt{-K_g} \, d\mu = \frac{1}{2} \int \frac{(U - \sqrt{-K_g})^2}{U} \, d\mu \ge 0$$
  (combined with Rivière's entropy theorem, arXiv:0911.1840 Theorem 1.1 and eq. (3), and Manning's volume-entropy identity, Ann. Math. 110 (1979)), Birman–Series normal-arc polynomial counting (Topology 24 (1985)), uniform geodesic tracking via upper-curvature Jacobi barriers without a uniform lower curvature bound, local-packing $C^1$ Green-kernel Poisson control, and a Brouwer fixed-point closure for the moving-target barrier equation.
- Section 5 establishes a sharp scale obstruction showing that $\beta = 1/2$ is the natural endpoint for $C^1$-convergent conformal curvature barriers.

## Scope and Honest Limitations

- This is a partial result on `PC-606`; general Quantum Unique Ergodicity for a fixed negatively curved metric remains open.
- The conformal metric $g_r$ depends on the target tube radius $r$ (the metric is fixed first and then the eigenvalue limit $\lambda \to \infty$ is taken). No uniform frequency threshold, fixed-metric shrinking-tube decay, or improvement of the universal entropy constant on a fixed hyperbolic metric is claimed.

## Files

- `PROOF.md`: Complete mathematical proof (Sections 1–5).
- `verify_pc0606.py`: Standalone SymPy verification script checking the exact scalar identities, Jacobi barrier, tracking radius, Poisson exponents, conformal curvature sign, tube-mass slack, and rational parameter instances (9/9 checks).
- `AI_TRAJECTORY.md`: Concise research workflow and verification summary.
- `LICENSE`: Apache-2.0 license.
- `SHA256SUMS.txt`: SHA-256 checksums of repository files.

## Reproduction

```bash
python3 verify_pc0606.py
shasum -a 256 -c SHA256SUMS.txt
```
