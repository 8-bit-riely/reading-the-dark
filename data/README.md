# Coordinate and evidence tables

Angles are in degrees. Probabilities are fractions unless a column name says otherwise. Wire order in words and normal vectors is 0, 3, 8, 9 from left to right. Parity signatures are in mask order 9, 257, 264, 513, 520, 768, 777. Preserve leading zeroes when importing binary words or signatures.

- [phase-signatures.csv](phase-signatures.csv): all eight complementary word pairs, their even parity readings, and the coefficients of their complete four-angle equations. The dark faces satisfy n·θ=0 modulo 360°.
- [worked-path.csv](worked-path.csv): the same moves for 0000 and 0100, preserving separate light, dark, joint X, joint Y and Z readings. The exact dark values are sin²(φ/2); the decimal values in the table are rounded.
- [phase-orientation.csv](phase-orientation.csv): the −60° and +60° examples that agree in X and Z but differ in joint Y.
- [shared-returns.csv](shared-returns.csv), [fano-lines.csv](fano-lines.csv): the full discrete return set and exact triples.
- [hardware-endpoints.csv](hardware-endpoints.csv): aggregate recorded high-target counts and denominators; see [evidence and scope](../EVIDENCE.md).
- [ideal-phase-replay.csv](ideal-phase-replay.csv): offline circuit predictions, not hardware measurements and not the ideal 777 construction.

The data tables preserve the geometry and readouts without requiring a particular rendering. The private experiment archive and original circuit source are not included.
