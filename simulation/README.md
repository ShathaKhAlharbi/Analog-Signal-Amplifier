# SPICE models

Both decks are proposed reconstructions. They are not recovered original simulation files. Generic diode/transistor models are illustrative, not manufacturer-validated.

With ngspice installed, open each deck interactively (`ngspice simulation/amplifier.cir` or `ngspice simulation/regulator.cir`), run `run`, then inspect `setplot`, `print`, and `plot` as appropriate. For the amplifier, compare operating point voltages and plot `db(v(out)/v(b))` in the AC plot; the 10 kΩ load reduces gain. For the supply, inspect `v(raw)` and `v(rail)` in the transient plot and vary source amplitude or RL to study regulation.

The decks were prepared but not executed in the packaging environment. No SPICE output is presented as a completed simulation. The separate Python model is executable and was tested.
