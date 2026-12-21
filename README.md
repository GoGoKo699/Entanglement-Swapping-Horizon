# Entanglement swapping horizon

**How far can a chain of noisy qubit pairs carry entanglement if the stations may keep even an extremely rare measurement outcome?**

Two sources can have identical spectra and the same concurrence, yet give different answers. Consider two rank-three states with eigenvalues $`(6,1,1,0)/8`$ and concurrence $`1/2`$.

| Repeated link | Two links | Three links | Long chains |
|---|---:|---:|---|
| A, entangled kernel vector | 3/16 | 0 | Every branch is separable from three links on |
| B, product kernel vector | 2/5 | $`(2/\sqrt{10})^3`$ | Entangled branches exist at every finite length |

The numbers are **suprema of conditional concurrence**. A reaches its optimum. B can get arbitrarily close, at a cost in success probability. The [two density matrices and a working measurement](science/examples.md) show the difference explicitly.

## An exact test for any finite chain

Supply one independent, known two-qubit state per link. Each station can act jointly on its own qubits, communicate classically and select outcomes. The endpoints can filter their qubits. No other shared entanglement is available.

A separable link immediately rules out entanglement. For each entangled link $`j`$, compute the four decreasing square roots $`\mu_{j,a}`$ of the eigenvalues of its state times its [spin flip](science/normalization.md). Set $`S_j=\sum_a\mu_{j,a}`$. The three numbers

```math
d_{ji}=2\,\frac{\mu_{j,1}+\mu_{j,i+1}}{S_j}-1,
\qquad i=1,2,3
```

measure how much of each Pauli direction survives in the optimal Bell form. Multiply along the chain, keeping the strongest directions together. The optimum is

```math
\begin{aligned}
q_i&=\prod_{j=1}^L d_{ji},\\
C_*&=\tfrac12\max\{0,q_1+q_2+q_3-1\}.
\end{aligned}
```

**Some positive-probability outcome is entangled exactly when the three products sum to more than one.** The [proof](science/converse.md) bounds what any intervening filter can do to lengths, areas and volumes. [Aligned Bell measurements](science/attainment.md) give the matching construction.

## What does a good outcome cost?

For a fixed chain with $`C_*\gt0`$, the optimum is attained precisely when each link has as many positive spin-flip roots as its rank. Otherwise the best success probability within $`\epsilon`$ of the optimum is of order $`\epsilon^b`$. To find $`b`$, count maximal consecutive runs with $`d_{j1}=1`$ that include a link failing the rank test.

[Reordering three links](science/examples.md) can leave the optimum unchanged at 0.22 while changing the success probability from linear to quadratic in the allowed deficit. The [probability proof](science/probability.md) explains when adjacent links can share a filtering cost. The [mean bound](science/attainment.md) counts failures. Survival alone gives no guarantee of a useful transmission rate.

## Reading and reproduction

- [Scientific guide](science/README.md) · [Operational assumptions and theorem](science/model.md) · [Relation to earlier work](references/RELATED_WORK.md)
- [Learning bridge](learning/README.md) · [30 milestones](learning/MILESTONES.md) · [Retrieval guide](llms.txt)
- [Reproducible checks](verification/README.md) · [Bibliography](references/references.bib)

With Python 3 and NumPy, run `python verification/check.py` from the repository root. The checks contract actual measurement outcomes and compare them with the formulas.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
