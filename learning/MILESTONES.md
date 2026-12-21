# From a single pair to a chain

The first 12 milestones assemble the mathematical description of one experimental record. The next 18 use that description twice, first to bound what can survive and then to price the best outcomes. Each entry names its immediate prerequisites. Section numbers refer to [Watrous, 2018](README.md).

## Background and preliminaries

### M01 · What sits on one edge?

Start with a density operator on two qubits. Trace out either side to identify what each laboratory can access. This fixes the distinction between a supplied state and its inaccessible purification. [Model](../science/model.md) and Sec. 6.1.1.

### M02 · Why can a separable pair stop an entire line?

From M01, expand a separable edge into a mixture of products and group the remaining systems by side of the cut. See why conditioning a local operation preserves that decomposition. [Separable cuts](../science/model.md) and Secs. 6.1.1 and 6.1.2.

### M03 · What is left after a successful filter?

From M01, distinguish the trace of an unnormalized output from its normalized state. Rescaling one Kraus matrix changes only the first quantity. [Branch weights](../science/model.md) and Sec. 2.2.2.

### M04 · How much entanglement does an outcome carry?

From M02 and M03, connect pure-state Schmidt coefficients to concurrence. Explain why mixing classical records can reduce the reported concurrence. [Convex roof](../science/model.md) and Sec. 6.2.1 for the pure-state setting.

### M05 · How can a pair represent a map?

From M01 and M03, reconstruct a completely positive map from its Choi operator. Track the factor of two and tensor order explicitly to avoid changing a predicted probability. [Composition](../science/model.md) and Sec. 2.2.2.

### M06 · What does the station measure?

From M03 and M05, reshape a two-qubit ket into a matrix. Distinguish its adjoint in the inserted filter from the transpose at the left endpoint. [Single swap](../science/model.md) and Sec. 6.1.3.

### M07 · Where does adaptivity enter a proof?

From M02 and M06, fix the messages first. Resolve remaining Kraus labels and recover one local matrix per laboratory on each record. [Record refinement](../science/model.md) and Sec. 6.1.2.

### M08 · Why do Bell labels compose?

From M05 and M06, regard a Bell mixture as a random Pauli operation. Follow two labels through a swap and separate the known correction from the unknown noise. [Axis alignment](../science/attainment.md).

### M09 · What does the spin flip measure?

From M04, compute concurrence using the four ordered roots. Distinguish these from ordinary eigenvalues by examining the corner block of state B. [Roots](../science/normalization.md) and [examples](../science/examples.md).

### M10 · Which part of a filter affects probability?

From M03 and M09, factor out the determinant and show why the remaining filter preserves the four roots of the unnormalized state. [Trace bound](../science/normalization.md).

### M11 · Why use a spacetime metric?

From M05 and M10, expand a Hermitian matrix in Pauli coordinates. Relate positivity to the future cone and determinant preservation to the metric needed to compare tilted planes. [Transfer matrix](../science/normalization.md).

### M12 · How is one branch described from end to end?

Combine M07, M08, M10 and M11. Identify the ordered link maps, intervening determinant-one filters and external weight. Recover the probability of the identity Bell record on perfect links. [Branch reduction](../science/model.md).

## Narrative and innovation

### M13 · Why minimize a trace?

From M09 and M10, use the spin-flip sum as a lower bound and vary a full-rank minimizer locally. Explain how scalar marginals lead to a Bell mixture. [Trace minimization](../science/normalization.md).

### M14 · Can a singular link be treated without adding noise to the experiment?

From M13, use white noise to choose finite filters. Bound the positive remainder to show that applying them to the actual input approaches the desired Bell form. [Singular inputs](../science/normalization.md).

### M15 · When is that limiting procedure necessary?

From M13 and M14, interpret the root count as a rank on the support. Contrast the two product directions in the rank-two argument with the kernel test at rank three. [Finite normalization](../science/normalization.md).

### M16 · What three numbers does one link contribute?

From M08 and M14, order the Pauli contractions by the Bell weights. Identify the condition for one direction to be preserved exactly. [Bell weights](../science/normalization.md).

### M17 · How can the stations reach the aligned products?

From M12 and M16, choose rotations independently on each half. Explain why exact Bell forms admit every corrected outcome and why one outcome suffices in a limit. [Protocol](../science/attainment.md).

### M18 · Can growth at one link be undone later?

From M12 and M13, balance a positive matrix at the output of one link. Multiply determinant bounds to see why equality in the final trace forces equality at every step. [Trace along a chain](../science/converse.md).

### M19 · Can an intermediate filter improve a spatial direction?

From M11 and M16, project a spacelike plane onto space and compare the two length ratios. Explain why a plane that ends spacelike never crossed a light cone. [One-step geometry](../science/converse.md).

### M20 · Why follow areas as well as lengths?

From M19, use subspace intersection and min–max to bound each singular value on the tilted plane. Multiply the volume ratios for the three possible dimensions. [Volume estimates](../science/converse.md).

### M21 · How do product inequalities control concurrence?

From M18 and M20, take the positive part of a logarithm and integrate to turn ordered products into a sum. Bound the greatest Bell weight after normalizing the composite. [Concurrence inequality](../science/converse.md).

### M22 · Why does the bound survive postselection?

From M07, M14 and M21, hold a finite branch fixed during regularization. Use homogeneity before dividing by probability, then convexity to forget the record. [Boundary argument](../science/converse.md).

### M23 · Is the optimum a maximum?

Combine M15, M17, M18 and M22 to decide exact attainment. Explain how a positive supremum guarantees an entangled finite record even when the maximizing limit itself has zero probability. [Attainment](../science/attainment.md).

### M24 · What remains after counting rejected attempts?

From M12 and M22, compare the determinant weight with the trace of the product effect. Sum by completeness and compare the mean bound with the product of link concurrences. [Mean bound](../science/attainment.md).

### M25 · Why can two identical spectra give different horizons?

From M15, M16 and M23, test whether the third root vanishes. Recover the opposite fates of A and B, then check B directly by multiplying population arrays. [Rank-three pair](../science/examples.md).

### M26 · What sets the cost of a singular filter?

From M15 and M18, remove cross terms by a local shear. Read the forced imbalance from the determinant of the resulting triangular map. [Marked links](../science/probability.md).

### M27 · Why can separated costs multiply?

From M24 and M26, trace the largest eigenvalue relative to the geometric mean. Use the bounded values at strict contractions to count excursions and sum their costs over outcomes. [Probability upper bound](../science/probability.md).

### M28 · Why can adjacent costs be shared?

From M17 and M26, cancel inverse filters inside a run before converting them to contractions. Use Bell overlap to bound the concurrence deficit even at singular outputs. [Matching construction](../science/probability.md).

### M29 · What changes when links exchange places?

From M25, M27 and M28, predict the same supremum and different success powers for two orders of three links. Connect the measured probabilities with the fixed-chain limit. [Orders](../science/examples.md) and [checks](../verification/README.md).

### M30 · What should a repeater specification report?

Combine M23–M25 and M29. Separate the existence of an entangled event, the best conditional quality, its attainability, the cost of approximation and the mean per trial. Explain which answers extend to a sequence of unital qubit channels and why a many-copy rate requires new information. [Synthesis](../science/README.md) and [prior results](../references/RELATED_WORK.md).
