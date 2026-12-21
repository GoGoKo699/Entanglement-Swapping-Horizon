# What can the stations achieve?

## Filter first and align the axes

Suppose each link is entangled. On each pair, use the [local filters](normalization.md) that give the Bell form, or a finite approximation to it. For instance one may find the trace minimizers for a small full-rank perturbation and apply the resulting filters to the actual pair. Scale each local matrix by its largest singular value to make a valid success Kraus operator. Choose local rotations on each half so that the three contractions occur in the same decreasing order on every link. A station has independent control over the bases on its two qubits.

For exact Bell forms, the normalized links are independent Bell mixtures. One can imagine first drawing the Pauli label of each mixture. Conditional on those labels, Bell measurements at all interior stations teleport through the chain. The station outcomes are uniform, with probability $`4^{1-L}`$ per record, because each new measurement joins two maximally entangled pairs. A final Pauli correction removes the known outcome labels. The unknown Pauli labels multiply up to phases, and therefore the three Pauli eigenvalues multiply componentwise.

The corrected state has Bell weights

```math
\tfrac14(1\pm q_1\pm q_2\pm q_3)
```

with an even number of minus signs. Its largest weight is the all-plus choice. Its concurrence is $`C_*`$. Every Bell outcome works once the link filters succeed. For an already Bell-diagonal chain this procedure succeeds deterministically up to basis changes.

For approximate forms, keep just the $`\Phi^+`$ outcome at each station. Conditioned on link-filter success the probability of that record tends to $`4^{1-L}\gt0`$. Its normalized output converges to the desired Bell state mixture by continuity. The probability of the preceding filters may tend to zero. At any fixed positive $`C_*`$, choosing a sufficiently accurate finite approximation gives an entangled outcome with strictly positive probability.

## Exactly when is the optimum attained?

If $`C_*=0`$, every branch has zero concurrence. For $`C_*\gt0`$, a refined record attaining it requires $`T=M`$ by the [branch bound](converse.md). The determinant growth at every single link must then be minimal. Thus each link admits finite Bell normalization. The same necessity holds after coarse graining because a mixture attains the bound only if almost every component of positive weight does. Conversely, when all the normalizations are finite, the construction above reaches the bound. The [rank test](normalization.md) decides this directly from the input matrices.

For a fixed chain, even grouping many rare outcomes cannot keep a positive success probability in the unattained limit. The [probability law](probability.md) quantifies this statement and shows how to combine filters at a shared station to improve the success exponent.

## A bound that counts every attempt

Let $`p_s`$ be the probability of record $`s`$ and $`C_s`$ the associated concurrence, assigning zero to discarded outcomes. With entangled links,

```math
\sum_s p_s C_s \le M C_*
\le \prod_{j=1}^L C(\rho_j).
```

If a link is separable, the mean vanishes. For the first inequality, refine the records and use the [weight convention](model.md). For a two-by-two matrix $`F`$, the arithmetic–geometric mean inequality on its squared singular values gives

```math
|\det F|\le\tfrac12\mathrm{Tr}(F^\dagger F).
```

For an internal ket this bounds $`|\det V_j|/2`$ by $`\langle v_j|v_j\rangle/4`$. Applying it at every station gives $`w_s\le\mathrm{Tr}(E_s)/4^L`$. Here $`4^L`$ is the input Hilbert space dimension. The effects sum to at most the identity, so the weights sum to at most one. The inequality $`p_s C_s\le w_s M C_*`$ now proves the first bound, including singular matrices. Convexity handles any record that is forgotten.

To compare with the [Gour–Sanders product bound](../references/RELATED_WORK.md), let $`c_j=C(\rho_j)/S_j`$. Each triple sums to $`1+2c_j`$, and every entry is at least $`c_j`$. Hence it is a convex combination of permutations of $`(1,c_j,c_j)`$. Indeed for $`c_j\lt1`$ the weight for placing one in position $`i`$ is $`(d_{ji}-c_j)/(1-c_j)`$. The case $`c_j=1`$ is immediate.

Expand the sum of products multilinearly. For any assignment of the permutations, let $`x_i`$ be the product of the $`c_j`$ whose one was assigned to coordinate $`i`$. The sum for this assignment is $`x_{1}x_{2}+x_{2}x_{3}+x_{3}x_{1}`$. Since each $`x_i`$ lies in the unit interval,

```math
\begin{aligned}
1+2x_{1}x_{2}x_{3}-\sum_{i\lt k}x_i x_k
&=(1-x_{1})(1-x_{2})\\
&\quad+x_{1}(1-x_{2})(1-x_{3})\\
&\quad+x_{2}(1-x_{1})(1-x_{3}).
\end{aligned}
```

All terms on the right are nonnegative, and $`x_{1}x_{2}x_{3}=\prod_j c_j`$. Averaging proves the second inequality. The improvement is strict for [three copies of A](examples.md), where the older bound is $`1/8`$ and the actual mean is zero.

This argument also bounds the probability of an event with conditional concurrence at least $`c\gt0`$ by $`M C_*/c`$. The bound can be loose. Determining the entire probability versus concurrence tradeoff for arbitrary mixed links remains open here.
