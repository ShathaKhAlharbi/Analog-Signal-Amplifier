# Hardware implementation

![Original team breadboard](../images/hardware/breadboard-prototype.jpg)

The photograph on page 2 of the original report shows a populated solderless breadboard mounted on a laboratory electronics trainer, with resistors, electrolytic capacitors and jumper wiring. This reduced-resolution preview is historical evidence of assembly, not a complete connectivity or part-value record.

## Suggested re-build (new design, not historical procedure)

1. Use a current-limited 10 V bench DC supply to build and verify the amplifier independently. Confirm transistor pinout from its actual datasheet and check the DC bias before connecting a signal source.
2. Assemble the rectifier and filter using only an isolated low-voltage AC laboratory source. Observe electrolytic capacitor polarity and verify diode orientation and component voltage ratings.
3. Connect the series resistor and reverse-biased Zener. Test the DC rail with a high-resistance load before gradually reducing load resistance while monitoring current and component temperature.
4. Connect the verified amplifier to the regulated rail, then test a small sinusoidal input with an oscilloscope and high-impedance probe. Begin with a few millivolts at 1 kHz to avoid clipping.

Do not connect a breadboard to mains voltage. Do not reproduce the higher-voltage assignment example without qualified supervision and suitable equipment. Discharge capacitors before handling and use current limiting. This repository does not certify the proposed circuit for unattended operation.
