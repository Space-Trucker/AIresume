# Magnetic ordering temperature: calibration on Ca2CrRuO6, prediction for Sr2CrRuO6

Exchange from 7 collinear configurations of the 20-atom cell (jfit.py), PBE+U (U_Cr = 3, U_Ru = 1.5 eV,
ortho-atomic, PAW). J S^2 per pair, > 0 antiferromagnetic. Classical Monte Carlo on the B-site lattice
(heis_mc.py, tc_run.py), T_C from Binder-cumulant crossings of L = 8/12 and 12/16, then T = T_classical (S+1)/S.

| System | J1 Cr-Ru | J2 Cr-Cr | J2 Ru-Ru | Antisite x | T_C, MC (K) | Measured (K) |
|---|---|---|---|---|---|---|
| Ca2CrRuO6 (relaxed P21/n, Cr-O-Ru 151 deg) | 23.2 | 0.9 | 3.8 | 0 | 457 | - |
| Ca2CrRuO6, antisite Cr-Cr/Ru-Ru NN = 0 | | | | 0.2 | 306 | 195 |
| Ca2CrRuO6, antisite Cr-Cr/Ru-Ru NN = J1 | | | | 0.2 | 504 | 195 |
| Sr2CrRuO6 (untilted, 180 deg) | 44.3 | 1.7 | 6.1 | 0 | 910 | not made ordered |

Crossings for the two size pairs agree within 7 K (ordered runs) and 24 K (x = 0.2, two disorder seeds).

Calibration: at this U the method overestimates the Ca2CrRuO6 T_C by a factor 1.6-2.6 (the range is the unknown
antisite coupling). Applying the same factor to ordered Sr2CrRuO6 gives **T_C ~ 350-580 K**: above room temperature
throughout the calibrated range. Independent check: disordered SrCr_xRu_(1-x)O3 orders at ~400 K (x = 0.4), up to 480 K.

Limits: the scaling assumes the overestimate transfers from 151 deg to 180 deg bonds at the same U. Cr2O3 shows that
DFT+U distorts the ratio of Cr couplings (no single U fits both neutron combinations, ../cr2o3/j_vs_U.txt).
The linear-response-U exchange runs (queued) test how much of the overestimate is the U.
