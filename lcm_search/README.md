# Room-temperature compensated (LCM) magnetic semiconductor search

Candidates: the d3/d3 double perovskites Sr2CrOsO6 and Sr2CrRuO6 (Fm-3m, rock-salt B-site order).
Method: Quantum ESPRESSO 7.4.1, PBE+U (ortho-atomic), pslibrary 1.0.0 PAW, 10-atom cell, ecut 60/480 Ry.
Inputs are made by `make_inputs.py` and spin windows come from `analyze.py`. The raw outputs are in `runs/`.

## Results (Cr and B antiparallel, U_Cr = 3 eV)

| Compound | a (Å, relaxed) | U_B (eV) | Gap (eV) | Edges | Hole / electron window (eV) |
|---|---|---|---|---|---|
| Sr2CrOsO6 | 7.883 | 0.5 | 0.56 | bipolar | 1.14 / 1.16 |
| Sr2CrOsO6 | | 1.5 | 0.83 | bipolar | 0.92 / 1.10 |
| Sr2CrOsO6 | | 3.0 | 1.21 | bipolar | 0.63 / 1.01 |
| Sr2CrRuO6 | 7.852 | 0.5 | 0.57 | bipolar | 0.37 / 1.13 |
| Sr2CrRuO6 | | 1.5 | 0.79 | bipolar | 0.18 / 1.09 |
| Sr2CrRuO6 | | 3.0 | 1.02 | unipolar (marginal) | 0.08 / 1.02 |

- Without spin–orbit coupling (SOC), the net moment is 0.00 μB in both compounds.
- The ferrimagnetic state is about 270 meV per magnetic ion below the ferromagnetic state (U_B = 1.5). This is consistent with the measured T_C of 725 K for Sr2CrOsO6.
- With SOC (k = 6, U_B = 1.5), the residual net spin moment is −0.20 μB/f.u. for Os and −0.02 μB/f.u. for Ru. Orbital moments were not computed.

## Verdict
- Sr2CrOsO6 is a known, synthesized room-temperature compensated ferrimagnetic semiconductor (Das et al., PRB 77, 115101 (2008); Meetei et al., Sci. Rep. 5, 15010 (2015)).
  - Its band edges are bipolar.
  - SOC breaks the compensation.
- Sr2CrRuO6 stays nearly compensated under SOC.
  - Its edges are bipolar at U_B ≤ 1.5 and only marginally unipolar at U_B = 3.
  - Reported B-site antisite disorder is the main obstacle to making it.
- We found no new, robust, unipolar room-temperature LCM semiconductor.

## HSE06 check of Sr2CrRuO6 (not completed)
- k=4, nq=2: ran out of memory (about 14 GB) at the start of the exact-exchange step (`runs/Ru_FiM_hse_k4_OOM.out`).
- k=2, nq=2: memory held at 5.4 GB, but the first exact-exchange iteration did not finish within the 2-hour wall limit (`runs/Ru_FiM_hse_k2_timeout.out`).
  - The PBE+U control shows that k=2 reproduces the k=8 band edges to within 0.03 eV, so the grid was not the problem.
- Likely cause: exact exchange with PAW pseudopotentials (including 4s4p semicore states) is very expensive in QE on 4 CPUs.
  - A feasible route is norm-conserving pseudopotentials (SG15/PseudoDojo UPF) or a larger machine.
