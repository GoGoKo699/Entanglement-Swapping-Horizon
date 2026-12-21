# What counts as successful swapping?

## One pair per link

There are $`L+1`$ stations on a line, numbered from zero to $`L`$, with $`L\ge1`$. Link $`j`$ is a known two-qubit density matrix $`\rho_j`$, shared in left-to-right order by stations $`j-1`$ and $`j`$. The joint input is their tensor product. An interior station holds both qubits that meet there. No station has access to a purification of its noise.

Allow finite-round local operations and classical communication (LOCC), including joint instruments within a station, initially local ancillas, adaptive messages in either direction, rejection, and final local corrections or filtering. Each successful record leaves one qubit at each end. There is no further quantum communication, additional entangled resource or second copy of a link. Local operations are ideal. The costs studied here are the supplied pairs and the probability of success.

Let $`C`$ be two-qubit concurrence. It is the convex roof of twice the product of the Schmidt coefficients for normalized pure states. It lies between zero and one and vanishes precisely for separable states. We use [Wootters' formula](normalization.md) to evaluate it. A success event of probability $`p\gt0`$ with unnormalized endpoint operator $`X`$ gives $`C(X/p)`$. Keeping a record can instead give a conditional **mean** of concurrences. We specify when the result covers both.

## Chain theorem

A separable link splits the input across a cut into a separable state, which stays separable on every LOCC branch. Otherwise, for each link take the ordered [spin-flip roots](normalization.md) $`\mu_{j,1}\ge\cdots\ge\mu_{j,4}`$, including zeros. Define

```math
\begin{aligned}
S_j&=\sum_a\mu_{j,a},\quad M=\prod_j S_j,\\
d_{ji}&=2(\mu_{j,1}+\mu_{j,i+1})/S_j-1,\\
q_i&=\prod_{j=1}^L d_{ji}\qquad(i=1,2,3).
\end{aligned}
```

The supremum of conditional concurrence over positive-probability success events is

```math
C_*=\tfrac12[q_1+q_2+q_3-1]_+ .
```

Here $`[x]_+=\max(0,x)`$. This value also holds with a retained classical record. It is positive precisely when some entangled output is possible. The [converse](converse.md) covers each refined event. The [construction](attainment.md) works with a single outcome and reaches a positive optimum exactly when every link has a finite Bell normalization. The mean concurrence per attempt is at most $`M C_*`$. The [probability theorem](probability.md) gives the optimal power of the allowed deficit at fixed length and fixed states when $`C_*\gt0`$.

## Reducing a record to matrices

Fix all messages and refine every unobserved Kraus label, including local traces over discarded systems. Each refined Kraus operator factors by station. Denote the endpoints by two-by-two matrices $`A,B`$. Each intervening station contributes a bra with ket

```math
|v_j\rangle=\sum_{a,b=0}^1(V_j)_{ab}|a,b\rangle,
```

in the order incoming from the left, outgoing to the right. A fixed record has a product effect $`E`$ with factors $`A^\dagger A`$, $`|v_j\rangle\langle v_j|`$, and $`B^\dagger B`$. The effects of all accepted refined records sum to at most the identity. These facts follow by composing the local Kraus operators at each station along the particular classical transcript. For continuous records, sums are integrals with respect to a common outcome measure. Equivalently one can refine a separable success map using a finite product decomposition of its Choi operator in finite dimension.

A singular endpoint matrix prepares a fixed local state or has zero probability. A singular nonzero $`V_j`$ is a product bra and disconnects the two sides on that record. These cases have zero homogeneous concurrence. Conversely any particular nonzero choice of the local matrices can be made a physical outcome after scaling each endpoint to operator norm at most one and each ket to norm at most one. The complementary outcomes count as failures.

## Composition and scalar factors

Use the normalized Bell vector $`|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2`$, its projector $`\Phi^+`$, and the Choi convention

```math
\begin{aligned}
\rho_j&=(\mathrm{id}\otimes\mathcal E_j)(\Phi^+),\\
\mathcal E_j(H)&=2\,\mathrm{Tr}_1[(H^T\otimes I)\rho_j].
\end{aligned}
```

The link map is completely positive and need not preserve trace. Write $`\mathcal F_G(H)=GHG^\dagger`$. The actual unnormalized output is the Choi operator of the following maps applied in order.

1. Start with $`\mathcal F_{A^T}`$ and apply $`\mathcal E_1`$.
2. For each $`j=1,\ldots,L-1`$, apply $`\mathcal F_{V_j^\dagger/\sqrt2}`$ then $`\mathcal E_{j+1}`$.
3. Apply $`\mathcal F_B`$.

To see the middle step, pair an incoming matrix $`H`$ with the first qubit of the next Choi state. The coefficient of $`\mathcal E_{j+1}(|b\rangle\langle d|)`$ is

```math
\tfrac12\sum_{a,c}\overline{(V_j)_{ab}}H_{ac}(V_j)_{cd}
=\tfrac12(V_j^\dagger H V_j)_{bd}.
```

At the left endpoint transposition follows by moving $`A`$ through the Bell vector. This fixes both the conjugation and the factors of two.

For invertible local matrices, replace each filter matrix $`G`$ above by $`G/\sqrt{\det G}`$, choosing either square root, and leave the link maps unchanged. Denote the resulting Choi operator by $`W`$ and its trace by $`T`$. Each removed scalar contributes its squared modulus. Thus

```math
\begin{aligned}
w&=|\det A|\,|\det B|
\prod_{j=1}^{L-1}\frac{|\det V_j|}{2},\\
X&=wW,\qquad p=wT.
\end{aligned}
```

A normalized identity Bell outcome contributes $`1/4`$ to $`w`$. In a chain of perfect Bell links its probability at each join is also $`1/4`$. For general links $`T`$ carries the additional dependence on filtering. This distinction drives both the [branch inequalities](converse.md) and the [success exponent](probability.md).
