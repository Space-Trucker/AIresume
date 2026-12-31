# Cr/Ru order-disorder in Sr2CrRuO6, calibrated on Sr2FeMoO6

Free experiment: Shimada et al., Chem. Mater. 15, 4494 (2003) measured equilibrium Fe/Mo order in Sr2FeMoO6,
S = 0.915 at 1200 C and 0.83 at 1300 C. Model: nearest-neighbour Ising on the B sites (ising_sc.py), J = dE_swap/16
in the 40-atom cell; same cell, settings (PBE+U 3/1.5, NC 90 Ry) and mapping for both compounds (calibrate.py,
calibrate.txt).

| Swap energy (one B pair in 40 atoms) | Sr2FeMoO6 | Sr2CrRuO6 | ratio SCRO/SFMO |
|---|---|---|---|
| unrelaxed | 1.435 eV | 1.304 eV | 0.91 |
| relaxed | 0.306 eV (|F| 0.007 Ry/Bohr, last steps < 0.01 eV) | 0.955 eV | 3.1 |

- Unrelaxed basis: calibrated Sr2CrRuO6 order-disorder temperature 1450-1570 C; S = 0.80-0.86 at 1200 C.
- Relaxed basis: calibration factor 1.9-2.0 and T_od > 5000 C (above melting): an over-extrapolation, not a number to quote.
- Both bases agree on the direction: Sr2CrRuO6 is predicted to order at least as readily as Sr2FeMoO6, which is
  routinely made with S > 0.9.

Reading: the swap energy does not explain why Sr2CrRuO6 is reported only disordered. Remaining explanations:
(1) the real valence is closer to Cr4+/Ru4+ than the Cr3+/Ru5+ this DFT state carries (no charge driving force);
(2) the disorder is kinetic/synthesis-related (then a long low-temperature anneal is a concrete test);
(3) the model is too crude (25% antisites in one cell; relaxation responses differ threefold between compounds).
The Sr2FeMoO6 swap relaxes far more (Fe on the Mo site couples antiparallel, -3.8 uB; total moment 16 -> 10 uB).
