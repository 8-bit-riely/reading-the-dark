# Reading the dark
## A study of light, negative space, phase and parity

**What can changing the light tell us about how the dark forms?**

A low or missing reading can be a clue. It does not tell us whether a contribution was absent, whether a measurement couldn't see a relationship, or whether contributions that were present combined to make the outcome dark. The study follows the response of the dark to a deliberate change, rather than defining darkness by subtracting a baseline or by naming the opposite of the bright outcome.

## Findings: what the dark reveals

- **A selective cut exposed the relationship.** With both selected controls high, the target was high in 12 of 128 shots with the circuit intact, 113 of 125 after cutting the selected link, and 5 of 121 after cutting the neighboring link. With only the selected control high, that same cut took the high-target rate from 236/258 to 22/233. The link's effect depended on the other control; cutting it did not simply turn the target down. See [the full comparison](EVIDENCE.md).
- **The same movement separates two equally dark readings.** In the ideal 777 model, both signatures start at 25% dark. Along the same rotation path, one stays at 25% while the other goes from 25% through 6.70% to 0%. The Z populations stay 50/50 in both. Which directions preserve the dark, and which change it, tells us how the angles combine in each signature.
- **The dark face describes a relationship that survives motion.** Each signature's perfectly dark face consists of the rotations that leave its relative phase at zero modulo a full turn. Two such faces meet along a line in the three-angle view: move along that line and both signatures stay dark together. The two signed 25% sheets (+60° and −60°) also have identical X and Z readings, but the joint measurement with Y on one wire and X on the other three has opposite signs. See [the face and atlas](FIGURES.md).
- **The geometry of the returns matches the geometry of the parity readings.** Keeping all eight signatures perfectly dark with a fixed analyzer leaves eight discrete shared returns, including the identity. The other seven are even sets of half-turns. They form the points of a Fano plane, with the same lines as the seven parity masks. See [the construction and proof](MATH.md).

## The investigation

| Stage | Question | What we found |
|---|---|---|
| Archived hardware | Can a particular connection be involved in making an outcome dark? | The same link favored a high target in one control configuration and suppressed it in another. Cutting it restored the suppressed outcome; cutting a neighbor did not. |
| Ideal circuit replay | Can a phase change alter how darkness forms without shifting the earlier Z populations? | Yes in the replay: a phase tag changed the X signal and the later Z result. A phase-scrambled comparison kept the same early Z and lost the dark contrast. |
| Classical comparison | Is a phase-sensitive dark outcome enough to establish a uniquely quantum effect? | No. Coherent classical fields can show the same target-level phase dependence. A classical outcome table can also conceal joint structure without waves. |
| 777 Fano construction | What stays dark as the rotations change? | Equal-looking signatures can respond differently to the same motion. The motions that keep a signature perfectly dark trace a surface. Seven shared return moves reproduce the original Fano incidence. |

**What this tells us:** Darkness can be a readout of a relationship, not just a count of what failed to appear. A single snapshot may not distinguish two cases. Watching what holds and what breaks under the same move can tell them apart.

Start with [the study and its limits](STUDY.md). [EVIDENCE.md](EVIDENCE.md) gives the recorded aggregate observations and the separate replay predictions. [MATH.md](MATH.md) gives the exact 777 construction and proof; `python3 verify.py` checks that construction using only the standard library.

![Study overview](figures/investigation.png)

[Where the faces hold and intersect](figures/dark-faces.png) · [The aligned Fano planes](figures/fano-planes.png)

The study preserves the distinction between archived endpoint observations, an ideal phase replay, and a mathematical construction. It makes no claim of a measured intermediate phase transition, contextuality, an exclusively quantum mechanism, or quantum advantage.

## See the face and the information behind it

![The face of darkness: aligned three-angle slice](figures/the-face-of-darkness.png)

The main plate shows two exact dark faces and their intersection, plus one 25% sheet and the worked path. The [coordinate atlas](figures/777-coordinate-atlas.png) restores the other 25% sheet and all eight signed phase equations. The [figure guide](FIGURES.md) explains what is visible, what the projection leaves out, and where to recover it. Both plates are supplied as editable SVGs as well as PNGs.

The [coordinate tables](data/) keep the parity signatures, signed phases, worked path, opposing phase examples and shared rotations available as data, not just pixels. The archive contains selected scrubbed hardware counts, not the underlying shot archive.
