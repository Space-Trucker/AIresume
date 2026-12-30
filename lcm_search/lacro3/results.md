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
| HSE06 | pending | | | | |

At U = 5.11 eV the O 2p maximum moves to 1.0 eV below the valence-band top and the Cr peak becomes a shoulder,
so B cannot be assigned (the automatic pick, 2.94 eV, is not meaningful there).

Reading:
- No method fits everything. PBE gets the C–A width and a resolved Cr t2g peak but the gap is 1.9 eV too small.
  U = 5.11 eV gets the gap but loses the resolved Cr t2g peak, which is the clearest feature of the measured spectrum.
  U = 3 eV is in between.
- For the Sr2CrRuO6 question: the U value the bipolar verdict rests on (5.11 eV on Cr) visibly over-binds the Cr
  t2g band in a compound where its position is measured. That is evidence, not proof, that the linear-response
  U_Cr is too large for the Cr t2g position, and so weighs toward the unipolar camp. Caveats: one compound; the
  measured gap is a ~3.4 eV optical (partly d–d) gap; Kohn–Sham peak positions are not quasiparticle energies.
