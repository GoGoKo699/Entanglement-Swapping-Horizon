# The probability cost of approaching the optimum

Two links that need increasingly strong filters can sometimes share the same pair of filters. The intervening links matter. If one of them contracts **every** Pauli direction in its Bell form, the two costs multiply.

## The success law

Fix the [chain and operations](model.md) with $`C_*\gt0`$. Write $`P(\epsilon)`$ for the supremum of the probability of a success event whose conditional concurrence is at least $`C_*-\epsilon`$. The result also holds if the parties retain a classical record and use the conditional mean of the recorded concurrences.

Mark every link that lacks a [finite Bell normalization](normalization.md). Equivalently, its rank exceeds its number of positive spin-flip roots. Split the chain at every link with $`d_{j1}\lt1`$. Let $`b`$ count the maximal consecutive runs of $`d_{j1}=1`$ that contain at least one mark. Every mark lies in such a run, as proved below.

**Theorem.** For fixed states and fixed finite length $`L`$,

```math
P(\epsilon)=\Theta(\epsilon^b)
\qquad (\epsilon\downarrow0).
```

The constants may depend on the entire chain. With no marks, the [attainment result](attainment.md) gives a positive probability at zero deficit. With marks, the theorem gives the exponent of the vanishing probability. It makes no uniform claim as the chain grows.

For example, two consecutive marked links cost one power of $`\epsilon`$. Inserting a finitely normalized dephasing link with $`d_{j1}=1`$ leaves that power unchanged. Inserting a link with $`d_{j1}\lt1`$ raises it to two, provided the resulting $`C_*`$ stays positive.

## A useful form for a marked link

Suppress the link index. A marked link has a product vector in its kernel. In rank three this follows from the [rank test](normalization.md). In rank two the kernel contains a projective line, and the determinant of the reshaped amplitude matrix is a binary quadratic on that line. It has a nontrivial root over the complex numbers, including the case when it vanishes identically. Entangled links of ranks one and four are never marked.

Use local rotations to make this kernel vector $`|10\rangle`$. In the order $`|00\rangle,|11\rangle,|01\rangle`$ the remaining block is

```math
\begin{pmatrix}A&v\\v^\dagger&h_0\end{pmatrix}.
```

Positivity gives $`v\in\mathrm{ran}\,A`$ by testing vectors in the kernel of $`A`$. Choose $`u`$ with $`Au=v`$. A determinant-one shear adds $`-u^\dagger`$ times the first two rows to the last row, and the adjoint operation on columns. This is a local filter. On the first qubit add a multiple of $`|0\rangle`$ to $`|1\rangle`$, and on the second add a multiple of $`|1\rangle`$ to $`|0\rangle`$. On the three listed basis vectors these implement the two independent additions into $`|01\rangle`$. The block becomes $`A\oplus h`$ with $`h\ge0`$.

Entanglement forces the off-diagonal element of $`A`$ to be nonzero, since a diagonal state is separable. Both diagonal elements are then positive. A determinant-one diagonal filter balances them and a phase makes the coherence positive. Renaming the last weight after this step, the transformed Choi operator is

```math
R_0=
\begin{pmatrix}
a&0&0&z\\
0&h&0&0\\
0&0&0&0\\
z&0&0&a
\end{pmatrix},
\qquad 0\lt z\le a .
```

Here the basis is back in computational order. Necessarily $`h\gt0`$, since otherwise the marginals would already be scalar. The roots are $`a+z,a-z,0,0`$ by direct multiplication with the spin flip. Thus $`S=2a`$ and the contractions are $`1,z/a,z/a`$. The term on $`|01\rangle`$ is the only difference from the limiting Bell form with its preserved axis along Z.

For a positive definite input $`H`$, the map $`\mathcal R`$ with this Choi operator satisfies

```math
\begin{aligned}
\det\mathcal R(H)
&=S^2\det H+4ah\,H_{00}^2\\
&\quad+4(a^2-z^2)|H_{01}|^2 .
\end{aligned}
```

Indeed, its output has diagonal entries $`2aH_{00}`$ and $`2hH_{00}+2aH_{11}`$, and upper off-diagonal entry $`2zH_{01}`$.

## Why every counted run costs a power

Consider a refined outcome with concurrence at least $`C_*-\epsilon`$, with $`0\lt\epsilon\lt C_*/2`$. Its filters are invertible. Remove their scalar factors. The [branch inequalities](converse.md) give

```math
M\le T\le M\frac{C_*}{C_*-\epsilon}.
```

Starting at $`I`$, propagate the positive definite matrix $`H`$ through the determinant-one filters and link maps. The expansion factor of link $`j`$ is

```math
r_j=\frac{\sqrt{\det\mathcal E_j(H)}}
{S_j\sqrt{\det H}} .
```

Each $`r_j\ge1`$ and their product is at most $`T/M`$. Thus every $`r_j=1+O(\epsilon)`$ uniformly over these outcomes.

Track the size of the imbalance by

```math
R(H)=\frac{\|H\|_{\mathrm{op}}}{\sqrt{\det H}}\ge1.
```

It starts at one and ends bounded by $`2T/M`$. The following observations locate the large values along the path.

- A determinant-one filter $`G`$ changes the imbalance by a ratio between $`\|G\|_{\mathrm{op}}^{-2}`$ and $`\|G\|_{\mathrm{op}}^2`$. Use the operator norm inequality in both directions and $`\|G^{-1}\|_{\mathrm{op}}=\|G\|_{\mathrm{op}}`$.
- Across each link the ratio stays between two positive constants. Indeed, $`\mathcal E_j^*(I)`$ is positive definite because the first marginal of an entangled link is full rank. The output trace is therefore comparable to the input trace, and the square root of the determinant scales by $`S_j r_j`$. The operator norm of a positive two-by-two matrix lies between its half trace and its trace.
- At a link with $`d_{j1}\lt1`$ the input imbalance is bounded. In its finite Bell form the determinant ratio obeys

```math
r_j^2\ge1+(1-d_{j1}^2)
\frac{\|x\|^2}{\det H}
```

for $`H=x_0 I+x\cdot\sigma`$ in that form, by the Pauli contraction formula. Hence $`\|x\|/\sqrt{\det H}`$ and the imbalance are bounded. Passing between the original link and this form changes the input by a fixed determinant-one filter, changing the imbalance by at most a fixed factor and preserving the determinant ratio.

At a marked link, use the fixed filters giving the matrix above, and rescale its input to $`\det H=1`$. The determinant identity and $`r_j^2-1=O(\epsilon)`$ imply $`H_{00}=O(\sqrt\epsilon)`$. Since $`H_{00}H_{11}\ge1`$, the imbalance is at least a constant times $`\epsilon^{-1/2}`$. The same holds at the original link by the fixed-filter bound.

Choose one such large value per counted run. Before the first and after the last there are bounded values, as there are between consecutive runs. Thus the sum of absolute changes of $`\log R(H)`$ along the path is at least $`b\log(1/\epsilon)-O(1)`$. The links contribute only a bounded amount. The local determinant-one matrices $`G`$ of the actual record must satisfy

```math
\prod_G\|G\|_{\mathrm{op}}^2
\ge c\,\epsilon^{-b}
```

for a chain-dependent $`c\gt0`$.

For the product effect $`E`$ of the refined record, [the branch weights](model.md) give

```math
\frac{\mathrm{Tr}\,E}{4^L}
=w\prod_G\frac{\mathrm{Tr}(G^\dagger G)}2 .
```

This identity follows by factoring the squared Hilbert–Schmidt norm of each physical matrix into its absolute determinant and the squared norm of its determinant-one representative. Each interior station contributes the additional factor of one half already included in $`w`$. Since every squared Hilbert–Schmidt norm dominates the squared operator norm, we obtain

```math
wT\le K\epsilon^b\,\frac{\mathrm{Tr}\,E}{4^L}.
```

Here $`K`$ absorbs the fixed number of factors and the bound on $`T`$. Summing or integrating gives the desired upper bound because the effects sum to at most the identity.

For a coarse success event with the required concurrence, convexity implies that the conditional mean deficit of its refined outcomes is at most $`\epsilon`$. This also holds with retained classical labels. At least half the successful probability therefore has refined deficit at most $`2\epsilon`$. Taking the tolerance below one quarter of the optimum and applying the bound at twice the tolerance proves the same exponent for the whole event.

## One pair of large filters per run suffices

Choose fixed determinant-one filters on all links. At each marked link use the form above. Elsewhere use the finite Bell form. Align the largest contraction along Z throughout the chain and the remaining two along X and Y in descending order. At every link with $`d_{j1}=1`$ the Bell part is supported on $`|00\rangle,|11\rangle`$, since only the identity and Z Pauli weights can be positive.

On every link of a counted run apply the additional matrices $`D_t`$ on the first qubit and $`D_t^{-1}`$ on the second, where

```math
D_t=\mathrm{diag}(t^{1/4},t^{-1/4}),
\qquad 0\lt t\lt1.
```

This leaves both vectors of the Bell support unchanged. It multiplies the unwanted weight $`h`$ by $`t`$. Use the identity Bell contraction at the joins. In the composed map the extra matrices on adjacent links inside a run cancel because $`D_t^T D_t^{-1}=I`$.

**Combine the filters at each station before scaling them to physical operations.** At an interior station implement the resulting single matrix by its corresponding bra, scaled to have norm one. At an endpoint divide by its operator norm. Every combined determinant-one matrix has bounded norm except possibly at the two ends of each counted run, where the norm is $`O(t^{-1/4})`$. A boundary thus contributes at least a constant times $`t^{1/2}`$ to $`w`$ by the determinant weight formula. All other factors are bounded below by positive constants. Since $`T\ge M`$, this record succeeds with probability $`\Omega(t^b)`$.

The unweighted Choi operator is a polynomial in $`t`$ by multilinearity in the transformed links. At zero it is the aligned Bell output of trace $`M\gt0`$. Its normalized overlap $`F`$ with $`|\Phi^+\rangle`$ therefore differs from $`(1+C_*)/2`$ by $`O(t)`$. For any two-qubit state $`C\ge2F-1`$. For pure states this follows from the maximal Bell overlap given by the two Schmidt coefficients, and averaging the inequality over a concurrence-minimizing ensemble proves the mixed case. This witness controls the deficit even when the limiting state has zero eigenvalues.

Taking $`t`$ equal to a sufficiently small constant times $`\epsilon`$ proves the lower bound. The same record works whether the parties report a single success flag or keep all local labels.
