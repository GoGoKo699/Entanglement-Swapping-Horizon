# Entanglement across a finite chain

The [worked examples](examples.md) give two ways to distinguish questions that can look identical in a repeater experiment. Changing a kernel vector can eliminate long-distance entanglement while leaving the spectrum unchanged. Reordering the same links can change how many trials are needed to approach a given concurrence.

## Proof route

1. [Model and reduction](model.md) defines the experiment. Condition on a complete record and write its endpoint state as a composition of qubit maps. Separate each filter's scale from its action on relative populations.
2. [Link normalization](normalization.md) computes three contractions from each spin flip. The best Bell form may exist only in the limit of increasingly selective filters.
3. [Converse](converse.md) bounds spatial lengths, areas and volumes through all intermediate measurements. This controls concurrence even when the accepted record has very small probability.
4. [Attainment and mean concurrence](attainment.md) gives the matching measurement and determines when finite filters attain the supremum. Summing the branch bounds accounts for failed attempts.
5. [Success probability](probability.md) tracks how large the population imbalance must become and how often it must return to a bounded value. This counts the powers of the allowed deficit.
6. [Examples and horizons](examples.md) translates the criterion to distance and compares concrete protocols.

## Consequence for repeated unital channels

A unital qubit channel preserves the identity. In Pauli coordinates it maps each real spatial vector $`x`$ to $`Dx`$. Let $`s_1\ge s_2\ge s_3`$ be the singular values of $`D`$. Between uses allow operations on the transmitted qubit, classical feedback and even postselection. No quantum memory may carry information past a channel use.

The first use count at which every such composition is entanglement breaking is

```math
\min\{n\ge1:s_1^n+s_2^n+s_3^n\le1\}.
```

An empty set means there is no finite cutoff. Here a trace-decreasing map is entanglement breaking if it cannot output entanglement with a reference on any positive-probability input. This is equivalent to separability of its Choi operator. Indeed a product decomposition of that operator gives a measure-and-prepare representation by Choi inversion. The other direction follows by applying the map to one half of a Bell pair.

To prove the formula, local rotations put the channel's Choi state in Bell form because both marginals are maximally mixed. For a separable Bell form the sum of the absolute Pauli contractions is at most one. One way to see this is to write a product state's correlation matrix as an outer product of Bloch vectors. Its sum of singular values is at most one, and the same bound holds for mixtures by convexity. For an entangled Bell form the [ordered contractions](normalization.md) are positive after local rotations and equal the three singular values. Their sum exceeds one.

Every fixed Kraus history inserts only single-matrix filters between copies of the same map. Up to a scalar this is a branch of the [chain composition](model.md). The converse rules out any surviving entanglement once the sum of powers is at most one. Combining histories preserves separability. Conversely write $`D=R_2\,\mathrm{diag}(s_1,s_2,s_3)R_1`$ with proper rotations for the entangled case. Repeating the single intervening rotation $`R_1^{-1}R_2^{-1}`$ aligns consecutive factors. The composite has diagonal powers up to endpoint rotations, giving entangled Choi states until the stated cutoff.

This establishes the **unital qubit case** of [Lami and Giovannetti's filtered-index conjecture](../references/RELATED_WORK.md). It leaves general nonunital channels with deterministic filters outside the conclusion. Stochastic normalization of a nonunital channel can discard outcomes.

## Further routes

The [learning bridge](../learning/README.md) works through one swap. The [verification suite](../verification/README.md) tests probabilities, phases and singular examples. The [literature comparison](../references/RELATED_WORK.md) identifies earlier single-pair results, two-link tests and horizon bounds.

Return to the [main question](../README.md).
