# Why postselection cannot beat axis alignment

A filter may strongly favor one outcome, so a bound for ordinary Bell swaps alone would leave open the possibility that an unlikely record transmits more entanglement. We bound each refined record separately. The key is to follow the lengths, areas and volumes of spatial directions even when filtering tilts them into the time coordinate.

## The two branch inequalities

Use the [model and branch reduction](model.md). A separable link cuts the chain, so assume every link is entangled. Define

```math
\begin{aligned}
M&=\prod_{j=1}^L S_j,\qquad
q_i=\prod_{j=1}^L d_{ji},\\
C_*&=\tfrac12[q_1+q_2+q_3-1]_+ .
\end{aligned}
```

Here the $`S_j`$ and $`d_{ji}`$ come from [single-link normalization](normalization.md). Singular local matrices give separable outputs. Otherwise remove their scalar factors as in the model. Let $`W`$ be the Choi operator of the resulting composition with determinant-one filters, $`T=\mathrm{Tr}\,W`$, and $`wW`$ the actual unnormalized output. We will prove

```math
T\ge M,\qquad \mathcal C(W)\le M C_* .
```

Here $`\mathcal C`$ is homogeneous concurrence. In particular the probability is $`wT`$, the probability times the conditional concurrence is at most $`w M C_*`$, and

```math
C(W/T)\le \frac{M}{T} C_*\le C_* .
```

A record that forgets some local outcomes gives a probability-weighted mixture of refined states. Convexity of concurrence preserves this bound. Integrals of refined states obey the same argument.

## Trace along a chain

Let $`\mathcal E`$ denote one link map with Choi state $`\rho`$ in the convention of the model. For every positive definite qubit input $`H`$,

```math
\sqrt{\det\mathcal E(H)}
\ge S(\rho)\sqrt{\det H}.
```

Indeed, put $`h=H/\sqrt{\det H}`$ and precompose by the filter with matrix $`\sqrt h`$. This takes the identity to $`h`$. The output $`Q=\mathcal E(h)`$ is positive definite since an entangled state's output marginal has full rank and $`h`$ dominates a positive multiple of the identity. Postcompose by the matrix $`(\det Q)^{1/4}Q^{-1/2}`$. Both filters have determinant one. The new map sends the identity to $`\sqrt{\det Q}\,I`$, so its Choi trace equals $`\sqrt{\det Q}`$. The trace infimum for the link is $`S(\rho)`$, proving the inequality. **Equality for even one such input requires a finite Bell normalization** by the minimizer criterion.

Apply this inequality starting at the identity, noting that every determinant-one filter between or outside the links preserves determinants. The final output on the identity has square root of determinant at least $`M`$. Its half trace is $`T`$ and dominates this quantity by the arithmetic–geometric mean inequality. Thus $`T\ge M`$, and equality forces each link to achieve its own trace minimum at finite filters. This reasoning covers singular link states as well.

## A geometric bound on one step

We first prove the concurrence inequality for full-rank links. In the Pauli coordinates of [single-link normalization](normalization.md), the branch transfer matrix after division by $`M`$ is a product of Lorentz transformations and the blocks

```math
\begin{aligned}
P_j&=\mathrm{diag}(1,D_j),\\
D_j&=\mathrm{diag}(d_{j1},d_{j2},d_{j3}).
\end{aligned}
```

Each Lorentz transformation preserves the quadratic form $`t^2-\|x\|^2`$. Each block preserves the future and past cones since its spatial part is a contraction. On a spacelike subspace the negative of this form is a positive definite metric, so it determines lengths and volumes there.

Suppose a $`k`$-dimensional subspace ends spacelike and still has dimension $`k`$ after the product. Every intermediate image must be spacelike of that dimension. A dimension loss cannot be reversed. A nonzero vector of nonnegative Lorentz square stays in the union of the two cones and cannot end as a nonzero spacelike vector.

Consider a single step $`P_j`$ on such a plane, and abbreviate $`D=D_j`$. Spatial projection is injective on the input plane, so the plane has the form $`(a\cdot x,x)`$ for $`x`$ in a Euclidean $`k`$-plane $`E`$, with $`a\in E`$ and $`\|a\|\lt1`$. The squared length ratio obeys

```math
\frac{\|Dx\|^2-|a\cdot x|^2}{\|x\|^2-|a\cdot x|^2}
\le \frac{\|Dx\|^2}{\|x\|^2}.
```

This follows by cross multiplication since $`\|Dx\|\le\|x\|`$. The left ratio uses the spacelike metrics at the two ends of the step.

For $`1\le i\le k`$, restrict $`x`$ to the intersection of $`E`$ with the orthogonal complement of the first $`i-1`$ right singular directions of $`D`$. This leaves at least $`k-i+1`$ dimensions and makes the right ratio at most $`d_{ji}^2`$. By the singular-value min–max principle the $`i`$th largest singular value on the input plane, with the induced metrics, is at most $`d_{ji}`$. Hence the $`k`$-volume ratio is at most $`\prod_{i=1}^k d_{ji}`$. Lorentz transformations have volume ratio one between the corresponding spacelike planes.

## From volumes to concurrence

The composite Choi operator $`W`$ is full rank in this part of the proof. The first link gives a positive definite Choi operator after any invertible input filter. Each later map acts on the second factor and maps the identity to a positive definite matrix, so it preserves positive definiteness of the joint operator by comparison with a positive multiple of the identity.

By the trace-minimizing filters for $`W/M`$ and local rotations, the product above can thus be brought to

```math
\mathrm{diag}(s_0,t_1,t_2,t_3),\qquad
|t_1|\ge |t_2|\ge |t_3| .
```

These extra transformations preserve spacelike volumes. They are also allowed in the trace argument, giving $`s_0\ge1`$. In the channel convention the four unnormalized Bell weights are

```math
\frac{s_0+\sum_i \epsilon_i t_i}{4},
\qquad \epsilon_i\in\{-1,1\},\quad
\prod_i \epsilon_i=1 .
```

The greatest weight is at most $`(s_0+\sum_i |t_i|)/4`$. Since concurrence is invariant in this determinant gauge,

```math
\mathcal C(W/M)\le
\tfrac12\left[\sum_i |t_i|-s_0\right]_+ .
```

Take the plane of the first $`k`$ spatial coordinate axes of the diagonalized product. Its final volume ratio is the product of the first $`k`$ absolute spatial entries. If that product is positive the plane ends spacelike and we may multiply all the one-step bounds. A zero product already satisfies the inequality. We obtain, for $`k=1,2,3`$,

```math
\prod_{i=1}^k |t_i|\le \prod_{i=1}^k q_i .
```

To pass from products to a sum, fix $`u\gt0`$. The product $`\prod_i\max(1,|t_i|/u)`$ is the maximum of the products of the first $`k`$ entries divided by $`u^k`$ over $`0\le k\le3`$, including the empty product. It is bounded by the same expression for $`q_i`$. Take logarithms and integrate over positive $`u`$. For every $`b\ge0`$,

```math
\int_0^\infty \log\max(1,b/u)\,du=b .
```

Thus $`\sum_i |t_i|\le\sum_i q_i`$. Inserting this and $`s_0\ge1`$ in the Bell bound proves $`\mathcal C(W)\le M C_*`$.

## Boundary states and sharpness

Fix the finite record, including all its matrices. Replace each singular link by its full-rank white-noise regularization and let the added fraction tend to zero. Each link remains entangled for sufficiently small fractions by continuity. The composite operator depends multilinearly on the links. The roots and homogeneous concurrence are continuous, and every limiting $`S_j`$ is positive. The same unnormalized inequality therefore holds in the limit. This step needs no lower bound on the probabilities of different records.

On Bell-normalized links, align the Pauli axes in decreasing order and take the Bell outcome corresponding to the identity between adjacent maps. The transfer matrix after division by $`M`$ is then $`\mathrm{diag}(1,q_1,q_2,q_3)`$. The largest Bell weight is exactly $`(1+\sum_i q_i)/4`$, so the conditional bound is sharp. Approximating each Bell form at fixed $`L`$ gives the same supremum. The [attainment and probability analysis](attainment.md) explains how to implement these choices and when approaching the optimum costs vanishing success probability.
