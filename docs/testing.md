# Verification and validation

## Evidence status

| Item | Status |
|---|---|
| Team breadboard photo | Recovered from report |
| Nine amplifier quantities | Recovered, method unspecified |
| Historical bill of materials and netlist | Not available |
| Reconstructed DC bias and load models | Calculated by included script |
| Python checks | Executed on repository model |
| SPICE decks | Provided; simulator not available during preparation |
| New hardware validation / scope data | Not performed |

## Proposed validation protocol

| Test | Procedure | Acceptance / record |
|---|---|---|
| DC bias | Measure VB, VE, VC relative to common ground | Compare against reconstructed and archived figures; log instrument and uncertainty |
| Rectifier | Measure reservoir peak and ripple at known load | Record actual VAC and frequency; compare against estimated ripple |
| Load regulation | Start with high resistance; decrease in safe increments (e.g. 1 kΩ, 680 Ω, 560 Ω, 470 Ω) | Record DC rail and ripple, Zener current, resistor power and temperature; stop if limits exceeded |
| Gain | Use small sine input at midband, measure base/input and output amplitudes | Report input reference point, frequency, load, gain and inversion |
| Clipping | Increase input gradually under current limit | Record output swing before clipping; do not equate small-signal gain with swing |
| AC loading | Compare high-impedance probe with known RL,AC | Verify gain decreases with finite load |

A proposed nominal DC acceptance band is 9.5–10.5 V (±5%); this is a new test criterion, not an original requirement. The original screenshot states 10 V and does not specify a tolerance. The true minimum load is the smallest safe resistance that meets the specified voltage/ripple/temperature conditions across input variation. No original or new hardware pass/fail claim is made.

See [reported-results.csv](../data/reported-results.csv) and the generated analytical datasets in `data/`.
