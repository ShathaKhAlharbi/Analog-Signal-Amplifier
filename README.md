# Analog Electronics — 10 V Power Supply & BJT Amplifier

![COE 213](https://img.shields.io/badge/COE%20213-Electronics-264653) ![Hardware](https://img.shields.io/badge/Hardware-Breadboard-2A9D8F) ![Analysis](https://img.shields.io/badge/Analysis-Python%20%7C%20SPICE-457B9D)

**· COE 213 Final Course Project · Team project**

Design and analysis of a regulated DC supply and a voltage-divider-biased common-emitter amplifier. This repository preserves the surviving course-project results and breadboard photograph, and extends them with a reproducible, retrospective circuit reconstruction and load-regulation study.

![Functional architecture](images/diagrams/architecture.svg)

[Hardware photograph](docs/hardware-gallery.md) · [Circuit design](docs/circuit-design.md) · [Calculations](docs/calculations.md) · [Simulation](simulation/)

## Overview

The surviving assignment excerpt requests a nominal 10 V across a load resistor, calculation of the minimum load resistance, and circuit improvements. Its example pairs a rectified and regulated supply with a common-emitter amplifier. The exact final schematic was not preserved in the available material.

The reconstructed design uses an isolated low-voltage AC source, full-wave rectification, a reservoir capacitor and a Zener shunt regulator to provide a nominal 10 V rail. The amplifier uses a bypassed emitter resistor and capacitive signal coupling. The supply load and the AC output load are distinct nodes.

## Recovered project results

| Parameter | Reported value |
|:--|--:|
| Base voltage, VB | 2.33 V |
| Emitter voltage, VE | 1.63 V |
| Collector voltage, VC | 6.41 V |
| Emitter current, IE | 1.63 mA |
| Current gain, β | 150 |
| Small-signal emitter resistance, re | 15.34 Ω |
| Voltage gain, Av | −143.4 V/V |
| Input impedance, Zin | ≈ 1.75 kΩ |
| Output impedance, Zout | ≈ 2.2 kΩ |

*Source: original COE 213 report, page 2. The report does not identify which numbers were measured, simulated or calculated; all are preserved as reported, not independently verified measurements.*

## Circuit reconstruction

![Proposed circuit schematic](images/diagrams/reconstructed-circuit.svg)

[Open the full vector schematic](images/diagrams/reconstructed-circuit.svg)

The schematic is a **new engineering reconstruction**, not a recovered original schematic. The amplifier values were selected to approximate the archived bias and gain. The supply values are a new, low-voltage design example, not historical component values. See [design rationale](docs/circuit-design.md) and [component inventory](hardware/bom.csv).

### Amplifier analysis

The reported voltages imply a base-emitter drop of 0.70 V and a collector-emitter voltage of 4.78 V. The reported emitter current supports a 1 kΩ emitter resistor under the assumed topology. With a nominal 10 V rail, a 2.2 kΩ collector resistor is consistent with the bias and unloaded midband gain.

![Calculated load versus gain](images/results/amplifier-loading.svg)

*Analytical model, rendered from the same equations as the included Python script. Not oscilloscope data.*

### Supply and minimum load

A proposed 12 V RMS isolated secondary, 2,200 µF filter, 120 Ω series resistor and nominal 10 V Zener provide a tractable load-regulation example. Under the documented idealized worst-case assumptions, the extra DC load must be approximately **432.3 Ω or greater** with the amplifier attached; **470 Ω** is a candidate standard value. Real Zener tolerance, knee current, temperature, source regulation and ripple must be verified before treating this as a hardware specification.

![Calculated regulator load sweep](images/results/regulator-loading.svg)

*Nominal analytical approximation; not a measured or SPICE-generated trace.*

## Physical prototype

The [original breadboard photograph](docs/hardware-gallery.md) documents the laboratory implementation, including the discrete components and trainer. The photograph is kept separate from the reconstructed schematic so that the two are not mistaken for the same verified circuit.

## Reproduce the analysis

```bash
python -m pip install -r requirements.txt
python analysis/analyze.py
python -m unittest discover -s analysis -p 'test_*.py'
```

The script regenerates the calculation summary, load-sweep CSVs and PNG figures. The SVG figures are equivalent analytical visualizations. Separate [ngspice decks](simulation/) are provided for future simulation; they have not been executed or compared with the original prototype.

## Repository guide

| Path | Description |
|:--|:--|
| [docs/circuit-design.md](docs/circuit-design.md) | Topology, assumptions and design decisions |
| [docs/calculations.md](docs/calculations.md) | Archived-result reconstruction and load calculation |
| [docs/implementation.md](docs/implementation.md) | Hardware photograph, assembly guidance and safety |
| [docs/testing.md](docs/testing.md) | Evidence, test procedure and validation status |
| [docs/references.md](docs/references.md) | External technical sources and credited reference diagrams |
| [hardware/bom.csv](hardware/bom.csv) | Historical evidence versus proposed component selections |
| [data/](data/) | Archived report values and analytical datasets |
| [analysis/](analysis/) | Reproducible numerical model and tests |
| [simulation/](simulation/) | Proposed SPICE circuits and run instructions |

## Project provenance

This was a team-based electronics course project. The available archive supports the existence of a physical prototype and the reported results. The original final netlist, actual bill of materials, raw instrument traces and achievement of the 10 V requirement are not established. All new calculations, diagrams and proposed parts are explicitly identified as retrospective work. The source report's student IDs and meeting screenshot are excluded from the shareable package. See [references and image credits](docs/references.md).
