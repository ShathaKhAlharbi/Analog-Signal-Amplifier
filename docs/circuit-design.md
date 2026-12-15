# Circuit design

## Original evidence

The assignment screenshot shows a transformer/bridge/filter/Zener example, connected conceptually to a common-emitter stage. The example values (36 V RMS, 75 Ω, 30 V Zener, 33 kΩ and 10 kΩ bias resistors, 3 kΩ collector resistor, 1 kΩ emitter resistor and 2N3904) are not verified as the team's final design. The course report provides nine amplifier quantities and a photo but no final schematic.

## Proposed reconstruction

![Reconstructed circuit](../images/diagrams/reconstructed-circuit.svg)

| Stage | Proposed choices | Rationale |
|---|---|---|
| Rectification | Isolated 12 V RMS, 50–60 Hz; four 1N4007 diodes | Full-wave charging of the reservoir capacitor |
| Filter | 2200 µF, 25 V | Reduce ripple at the regulator input |
| Regulation | 120 Ω, 2 W series resistor; nominal 10 V, 1 W Zener (e.g. 1N4740A) | Shunt regulation; check real Zener current and tolerance |
| Bias network | 31.6 kΩ / 10 kΩ | Reproduce the approximate original operating point with β = 150 |
| Amplifier | 2N3904 candidate; RC = 2.2 kΩ; RE = 1 kΩ | Reconstruct the reported bias and small-signal gain |
| Capacitors | CIN = COUT = 15 µF; CE = 100 µF | AC coupling and emitter bypass; proposed values inspired by the assignment example |

A resistor named RL,DC is connected from the regulated rail to ground. A separate RL,AC can be connected after the output coupling capacitor. The latter sees an AC waveform centered near zero, not a regulated 10 V DC output. A 10 V peak-to-peak signal across it would be a different requirement, not established by the available record. A finite AC load reduces gain and changes clipping limits.

The original example is not suitable for direct copying: its peak-current calculation is about 261 mA and would need detailed current, power and voltage-rating checks. The new supply uses isolated low-voltage AC and is only an analytical design candidate. For more precise 10 V regulation, consider a precision reference with a pass element or a suitable regulated supply, after checking dropout and current ratings.
