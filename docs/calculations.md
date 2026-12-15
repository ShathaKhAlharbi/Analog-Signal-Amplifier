# Engineering calculations

## 1. Reconstructing the reported operating point

Using the values in the archived report:

| Quantity | Equation | Result |
|---|---|---:|
| VBE | VB − VE | 0.70 V |
| VCE | VC − VE | 4.78 V |
| RE (assuming resistor to ground) | VE / IE | 1.00 kΩ |
| IC | IE × β/(β+1) | 1.619 mA |
| IB | IE/(β+1) | 10.79 µA |
| re | 25 mV / IE | 15.34 Ω |
| RC (assuming VCC = 10 V) | (VCC − VC)/IC | 2.22 kΩ |
| Unloaded approximate gain | −2200/re | −143.4 V/V |

The gain is a midband approximation with the emitter bypassed, output resistance of the transistor ignored, and no significant AC load. For finite AC load, Av ≈ −(RC || RL,AC)/re. The reported gain is not proof of a large output swing.

## 2. Proposed bias divider

Use VCC = 10 V, R1 = 31.6 kΩ, R2 = 10 kΩ, RC = 2.2 kΩ, RE = 1 kΩ, β = 150, VBE = 0.7 V, and VT = 25 mV.

VTH = VCC × R2/(R1+R2); RTH = R1 || R2.

IB = (VTH − VBE)/(RTH + (β+1)RE); IE = (β+1)IB; IC = βIB.

VB = VBE + IE RE; VC = VCC − IC RC.

Zin ≈ RTH || (β VT/IC), and Zout ≈ RC. Rail current is IC + (VCC − VB)/R1 (do not double count base current).

The script computes the reconstructed values and compares them with the archived data in [summary.md](../data/summary.md). This model assumes a constant VBE and β; actual devices vary.

## 3. Proposed 10 V regulator

Assumptions: nominal 12 V RMS secondary, ±10% secondary-voltage variation including assumed supply variation, 50 Hz worst-case ripple frequency input, bridge drop 1.4 V, C = 2200 µF, Rs = 120 Ω, ideal VZ = 10 V, minimum design Zener current 5 mA. The latter is an illustrative reserve, not a guaranteed regulating point for a particular diode.

VPK = √2 VAC − 1.4. Use the high-line peak shunt current to bound approximate capacitor ripple: ΔV = IS,max/(2fC). Then VVALLEY,min = VPK,min − ΔV and IS,min = (VVALLEY,min − VZ)/Rs.

With the amplifier sharing the rail, IL,max = IS,min − IZ,min − IAMP. Therefore RL,DC,min = VZ/IL,max. Without the amplifier, omit IAMP. Worst-case approximate no-load Zener power = VZ × IS,max; resistor power = IS,max² × Rs.

The [generated calculation summary](../data/summary.md) provides numeric values. A candidate 470 Ω load is selected above the nominal calculated threshold. This is not a guaranteed minimum for the historical hardware. Real tolerances (including Zener voltage and knee behavior, capacitor ESR/capacitance, diode drop and AC source impedance), transient charging current, temperature and power derating require further checks. A 1 W Zener and 2 W resistor are preliminary choices, not certified ratings.

## 4. Why the example cannot be used unchanged

The screenshot's example calculates 36√2 ≈ 50.9 V, rectified peak ≈ 49.5 V, and a series current of about 261 mA using a 30 V Zener and 75 Ω resistor. This is a peak approximation, not a proven safe operating condition, and the example does not establish the team's 10 V circuit.
