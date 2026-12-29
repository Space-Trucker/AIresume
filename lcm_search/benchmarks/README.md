# Experimental benchmarks for the method calibration (collected 2026-12-29)

`benchmarks.json`: 59 published measurements gathered by four literature agents. An adversarial checker re-located
each source and returned a verdict per item (52 confirmed, 4 plausible, 3 corrected, 0 refuted). Each entry keeps
the citation, a verbatim quote or figure location and the access level (full text / abstract / secondhand).

Values used as calibration targets:

| Target | Measured | Source (verdict) | Used for |
|---|---|---|---|
| LaCrO3 Cr t2g peak / main O 2p peak / their separation | ~1.5 eV / ~6 eV below E_F; separation ~4.5 eV | Zhang et al., PRB 91, 155129 (2015) and Sarma et al., PRB 54, 1622 (1996) (both confirmed, full text) | Cr t2g depth (PES test) |
| LSDA error for that separation | Cr d feature ~0.9 eV too shallow relative to the main O 2p peak (spectra aligned on the main peak) | Sarma 1996 (corrected: relative, not absolute) | sign of the PBE error |
| Cr2O3 valence band | sharp, narrow Cr 3d peak split off by a (pseudo)gap from the O 2p band; Cr 3d at ~2 eV below E_F; gap 3.4 eV | Zimmermann 1996 / Park 1994 via Shi PRB 79, 104404 and Mo PRB 74, 165101 (confirmed, secondhand) | PES test |
| Cr2O3 exchange (J S^2 per pair, AFM > 0) | J1 33.87, J2 15.36, J3 0.35, J4 -0.08, J5 0.86 meV; T_N 308 K; classical MC x (S+1)/S gives 323 K | Samuelsen et al. 1970, restated in Alaei et al., Sci. Data 2025 (confirmed) | exchange benchmark; MC convention |
| Ca2CrRuO6 | P21/n, ~20% antisite, T_C ~195 K, T_comp ~180 K, 0.099 muB/f.u. | Solaiappan et al., J. Mater. Chem. C 13, 22384 (2025) (confirmed, abstract) | T_C calibration |
| Disordered SrCr_xRu_1-xO3 | AFM, T_N ~400 K at x = 0.4 (1.7 muB); order up to 480 K; all Cr-Cr, Cr-Ru, Ru-Ru couplings AFM; no Cr/Ru order at any x up to 10.5 GPa | Williams PRB 73, 104409 (2006); Rodgers Chem. Mater. 20, 4797 (2008) (confirmed) | T_C, ordering |
| Sr2CrOsO6 / Ca2CrOsO6 | T_C 725 (660) K / 490 K; order 80% / 76%; Cr-O-Os 170.8 / 153.2 deg | Krockenberger 2007; Morrow et al. (confirmed) | tilt effect on exchange |
| Sr2FeMoO6 order vs anneal T | S ~0.64 (900 C) to ~0.92 (1150 C); order-disorder T ~1800-2100 C | (confirmed) | ordering kinetics vs thermodynamics |
| Ru5+ exchange | Ba2YRuO6 J = 1.88 meV, T_N 36 K; Ca3LiRuO6 J1 = 2.1(5) meV | (confirmed) | Ru-Ru coupling scale |

The full per-item verdicts and evidence are in `benchmarks.json` (`verdicts`, matched by item index).
