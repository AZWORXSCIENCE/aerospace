# Evidence and Provenance Record: Orbital Mechanics

- **Concept ID:** `aerospace.fundamentals.orbital-mechanics`
- **Version:** `0.1.0`
- **Validation Level:** `L0`
- **License:** `NOASSERTION`
- **Status:** Draft-active; pending independent human scientific review and formal rights clearance.

## 1. Research Methodology

Two-body gravitational derivations, fundamental astronomical constants, and natural orbital observations were verified from CODATA 2022 (Mohr et al. 2025), IAU 2015 Resolution B3, NASA NSSDCA Earth and Moon Fact Sheets, Murray & Dermott (1999), Taylor (2005), Curtis (2020 Ch. 2), Bate et al. (2020 Ch. 1), MIT OCW 16.07, and OpenStax Astronomy 2e / University Physics Vol. 1.

## 2. Major Claim-to-Source Mappings

| Scientific Claim | Source Key | Specific Location / Identifier | Relationship & Epistemic Category |
| :--- | :--- | :--- | :--- |
| CODATA 2022 $G = 6.67430(15) \times 10^{-11}$ m³ kg⁻¹ s⁻² (22 ppm) | `mohr2025_codata2022` | *Rev. Mod. Phys.* 97(2), 025002 (2025) | Empirical metrology adjustment |
| Nominal $(GM)_\odot^{\mathrm{N}} = 1.3271244 \times 10^{20}$ and $(GM)_{\mathrm{E}}^{\mathrm{N}} = 3.986004 \times 10^{14}$ m³ s⁻² | `iau2015_resb3` | IAU 2015 Res. B3; arXiv:1510.07674 | Astronomical conversion standard |
| Two-body reduction, Kepler's three laws, vis-viva, energy & angular momentum integrals | `taylor2005_mechanics`, `curtis2020_orbital`, `bate2020_astrodynamics`, `murray1999_ssd` | Taylor Ch. 8; Curtis Ch. 2; Bate Ch. 1; Murray Ch. 1–2 | Classical analytical derivation |
| Observed Earth heliocentric & Moon geocentric orbital elements | `nasa_earth_factsheet_2024`, `nasa_moon_factsheet_2024` | NASA NSSDCA Fact Sheets | Empirical astronomical ephemeris summary |
| Mercury ~43 arcsec/century relativistic perihelion advance beyond Newtonian perturbations | `openstax_astronomy2e_2022`, `murray1999_ssd` | Astronomy 2e Ch. 3 & Ch. 24 | Observational limit of Newtonian gravity |

## 3. Mathematical and Computational Verification

- **Dimensional Verification (PASS):** SymPy checks confirmed $[\sqrt{a^3/\mu}] = \mathrm{T}$, $[\sqrt{\mu/r}] = \mathrm{L\,T^{-1}}$, $[(\mu/a)/v^2] = 1$, and $[\sqrt{\mu a}/(rv)] = 1$.
- **Independent Expected-Value Verification (PASS):** Exact radicals ($2\sqrt{2}$, $4\sqrt{2}$), exact 3-4-5 ellipse ($a=5, e=0.6 \implies b=4, p=3.2$), exact area-rate invariant $A_{\mathrm{ellipse}}/T = h/2 = 2\sqrt{2}$ (residual 0.00), and circular/unbound boundary tests justified all 12 cases in `test_cases.json`.
- **Execution Status:** `PASS` on prototype source execution (12/12 in Python 3.11.8 with double-call determinism check); post-repository-write CI execution remains `NOT RUN`.

## 4. Physical Assumptions, Coordinate/Unit Conventions, and Limitations

- **Coordinates & Units:** Primary-centered non-rotating frame; true anomaly $\nu$ in radians from periapsis; coherent SI or normalized celestial units.
- **Numerical Limitations:** Standard IEEE-754 double precision; strict domain validation rejects $e \ge 1$ (parabolic/hyperbolic), $a \le 0$, $\mu \le 0$, and $r \ge 2a$ to avoid negative radicands or division by zero.
- **Observed vs. Synthetic Data:** NASA NSSDCA Earth and Moon parameters are empirical astronomical observations; `examples.py` test cases use synthetic normalized celestial parameters.
- **Educational vs. Operational Boundary:** Strictly excludes spacecraft launch trajectories, orbital transfers, escape/injection maneuvers, targeting, guidance, navigation, and operational mission design.
- **Remaining Uncertainties:** Laboratory determinations of $G$ still carry 22 ppm relative standard uncertainty (far wider than electromagnetic constants), and multi-body solar-system evolution exhibits long-term dynamical chaos beyond analytical two-body orbits.

## 5. Governance and Disclosure

- **AI-Generated Research Disclosure:** Synthesized with AI research assistance from verified astronomical and classical mechanics literature.
- **Pending Reviews:** Independent human scientific review and formal rights clearance remain deferred (`L0`, `NOASSERTION`).
