# How far can one chain carry entanglement?

For a fixed set of links, three questions have different answers. Can any nonzero-probability outcome distribute entanglement? How much concurrence can such an outcome carry? How much survives on average when every attempt counts? The [chain model](../science/model.md) fixes one independent pair per link throughout.

## Where the chain becomes separable

[Trinh, Pardave, Huang, Meng and Yu](https://arxiv.org/abs/2609.11021) prove a finite horizon for full-rank two-qubit links, even with adaptive postselection. Their Theorem 1 and Corollary 2 give a sufficient cutoff from the smallest eigenvalues. Appendix S11 reduces finite-round local protocols to individual swap outcomes. Theorem S7 supplies the isotropic cutoff, which ordinary Bell swaps reach. Example 3 shows that specific rank-two and rank-three links retain entanglement at every finite length.

The [converse](../science/converse.md) keeps all three Pauli contractions of each normalized link. Their aligned products give the exact conditional supremum and decide survival for a heterogeneous chain at any rank. For instance, take Bell weights (11, 2, 2, 1) divided by 16. The parameter in Trinh et al., Eq. (2), is 6/7. Its cube exceeds 1/3, so the general noise-floor test leaves three links undecided. The three contractions are 5/8, 5/8 and 1/2. Their squares sum to 33/32 and their cubes to 157/256. **Two links can distribute entanglement and three cannot.** The [rank-three examples](../science/examples.md) go further by holding both spectrum and initial concurrence fixed.

## Which parts come from single-pair filtering?

[Wootters](https://arxiv.org/abs/quant-ph/9709029), Eq. (10), gives the concurrence formula in terms of the spin-flip roots. [Verstraete, Dehaene and De Moor](https://arxiv.org/abs/quant-ph/0011111) establish its determinant scaling, the Lorentz action of filters, and optimal filtering including limits of vanishing probability. Their [Lorentz singular-value analysis](https://arxiv.org/abs/quant-ph/0108043) develops the corresponding normal forms and variational principles. [Cen et al.](https://arxiv.org/abs/quant-ph/0203092), Proposition and discussion following Eq. (15), identify the role of the last spin-flip root indexed by the state rank in finite Bell normalization.

The [link normalization](../science/normalization.md) gives a direct proof adapted to singular inputs. The extra issue in a chain is whether two individually costly filters can compensate for one another at a shared station. Equality in the [trace bound](../science/converse.md) has to hold at each step. This gives a necessary condition for [finite attainment](../science/attainment.md) even when the station can measure both qubits jointly.

## What can intermediate operations change?

[Filippov, Frizen and Kolobova](https://arxiv.org/abs/1708.08208v2), Propositions 1, 3 and 4, study when two local noises destroy entanglement for every input. On Bell-normalized links the central measurement vector, conjugated and normalized, supplies just such an input to the two Pauli channels. Their signed-permutation criterion therefore already decides two-link survival in that setting. A yes-or-no answer for the first swap discards the directional information needed at the next one. The proof here controls the products of the largest one, two and three spatial singular values through every intermediate filter.

[Lami and Giovannetti](https://arxiv.org/abs/1411.2517), Theorem 3, compute the unital qubit index for unitary filters. Conjecture 1, Eq. (73), asks about general qubit filters, and Theorem 8 covers unital channels with unitary index two. For repeated **unital qubit** channels the chain bound applies to each Kraus history, so postselection cannot postpone entanglement breaking beyond the aligned unitary threshold. A fixed rotation between uses aligns the output axes with the input axes. This establishes the unital case. The nonunital deterministic problem remains outside this argument because Bell normalization can require stochastic filters.

[Rosario, Ducuara and Susa](https://arxiv.org/abs/2307.16524), Results 1 and 4, give a Bloch-matrix swapping rule and compare filtering before and after a Bell-diagonal swap. [Mondal, Zambare and Santra](https://arxiv.org/abs/2506.22245) study path entanglement under Bell measurements across ensembles at fixed link concurrence. Their work shows why a single edge concurrence leaves path quality ambiguous. Here the optimization ranges over all station instruments for each specified chain.

## What does the success probability cost?

[Gour and Sanders](https://arxiv.org/abs/quant-ph/0410016), Corollary 1, Eq. (10), bound mean endpoint concurrence by the product of link concurrences under local operations and classical communication. Their argument after Eq. (9) uses a determinant bound and completeness. The [mean bound here](../science/attainment.md) retains the optimal conditional value multiplied by the product of the link spin-flip sums. It can be zero while every individual link concurrence is positive. The optimal average for general mixed links is a separate question.

[Masajada, Philip and Streltsov](https://arxiv.org/abs/2605.23443v2), Theorem 1, bound the probability of meeting a prescribed positive concurrence after repeated uses of a qubit channel with adaptive stochastic filtering. A probability that decays with length is compatible with entanglement at every finite length. The finite-chain question allows arbitrarily small success probabilities and arbitrarily small positive concurrence.

A different limit holds the chain fixed and makes the allowed deficit from optimal concurrence tend to zero. [Horodecki, Horodecki and Horodecki](https://arxiv.org/abs/quant-ph/9807091) introduced quasidistillation and gave a single-pair example in dimension three. Verstraete, Dehaene and De Moor analyzed the vanishing success of singular two-qubit filtering limits. The [chain probability law](../science/probability.md) determines the power of the deficit after optimizing over whole protocols. It counts groups of links that can share a pair of large filters. A link contracting every Pauli axis separates such groups.

These comparisons cover the stated models and results. They make no claim of an exhaustive priority search. See the [structured bibliography](references.bib) or return to the [main result](../README.md).
