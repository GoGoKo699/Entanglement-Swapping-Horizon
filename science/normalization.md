# Turning a link into three contractions

A local filter can improve a conditional state by making the successful outcome rare. To keep track of that trade, first remove the scalar from each invertible filter. The spin flip then gives a lower bound on the trace left by the filters. The bound determines both the best Bell form and whether finite filters can produce it.

We use [the chain model](model.md) and temporarily omit the link index. We use Wootters' concurrence, the local filtering theory of Verstraete, Dehaene and De Moor, and the finite normalization criterion of Cen and coauthors. See the [source comparison](../references/RELATED_WORK.md). We give the details needed when a link has zero eigenvalues.

## Spin flip and the trace bound

For a positive two-qubit operator $`X`$, possibly subnormalized, write

```math
J=Y\otimes Y,\qquad \widetilde X=J\overline X J.
```

Here $`Y`$ is Pauli Y and conjugation uses the computational basis. Let $`\mu_1\ge\cdots\ge\mu_4`$ be the singular values of $`\sqrt X\sqrt{\widetilde X}`$. Their squares are the eigenvalues of $`X\widetilde X`$, by exchanging the factors of a product to obtain $`\sqrt X\widetilde X\sqrt X`$. Set

```math
S(X)=\sum_a\mu_a,\qquad
\mathcal C(X)=[2\mu_1-S(X)]_+ .
```

The positive part clips negative values to zero. The homogeneous concurrence $`\mathcal C(X)`$ equals the trace times the concurrence of the normalized state, with value zero at the zero operator. Both functions are continuous, including at a change of rank. Hölder's inequality for Schatten norms gives

```math
\begin{aligned}
S(X)&=\|\sqrt X\sqrt{\widetilde X}\|_1\\
&\le \|\sqrt X\|_2\|\sqrt{\widetilde X}\|_2
=\mathrm{Tr}\,X .
\end{aligned}
```

For $`K=F\otimes G`$ with both local determinants one, $`Y\overline F Y=(F^\dagger)^{-1}`$, and likewise for $`G`$. Thus for $`X'=KXK^\dagger`$,

```math
X'\widetilde {X'}=K X\widetilde X K^{-1}.
```

All four roots are invariant. A general invertible pair of filters scales them by $`|\det F\det G|`$, as follows by removing a square root of each determinant. Continuity extends this scaling rule to singular filters.

## Trace minimization

For a state $`\rho`$ let $`S=S(\rho)`$. Then

```math
\inf_{\det F=\det G=1}
\mathrm{Tr}(K\rho K^\dagger)=S .
```

If the minimum is reached, the filtered state has scalar marginals. Conversely any filtered state with scalar marginals reaches the minimum. We call an invertible pair that achieves this a **finite Bell normalization**. Overall scalars can always be removed when testing this property.

**Full rank.** If $`\rho\ge b I`$ with $`b\gt 0`$, the objective is at least $`b\|F\|_2^2\|G\|_2^2`$. Each squared Hilbert–Schmidt norm is at least two by the determinant constraint. Hence trace sublevel sets are compact and a minimizer exists. At any minimizer, vary the first filter by left multiplication with $`e^{tH}`$ for traceless Hermitian $`H`$. The zero derivative says that the first marginal is orthogonal to every such $`H`$, and therefore scalar. The same argument works on the second side.

With scalar marginals, local unitaries diagonalize the real Pauli correlation matrix by two proper rotations, allowing signs in the diagonal. The joint eigenvectors of $`X_{\mathrm P}\otimes X_{\mathrm P}`$, $`Y\otimes Y`$ and $`Z\otimes Z`$ are the Bell vectors, where $`X_{\mathrm P}`$ denotes Pauli X. Each Bell projector is invariant under the spin flip. The diagonal entries of this unnormalized Bell mixture are therefore its spin-flip roots, so its trace is exactly $`S`$. This proves the lower bound is sharp at full rank. The same stationarity argument applies to any finite minimizer at lower rank.

**Singular states.** For $`0\lt t\lt1`$ put $`\rho_t=(1-t)\rho+tI/4`$. Choose minimizing determinant-one filters $`K_t`$ for $`\rho_t`$, including the local rotations to a fixed Bell basis in decreasing weight order. Any permutation of the four Bell projectors is possible. A Pauli on one side can move any selected Bell vector to the first position, and conjugating the Pauli axes by a common rotation with the conjugate unitary on the other side permutes the remaining three up to phases. Let $`B_t=K_t\rho_t K_t^\dagger`$. The difference

```math
R_t=B_t-(1-t)K_t\rho K_t^\dagger
```

is positive and satisfies

```math
\|R_t\|_1\le S(\rho_t)-(1-t)S\longrightarrow0.
```

The inequality uses the trace lower bound on the original link. Since the entries of $`B_t`$ converge to the original roots, $`K_t\rho K_t^\dagger`$ tends in trace norm to the Bell mixture with these weights. This proves the infimum formula even when the minimizing filters diverge. When $`S\gt0`$, the normalized mixture has weights $`p_a=\mu_a/S`$. Only the filters act on the physical link. The auxiliary white noise is used to choose them.

## When finite filters suffice

An **entangled** link admits a finite Bell normalization if and only if

```math
\#\{a:\mu_a\gt0\}=\mathrm{rank}\,\rho .
```

Necessity follows from rank preservation under invertible filters and the entries of the Bell form. To see sufficiency, first observe that the number on the left of the rank equality is the rank of the symmetric bilinear form $`u^T Jv`$ restricted to the support of the state. Indeed, with the orthonormal support eigenvectors as columns of $`U`$ and their positive eigenvalues in $`P`$, the product of the two square roots factors as

```math
U\sqrt P\,(U^\dagger J\overline U)\sqrt P\,U^T J .
```

The outer factors have full column and row rank, respectively. The middle bracket is the conjugate of $`U^TJ U`$. For a vector reshaped to a two-by-two amplitude matrix, its self-pairing is minus twice the determinant. It vanishes precisely on nonzero product vectors and the zero vector.

- **Rank four.** The full-rank proof applies.
- **Rank three.** Let $`v`$ span the kernel. The vectors in the support pairing to zero with the whole support form its intersection with the line spanned by $`J\overline v`$. Indeed, for such a vector $`u`$, the vector $`J\overline u`$ is orthogonal to the support. This intersection is nonzero exactly when $`v^T Jv=0`$. Hence the rank equality holds exactly for an entangled kernel vector. In that case the expectation of $`\rho`$ has a strictly positive minimum $`b`$ over unit product vectors by compactness. Diagonalize $`F^\dagger F`$ and $`G^\dagger G`$ separately and sum the product expectations. This gives the same coercive lower bound as in the full-rank proof.
- **Rank two.** A nonsingular restricted form has two distinct null lines over the complex numbers, by factoring the nondegenerate binary quadratic. Their product vectors span the support. Their two first factors are independent, as are their two second factors, since a shared factor would make every vector in the support a product. Invertible local maps take the two lines to the span of $`|00\rangle`$ and the span of $`|11\rangle`$, respectively. Both diagonal populations are positive. A diagonal filter on one side equalizes them, giving scalar marginals.
- **Rank one.** An entangled pure state has two positive Schmidt coefficients. An invertible diagonal filter in a Schmidt basis balances them.

## From Bell weights to a transfer matrix

Choose the Bell vectors as the images of $`|\Phi^+\rangle`$ under the second-qubit Paulis in order $`I,X_{\mathrm P},Y,Z`$. The normalized Bell form is the Choi state of the channel applying those Paulis with probabilities $`p_a`$. A given Pauli axis commutes with the identity and itself, and anticommutes with the other two axes. Its contraction is therefore

```math
d_i=2(p_1+p_{i+1})-1,\qquad i=1,2,3.
```

Entanglement implies $`2\mu_1\gt S`$, so $`1\ge d_1\ge d_2\ge d_3\gt0`$. The sign convention here is for the channel. Its Choi state has an extra minus sign in the Y correlation because $`Y^T=-Y`$.

Write a Hermitian qubit matrix as $`H=x_0I+x\cdot\sigma`$, with $`\sigma`$ the Pauli triple. Its determinant is $`x_0^2-\|x\|^2`$. Positive matrices lie in the future cone $`x_0\ge\|x\|`$. An invertible filter of determinant one acts by $`H\mapsto FHF^\dagger`$ and preserves the determinant, its associated Lorentz bilinear form and the future cone. Local filtering on the first Choi factor corresponds to precomposition by the transposed filter, which still has determinant one. For the second factor it is postcomposition by the filter itself.

Thus a finitely normalized entangled link has transfer matrix $`S\,\mathrm{diag}(1,d_1,d_2,d_3)`$ between two Lorentz transformations. The [chain converse](converse.md) controls how those transformations can tilt the three spatial directions as the number of links grows.
