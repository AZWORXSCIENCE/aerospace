# Evidence and Provenance Record: Flight Forces

- **Concept ID:** `aerospace.fundamentals.flight-forces`
- **Version:** `0.1.0`
- **Validation Level:** `L0`
- **License:** `NOASSERTION`
- **Status:** Draft-active; pending independent human scientific review and formal rights clearance.

## 1. Research Methodology

Newtonian vector mechanics and conceptual flight-force definitions were cross-checked across NASA Glenn Research Center educational guides, FAA PHAK Chapter 5 (nonoperational definitions), classical mechanics textbooks (Taylor 2005, OpenStax University Physics Vol. 1), MIT OCW 16.07 Dynamics, and aerospace texts (Anderson & Bowden 2022, Anderson & Cadou 2024, Nelson 1998).

## 2. Major Claim-to-Source Mappings

| Scientific Claim | Source Key | Specific Location / Identifier | Relationship & Epistemic Category |
| :--- | :--- | :--- | :--- |
| Four-force definitions, relative airflow alignment, and glider three-force balance | `nasa_grc_bga_2024`, `faa2023_phak` | NASA GRC Four Forces; PHAK Ch. 5 | Conceptual educational model |
| Newton's first/second laws, vector addition, mass vs. weight ($W = mg$) | `openstax_up1_2016`, `taylor2005_mechanics` | OpenStax Ch. 2 & 5; Taylor Ch. 1 | Fundamental classical mechanics laws |
| SI force unit N = kg m s⁻² and dimensionless unit one | `bipm2026_si_brochure` | 9th ed. V4.01 | Metrological standard |
| Limitations of point-mass four-force diagrams (omission of moments and 6-DOF dynamics) | `nelson1998_stability`, `mit_ocw_1607_2009` | Nelson Ch. 1–2; MIT 16.07 | Rigid-body dynamical modeling critique |

## 3. Mathematical and Computational Verification

- **Independent Expected-Value Verification (PASS):** Exact hand arithmetic (Pythagorean triple 3-4-5, exact trigonometric values at 60° and 90°, $\sqrt{0.13}$, exact cancellation $0.25 - 0.25 = 0$) justified all 12 test cases in `test_cases.json`.
- **Execution Status:** `PASS` on prototype source execution (12/12 in Python 3.11.8 with double-call determinism check); post-repository-write CI execution remains `NOT RUN`.

## 4. Physical Assumptions, Coordinate/Unit Conventions, and Limitations

- **Coordinates & Units:** $+x$ forward (opposite to level relative airflow), $+y$ upward; angles counterclockwise from $+x$. All vector quantities in `examples.py` are abstract dimensionless classroom symbols (`1`).
- **Numerical Limitations:** Standard IEEE-754 double precision (`math.hypot` prevents intermediate overflow; `cos(90°)` carries ~6.12 × 10⁻¹⁷ radian rounding accommodated by `abs_tol = 1e-12`); vector sums bounded to at most 1,000 entries.
- **Observed vs. Synthetic Data:** All computational inputs are synthetic dimensionless vectors; no operational aircraft flight-test data is simulated or claimed.
- **Educational vs. Operational Boundary:** Strictly excludes thrust sizing, performance tables, stall speeds, takeoff/landing distances, load factors, and propulsion specifications.
- **Remaining Uncertainties:** Point-mass four-force idealizations do not determine rotational trim, aeroelastic loads, or unsteady turbulent flight behavior.

## 5. Governance and Disclosure

- **AI-Generated Research Disclosure:** Synthesized with AI research assistance from verified classical mechanics and aerospace sources.
- **Pending Reviews:** Independent human scientific review and formal rights clearance remain deferred (`L0`, `NOASSERTION`).
