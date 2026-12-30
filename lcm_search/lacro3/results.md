# LaCrO3 photoemission test

Purpose: a free experiment for the Sr2CrRuO6 method question. In Sr2CrRuO6 the unipolar/bipolar verdict depends on
how deep each method puts the occupied Cr t2g band. The Hubbard-U methods (linear-response U_Cr = 5.11 eV, U+V) push
it down and give "bipolar"; PBE and HSE06 keep it at the valence-band top and give "unipolar". LaCrO3 has the same
Cr3+ t2g³ ion in a perovskite and a measured valence-band spectrum.

Setup: measured Pnma cell (Gupta et al.), atoms relaxed at PBE+U 3 eV (stopped at |F| 0.0025 Ry/Bohr, energy steps
< 1e-5 Ry). Relaxed Cr–O 1.984 Å (measured ~1.975 Å); Cr–O–Cr 155.6–157.5° (measured ~160–161°: PBE+U over-tilts by
3–5°). G-type AFM, norm-conserving PseudoDojo potentials, 100 Ry, k 4×4×3 (HSE06 k 2×2×2). Spectra from the
Kohn–Sham PDOS with Al Kα cross-sections (`pes_lacro3.py`, data `pes_lacro3.txt`, figure `pes_lacro3.png`).

Measured (Sarma et al. PRB 54, 1622 (1996); Zhang et al. PRB 91, 155129 (2015)): a resolved Cr 3d t2g peak C
at the top of the valence band, a non-bonding O 2p feature B ~1.7 eV deeper, and the main bonding O 2p feature A
~4.5 eV deeper than C. Optical gap ~3.4 eV.

| Method | Gap (eV) | C–B (meas. ~1.7) | C–A (meas. ~4.5) | Is C resolved? (XPS dip; 1.00 = shoulder only) | Cr 3d weight in top 2 eV |
|---|---|---|---|---|---|
| PBE | 1.53 | 2.46 | **4.56** | yes (0.01) | 52% |
| PBE+U, U = 3 eV | 2.83 | 1.30 | 3.49 | yes (0.55) | 42% |
| PBE+U, U = 5.11 eV (the Sr2CrRuO6 linear-response U) | **3.44** | — | ~4.1 | **no (1.00)** | 32% |
| HSE06 | 4.34 | **1.67** | 3.88 | yes (0.42) | 46% |

At U = 5.11 eV the O 2p maximum moves to 1.0 eV below the valence-band top and the Cr peak becomes a shoulder,
so B cannot be assigned (the automatic pick, 2.94 eV, is not meaningful there).

Mean absolute error of the two separations: HSE06 0.32 eV, PBE 0.41 eV, PBE+U 3 eV 0.71 eV; U = 5.11 eV fails the
qualitative test (no resolved Cr peak), so its B separation is undefined.

Reading:
- HSE06 reproduces the measured feature sequence best: C–B 1.67 eV vs 1.7 eV, C–A 0.6 eV short, Cr t2g peak resolved.
  Its gap is 0.9 eV too large, the same overshoot as in Cr2O3 (4.45 vs 3.4 eV).
- PBE gets C–A and a resolved Cr t2g peak, but B is 0.8 eV too deep and the gap is 1.9 eV too small.
- U = 5.11 eV, the value on which the Sr2CrRuO6 "bipolar" verdict rests, gets the gap but pulls the Cr t2g weight into
  the O 2p band and loses the resolved Cr peak, the clearest feature of the measured spectrum.
- For Sr2CrRuO6: the two methods that place Cr t2g where LaCrO3 measures it (HSE06, PBE) are the two that give a
  unipolar Sr2CrRuO6; the method that misplaces it gives bipolar. That is evidence, not proof, for the unipolar
  verdict. Caveats: one compound; Kohn–Sham peaks are not quasiparticle energies; the measured 3.4 eV is an optical
  (partly d–d) gap; the Cr2O3 test (../cr2o3) did not discriminate.
