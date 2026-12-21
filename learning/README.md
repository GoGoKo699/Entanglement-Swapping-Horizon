# One swap, two questions

Imagine that the laboratory in the middle receives one half of each of two perfect Bell pairs. It measures the two arriving qubits in the Bell basis. A particular outcome occurs with probability one quarter. Once told the outcome, the endpoints can correct their pair to the same Bell state in every case. Their conditional concurrence is one, and accepting all four corrected outcomes also gives a success probability of one.

With noisy pairs, a laboratory may want to keep only the most promising outcome. How good can the resulting pair become? How often will the laboratory actually deliver it? These questions lead to different formulas. Follow the [30 milestones](MILESTONES.md) for the full route, or use the following short bridge.

## A starting point

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. The links below use the author's standard-layout chapter files.

- [Chapter 2, Section 2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) gives the Choi and Kraus representations. Equations (2.64) and (2.65) specify the order of the factors. Theorem 2.22 relates positivity of the Choi operator to complete positivity.
- [Chapter 6, Sections 6.1.1–6.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) develops separability, local operations with classical communication, and measurements. Section 6.2.1 adds the pure-state transformation perspective.

These sections explain how to describe an outcome. The [primary research references](../references/RELATED_WORK.md) supply the two-qubit concurrence and filtering results used to evaluate it.

## Translate the convention

Watrous writes the output factor first, using an unnormalized entangled vector. Here the first qubit labels the input and the Bell vector has unit norm. For a qubit map $`\mathcal E`$ and the swap of tensor factors $`U`$, the conversion is

```math
\rho=\tfrac12 U J(\mathcal E)U^\dagger.
```

For a channel this is a density matrix. Going in the other direction, any two-qubit density matrix gives a completely positive map. Its first marginal must be $`I/2`$ for that map to preserve trace. This is why a noisy link cannot automatically be treated as an ordinary channel.

Now reshape the middle laboratory's Bell ket into $`V=I/\sqrt2`$. The [swap formula](../science/model.md) inserts the matrix $`V^\dagger/\sqrt2=I/2`$. Acting on an operator from both sides multiplies it by one quarter. That recovers the probability of the particular Bell outcome in the opening experiment. Renormalizing too early would lose this factor.

## Introduce a little noise

Suppose each pair is $`\Phi^+`$ with probability $`3/4`$ and $`\Phi^-`$ otherwise, independently. The minus sign is a hidden Pauli Z. Two such signs cancel. After a corrected swap the chance of a minus sign is

```math
2(3/4)(1/4)=3/8 .
```

The largest Bell probability is $`5/8`$, so the concurrence is $`2(5/8)-1=1/4`$. From the other direction, the link preserves the Z axis and halves the X and Y components. Multiplying its three factors gives $`(1,1/4,1/4)`$ after two links. The [chain formula](../science/model.md) again gives $`1/4`$.

Why can no rarer outcome do better? A filter can change the balance of the two populations. A single Euclidean length argument loses control of this change. The [geometric proof](../science/converse.md) tracks a determinant and three spatial volume bounds through the same sequence of operations. Together they control how much entanglement survives when the output is normalized.

## Finish with the rare outcomes

The dephased pairs above already have balanced marginals. [Source B](../science/examples.md) also preserves one direction in its limiting Bell form, but that form demands increasingly selective filters. Two adjacent filters can be combined into a single normalized measurement. Putting an isotropic link between them prevents the same cancellation. The [probability proof](../science/probability.md) turns this physical distinction into a count of the powers of the tolerated error.

Return to the [scientific guide](../science/README.md) or [main results](../README.md).
