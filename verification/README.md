# Reproducing the chain checks

[check.py](check.py) evaluates endpoint states by contracting the density matrices with the actual measurement bras. It compares these outputs with the [chain bound](../science/model.md) and the [two rank-three examples](../science/examples.md). All inputs are generated locally.

## Run

Use Python 3 and NumPy. The checks were run with Python 3.12.16 and NumPy 2.3.5. From the repository root, run

```sh
python -m pip install numpy==2.3.5
python verification/check.py
```

The expected output is

```text
PASS  exact spectra and Phi+ contractions for lengths 1 to 12
PASS  24 comparisons of two protocols for a single B run
PASS  six probability and concurrence checks for two separated B runs
PASS  all 340 outcomes for four aligned Bell chains
PASS  singular operations and a separable cut
PASS  800 complex filter records and Choi identities
PASS  20 complete measurements with 16 outcomes each
```

A failed check raises an exception and returns a nonzero exit status.

## What each check establishes

**Equal spectra, different horizons.** Rational arithmetic gives both input spectra from their two invariant blocks. The script contracts the record with $`\Phi^+`$ at every station exactly for each length from one to twelve. The Bell weights of A give conditional concurrences $`1/2,3/16,0`$ at the first three lengths. For B the script checks the entire output matrix. Its zero third row makes twice the absolute corner entry equal to the probability times the concurrence.

**The cost of better conditioning.** On each B link, apply the local filters

```math
F=\mathrm{diag}(t,1),\qquad G=\mathrm{diag}(1,\sqrt{5/2}\,t).
```

For $`t=2^{-k}`$ with $`k=1,\ldots,6`$, both filters are contractions. Condition on success everywhere and on the same Bell outcome $`\Phi^+`$ at each station. The script compares the computed branch probability and concurrence with

```math
\begin{aligned}
p&=\frac{(5t^2/8)^L}{2^{L-1}}(2+Lt^2/2),\\
C&=\frac{(2/\sqrt{10})^L}{1+Lt^2/4}.
\end{aligned}
```

For $`L=1,2,3,6`$, the concurrence increases toward the supremum as the joint success probability decreases. The probability check divides the computed value by its prediction before comparing with one. This resolves even very small probabilities.

**Sharing filters along a run.** Keep only the two outer filters. At every internal station the original procedure implements a bra with ket matrix $`GF/\sqrt{2}`$ of squared norm $`7t^2/4`$. Normalizing this bra gives the new ket matrix

```math
V=\mathrm{diag}(\sqrt{2/7},\sqrt{5/7}).
```

The checks compare the complete conditional states of both procedures and verify the new success probability

```math
p_{\mathrm{run}}=\frac{5t^2}{8}\left(\frac{5}{28}\right)^{L-1}(2+Lt^2/2).
```

At fixed length the concurrence deficit and the improved probability both scale as $`t^2`$. Here $`t`$ is a filter amplitude. The small parameter in the [probability theorem](../science/probability.md) scales as its square.

**Splitting a run.** Insert the isotropic state $`0.8\Phi^++0.05I_4`$ between two B links. Apply the filter pair independently to each B and accept two $`\Phi^+`$ outcomes. With $`x=t^2/2`$ the script checks

```math
\begin{aligned}
z&=1+x+0.05x^2,\\
y&=0.05+0.9x+0.05x^2,\\
p&=25t^4z/256,\\
C&=2(0.16-\sqrt{0.05y})/z.
\end{aligned}
```

These formulas follow by multiplying the two-by-two arrays of computational basis populations and tracking the corner coherence separately. Expanding gives $`C_*-C=0.56t^2+O(t^4)`$ with $`C_*=0.22`$. The success probability is now quadratic in the deficit.

**Bell measurements and singular cases.** For one aligned Bell-diagonal chain of each length from two through five, every Bell record has probability $`4^{1-L}`$ and reaches the predicted conditional optimum. Separate tests produce separable outputs using a product bra, a singular endpoint filter or a product link.

**Complex filters and averaging.** For 800 chains of lengths two through six, the script draws complex link factors with one to four columns, complex station bras and local endpoint filters. It compares direct contraction to composition of determinant-normalized maps, checking the trace lower bound and both versions of the concurrence inequality. Twenty additional three-link chains use complete projective measurements in random bases. The checks sum all sixteen branch probabilities and evaluate the mean concurrence bound.

## Numerical scope

The first check uses exact fractions. The other checks use double precision and NumPy's random generator with seed 991. Link roots come from the singular values of $`X^T(Y\otimes Y)X`$ for $`\rho=XX^\dagger`$. The code clips tiny negative eigenvalues before taking square roots. Near zero eigenvalues it allows an absolute concurrence tolerance of $`2\times10^{-6}`$. The weighted bound uses this tolerance multiplied by the branch probability. The independent matrix comparison uses absolute and relative tolerances of $`10^{-11}`$ and $`10^{-10}`$ on the normalized scale.

Finite tests can expose ordering, conjugation and probability errors. The analytical proof establishes the bound over all protocols, including outcomes too rare for reliable floating-point classification.
