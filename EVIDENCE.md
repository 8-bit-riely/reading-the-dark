# Evidence and scope

## Archived hardware observations

The pooled observations below used the stratum where the two selected controls were high and the other three were low. Four matched blocks were included. Cutting the selected connection brightened the target in all four matched blocks. These are observations of the target readout at the circuit endpoint.

| Submitted circuit | Target high | Total in stratum |
|---|---:|---:|
| Intact | 12 | 128 |
| Selected connection removed | 113 | 125 |
| Neighboring connection removed | 5 | 121 |

The release deliberately omits shot strings, job receipts, compiled placement, machine and provider details, and original private circuit source. These aggregate observations are not independently re-decodable from this release. They do not by themselves establish the intermediate phase or identify a uniquely quantum mechanism.

## Ideal replay of the mechanism

A phase tag was inserted on the target after the selected gate and before the next target rotation. These values concern the same both-high control stratum but are predictions from an offline circuit replay, not hardware frequencies.

| Phase tag | Early target X expectation | Early Z=1 | Z=1 after next rotation |
|---:|---:|---:|---:|
| 0° | −0.96315 | 63.4488% | 1.8427% |
| 45° | −0.68105 | 63.4488% | 15.9476% |
| 90° | 0 | 63.4488% | 50.0000% |
| 135° | +0.68105 | 63.4488% | 84.0524% |
| 180° | +0.96315 | 63.4488% | 98.1573% |

The 45° replay was predicted from the 0° and 90° readouts and the known following rotation, then checked against exact simulation. This check covered all 32 control patterns in the ideal replay. Averaging equal 0° and 180° tagged arms leaves the early Z probabilities unchanged and sends the next Z readout to 50% in this stratum. The aggregate replay table is separate from the standalone 777 model tested by verify.py.

Neither the controlled phase transition nor the full eight-face construction was directly measured in the archived shots.

## Archived selective response across the four input conditions

All entries below are high target counts divided by the number of shots in that stratum. “Other” is the second control used to test whether the selected connection's effect reverses. The three controls not shown were low. The neighboring cut refers to a separate connection.

| High controls | Intact | Selected cut | Neighboring cut |
|---|---:|---:|---:|
| Neither | 267/2521 | 229/2567 | 210/2578 |
| Selected only | 236/258 | 22/233 | 228/241 |
| Other only | 1245/1379 | 1341/1433 | 1363/1463 |
| Both | 12/128 | 113/125 | 5/121 |

In the intact circuit, adding the selected control changed the high-target rate by +80.88 percentage points with the other control low, and −80.91 points with it high. After the selected cut the corresponding changes were +0.52 and −3.18 points. The neighboring cut retained the reversal. The strata describe recorded control outcomes; this is not a claim about unmeasured within-shot phase or compiled gate placement.

## Additional matched comparison and later replay readout

The combined cut (both selected and neighboring connections removed) yielded 161/2534, 13/233, 1301/1380 and 132/137 high-target counts in the same order as the table above. It is included with the other arms in [the aggregate counts](data/hardware-endpoints.csv).

The ideal replay also tracked the final circuit result. For phase tags 0°, 45°, 90°, 135° and 180°, the final Z=1 probabilities were approximately 0.8594%, 14.9114%, 48.8360%, 82.7606% and 96.8126%. The 50% value at 90° in the earlier table refers to the next rotation, not the final readout. Both stages are kept in [the replay table](data/ideal-phase-replay.csv).
