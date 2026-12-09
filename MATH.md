# Mathematical construction

## 1. The parity view and the phase view

The four wire labels are 0, 3, 8, 9; their mask weights are 1, 8, 256, 512. The nonzero even masks are 9, 257, 264, 513, 520, 768 and 777. Addition is bitwise XOR. Thus the seven points are the nonzero elements of a three-dimensional binary vector space, and the lines are triples a, b, a XOR b.

All seven parities are identical on a word w and its complete complement w̄. Conversely, if two words agree on all seven even parities, they differ by either no bits or all bits. Pick the representative w with bit 0 equal to zero. An ideal state within that signature is

    (|w⟩ + exp(iφ)|w̄⟩) / sqrt(2).

Both Z weights are 1/2 for every φ. Joint X parity has expectation cos φ, and the parity formed with Y on bit 0 and X on the other three has expectation sin φ. At φ=0, even joint X parity is certain and odd is dark. At φ=π, odd is certain and even is dark. Incoherently mixing the two Z words makes both X parity outcomes equally likely, rather than perfectly light or dark. X alone cannot distinguish +φ from −φ; the Y-containing measurement can.

## 2. Faces and paths

Local Z-axis rotations (θ₀, θ₃, θ₈, θ₉) add to the relative phase with signs set by the representative. With the analyzer fixed and an initial phase of zero:

    φ(w, θ) = Σᵢ (−1)^(wᵢ) θᵢ
    P(odd joint X parity) = sin²(φ / 2).

The odd outcome is perfectly dark when φ is a multiple of 2π. For one signature this equation gives a three-dimensional surface in the four-angle space. In the illustrative three-angle slice, θ₉=0. Representatives 0000 and 0100 give the dark planes

    θ₀ + θ₃ + θ₈ = 0
    θ₀ − θ₃ + θ₈ = 0.

Their central intersection is θ₃=0 and θ₈=−θ₀. Other periods follow from the use of angles modulo 2π. Note that these are level surfaces, not necessarily outer faces or boundaries of a solid.

With θ₈=θ₉=0, take the path (θ₀, θ₃)=(60°,0°), (45°,−15°), (30°,−30°). The difference holds at 60° while the sum decreases to zero. Odd X parity stays at 25% in the disagreement signature; it goes 25%, 6.6987%, 0% in the agreement signature. In both cases Z holds at 50/50. The worked path is not the line where both are perfectly dark.

## 3. The common returns

Demand φ=0 modulo 2π for all eight signatures. Subtract the all-positive equation from the equations that flip each of the three non-anchor signs individually. This forces θ₃, θ₈, θ₉ to be 0 or π modulo 2π. The all-positive equation then forces θ₀ to be 0 or π and the number of π turns to be even. Conversely, every such even set makes all eight phases vanish modulo 2π.

This gives exactly eight shared returns on the four-angle torus, including the identity. There is no nonconstant continuous path that keeps all eight signatures perfectly dark with the analyzer fixed. Any odd set of half-turns swaps perfect darkness to perfect light in the selected odd-X channel. Even sets of half-turns compose by XOR, exactly as the even parity masks do. For example, 9 XOR 257 equals 264, since the shared wire makes a full turn.

Thus the geometry is the same on the reading side and the movement side. The correspondence is specific to these stated observables and ideal rotations. No claim of hardware realization is made by this proof.

## Related physics

Relative-phase readout has established precedents in Ramsey interferometry (DOI 10.1103/PhysRev.84.506). Classical polarization can also exhibit phase-sensitive darkness with unchanged component intensities (Jones calculus, DOI 10.1364/JOSA.31.000488). This model does not treat a single light-to-dark inversion as uniquely quantum.

## 4. What one darkness level can hide

In the central period, 25% odd-X darkness occurs at both φ=+60° and φ=−60°. The two sheets have the same X expectation (+1/2) and the same Z probabilities (1/2, 1/2). The joint Y-containing expectation is +√3/2 on one and −√3/2 on the other. These are different phase orientations, not different brightness levels. X, joint Y, and Z here describe separate measurement settings. In the full periodic angle domain the signed sheets repeat modulo 360°.

See the [coordinate atlas](figures/777-coordinate-atlas.svg), [signed normals](data/phase-signatures.csv), and [opposed-phase examples](data/phase-orientation.csv).
