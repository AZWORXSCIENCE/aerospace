# Evidence and Provenance Record: Aerodynamics

- **Concept ID:** `aerospace.fundamentals.aerodynamics`
- **Version:** `0.1.0`
- **Validation Level:** `L0`
- **License:** `NOASSERTION`
- **Status:** Draft-active; pending independent human scientific review and formal rights clearance.

## 1. Research Methodology

Fluid-mechanics principles were verified across original primary literature (Reynolds 1883, Prandtl 1904/1928, Babinsky 2003), authoritative aerospace textbooks (Anderson & Cadou 2024, Anderson & Bowden 2022, OpenStax University Physics Vol. 1), MIT OpenCourseWare (16.100), and NASA Glenn Research Center educational guides.

## 2. Major Claim-to-Source Mappings

| Scientific Claim | Source Key | Specific Location / Identifier | Relationship & Epistemic Category |
| :--- | :--- | :--- | :--- |
| Laminar vs. turbulent pipe-flow transition governed by $\rho V L/\mu$ | `reynolds1883_sinuous` | *Phil. Trans. R. Soc. Lond.* 174, 935–982; DOI `10.1098/rstl.1883.0029` | Original experimental discovery |
| Thin viscous boundary layers and pressure-gradient flow separation | `prandtl1928_boundary_layer` | `NACA-TM-452` (1928 translation of 1904 paper) | Original theoretical formulation |
| Refutation of equal-transit-time lift myth; streamline curvature pressure gradient | `babinsky2003_wings`, `nasa_grc_bga_2024` | *Phys. Educ.* 38(6), 497–503; NASA GRC Incorrect Lift Theory | Peer-reviewed physics pedagogy & visualization |
| Equivalence of Bernoulli pressure integration and Newtonian momentum deflection | `nasa_grc_bga_2024`, `anderson2024_aerodynamics` | NASA GRC Bernoulli & Newton; Anderson 7th ed. Part 1–2 | Classical continuum fluid mechanics |
| Isentropic compressibility relation $d\rho/\rho = -M^2 dV/V$ and $M = 0.3$ boundary | `nasa_grc_bga_2024`, `anderson2024_aerodynamics` | NASA GRC Role of Mach Number; Anderson 7th ed. Part 3 | Idealized gas-dynamics derivation |
| Modeling hierarchy and aerodynamic model applicability limits | `mit_ocw_16100_2005`, `openstax_up1_2016` | MIT 16.100 Syllabus & Lecture 1; OpenStax Ch. 14 | University curriculum synthesis |

## 3. Mathematical and Computational Verification

- **Dimensional Verification (PASS):** SymPy checks confirmed $[\rho V L / \mu] = 1$, $[\rho V^2 / p] = 1$, and $[V/a] = 1$.
- **Independent Expected-Value Verification (PASS):** Exact manual ratios verified all 12 cases in `test_cases.json`, including stagnation invariant $C_p(0) = +1$, $C_p(1.5) = -1.25$, $\mathrm{Re} = 300{,}000$, $M = 0.2$, and transit-time ratio $1.05/1.40 = 0.75 < 1$.
- **Execution Status:** `PASS` on prototype source execution (12/12 in Python 3.11.8 with determinism check); post-repository-write CI execution remains `NOT RUN`.

## 4. Physical Assumptions, Coordinate/Unit Conventions, and Limitations

- **Coordinates & Units:** Streamwise coordinate $+s$ downstream; coherent SI units (Pa, kg m⁻³, m s⁻¹, Pa s) and dimensionless numbers ($\mathrm{Re}$, $M$, $C_p$).
- **Numerical Limitations:** Standard IEEE-754 double precision; algebraic ratios require strictly positive denominators (`area_ratio`, `density`, `characteristic_length`, `dynamic_viscosity`, `speed_of_sound`) enforced via explicit validation.
- **Observed vs. Synthetic Data:** Reynolds' pipe-dye experiments and Babinsky's smoke visualizations are cited empirical findings; computational tests in `examples.py` evaluate synthetic dimensionless parameters only.
- **Educational vs. Operational Boundary:** Inviscid Bernoulli relations fail in viscous boundary layers, separated wakes, and shocks. Strictly nonoperational: excludes airfoil design, wing optimization, wind-tunnel construction, propulsion, and aircraft fabrication.
- **Remaining Uncertainties:** Laminar-to-turbulent transition in general 3D geometries depends sensitively on surface roughness, inflow disturbances, and nonlinear instabilities not captured by any single critical Reynolds number.

## 5. Governance and Disclosure

- **AI-Generated Research Disclosure:** Synthesized with AI research assistance from verified scientific literature.
- **Pending Reviews:** Independent human scientific review and formal rights clearance remain deferred (`L0`, `NOASSERTION`).
