# Equal spectra, different distances

## A test for arbitrarily long chains

Repeat one entangled link. The [chain formula](model.md) gives the first length where every accepted outcome is separable as

```math
L_0=\min\{L\ge1:d_1^L+d_2^L+d_3^L\le1\},
```

with minimum of the empty set taken to be infinity. This counts **links**. There are $`L-1`$ internal stations. All three contractions are positive. If $`d_1\lt1`$, their powers tend to zero. If $`d_1=1`$, the sum stays strictly above one at every finite length. Equivalently,

```math
L_0=\infty\quad\Longleftrightarrow\quad
\mu_3=\mu_4=0.
```

Indeed $`1-d_1=2(\mu_3+\mu_4)/S`$. Thus ranks one and two always persist for entangled inputs, and rank four always has a finite cutoff. In rank three the [support calculation](normalization.md) shows that persistence is equivalent to having a product vector span the kernel.

For the isotropic state $`\eta\Phi^++(1-\eta)I/4`$ with $`1/3\lt\eta\le1`$, all contractions equal $`\eta`$. This recovers the [isotropic threshold](../references/RELATED_WORK.md) $`3\eta^L\le1`$. For a dephased Bell pair with weights $`(1+u)/2,(1-u)/2`$ on the two $`\Phi`$ projectors and $`0\lt u\le1`$, the triple is $`(1,u,u)`$. The concurrence $`u^L`$ can go to zero without ever being zero at finite length.

## Two sources

Use computational order $`00,01,10,11`$. Let A be a Bell mixture with weights $`(6,1,1,0)/8`$ on the identity, X, Y and Z images of the Bell pair. Let B be

```math
\rho_B=\frac18
\begin{pmatrix}
5&0&0&2\\
0&1&0&0\\
0&0&0&0\\
2&0&0&2
\end{pmatrix}.
```

The corner block before division by eight has trace seven and determinant six, hence eigenvalues six and one. Both states have the same eigenvalues. For A the spin-flip roots are its Bell weights. For B the flip exchanges the corner populations while preserving the corner coherence. Multiplication gives the roots

```math
\frac{\sqrt{10}+2}{8},\quad
\frac{\sqrt{10}-2}{8},\quad 0,\quad 0 .
```

Each concurrence is $`1/2`$. Yet the two ordered triples are

```math
d_A=(3/4,3/4,1/2),\qquad
d_B=(1,u,u),\quad u=2/\sqrt{10}.
```

For A, two links reach $`3/16`$ and three links give a sum of cubes of $`31/32`$. The [converse](converse.md) rules out every entangled outcome from that point on. For B the supremum is $`u^L`$, strictly positive but unattained. The kernel of A is spanned by a Bell vector and that of B by $`|10\rangle`$.

## Seeing survival directly

Take only the $`\Phi^+`$ outcome at each station between B links, with no filters. Each join multiplies the arrays of basis populations and independently multiplies the corner coherences, with a factor of one half from the projector. Thus the populations are proportional to the entries of

```math
\begin{pmatrix}5&1\\0&2\end{pmatrix}^{L}
=\begin{pmatrix}5^L&(5^L-2^L)/3\\0&2^L\end{pmatrix}.
```

The corner coherence in the same units is $`2^L`$. For any state of this form the spin-flip formula gives twice the absolute normalized coherence as concurrence. Put $`Z_L=(4\cdot5^L+2\cdot2^L)/3`$, the sum of the four entries. Then

```math
p=\frac{Z_L}{8^L 2^{L-1}},\qquad
C=\frac{2\cdot 2^L}{Z_L}.
```

Both are strictly positive at every finite length. At three links this elementary strategy already gives probability $`43/512`$ and concurrence $`4/43`$.

## Sharing a filter across a run

To approach $`u^L`$, put $`0\lt t\le\sqrt{2/5}`$. At the left and right endpoints apply respectively

```math
F=\mathrm{diag}(t,1),\qquad
G=\mathrm{diag}(1,\sqrt{5/2}\,t).
```

At each interior station keep the ket with amplitude matrix $`V=\mathrm{diag}(\sqrt{2/7},\sqrt{5/7})`$. These are all contractions or normalized kets. To derive the result, first imagine applying $`F,G`$ separately to every link, then selecting $`\Phi^+`$ at each join. A filtered link has population array and coherence

```math
\frac{5t^2}{8}\begin{pmatrix}1&t^2/2\\0&1\end{pmatrix},
\qquad \frac{5t^2}{8}u .
```

The upper-right entry of the array inside the scalar becomes $`Lt^2/2`$ on taking its $`L`$th power. The combined internal ket for the separate filters has matrix $`GF/\sqrt2`$, with squared norm $`7t^2/4`$. Replacing it by its normalized version $`V`$ increases probability by the inverse of that factor at every join, leaving the conditional output unchanged. This gives

```math
\begin{aligned}
p&=\frac{5t^2}{8}\left(\frac5{28}\right)^{L-1}
(2+Lt^2/2),\\
C&=\frac{u^L}{1+Lt^2/4}.
\end{aligned}
```

At fixed length the probability is linear in the deficit from optimum. Separate filtering would have paid one power of the deficit per link. The coefficient still decreases with length.

## Changing the order changes the cost

Take two B links and one isotropic link $`D`$ with $`\eta=4/5`$. In either order the three products are $`4/5,8/25,8/25`$ and the supremum is $`11/50`$. But the [probability theorem](probability.md) gives

| Chain | Runs needing a limiting filter | Best success within a small deficit |
|---|---:|---|
| B, B, D | 1 | Linear in the deficit |
| B, D, B | 2 | Quadratic in the deficit |

When B links touch, the station between them can use the normalized ket above. When D separates them it contracts every direction, forcing the filter imbalance back down between the two B links. The [checks](../verification/README.md) give concrete probabilities for the separated case.
