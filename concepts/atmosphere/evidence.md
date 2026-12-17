# Evidence and Provenance Record: Atmosphere

- **Concept ID:** `aerospace.fundamentals.atmosphere`
- **Version:** `0.1.0`
- **Validation Level:** `L0`
- **License:** `NOASSERTION`
- **Status:** Draft-active; pending independent human scientific review and formal rights clearance.

## 1. Research Methodology

Authoritative metrological standards (BIPM SI Brochure 9th ed., CODATA 2022), observational Earth-science agencies (NOAA JetStream, NOAA Global Monitoring Laboratory, NASA NSSDCA), idealized standard models (U.S. Standard Atmosphere, 1976), and established textbooks (Wallace & Hobbs, OpenStax, Anderson & Bowden, FAA PHAK conceptual chapters) were audited for authorship, persistent identifiers, physical assumptions, and nonoperational scope alignment.

## 2. Major Claim-to-Source Mappings

| Scientific Claim | Source Key | Specific Location / Identifier | Relationship & Epistemic Category |
| :--- | :--- | :--- | :--- |
| Exact SI kelvin offset (273.15 K), Pa/hPa prefix, dimensionless unit one | `bipm2026_si_brochure` | 9th ed. V4.01, Sec. 2.2; DOI `10.59161/AUEZ1291` | Metrological standard definition |
| Exact SI molar gas constant $R = N_A k_B = 8.314462618\dots$ J mol⁻¹ K⁻¹ | `mohr2025_codata2022` | *Rev. Mod. Phys.* 97(2), 025002 (2025) | Fundamental physical constant reference |
| Five thermal layers, pause structure, latitudinal tropopause shift (6–20 km) | `noaa2026_layers` | NOAA JetStream "Layers of the Atmosphere" | Observational & educational agency synthesis |
| Dry-air composition (78.084% N₂, 20.946% O₂, 0.934% Ar), atmospheric mass 5.1 × 10¹⁸ kg, scale height ~8.5 km | `nasa_earth_factsheet_2024` | NASA NSSDCA Earth Fact Sheet | Empirical planetary dataset |
| Rising trace CO₂ (Mauna Loa Oct 2026: 426.69 ppm; Global Sep 2026: 425.14 ppm) | `noaa_gml_co2_2026` | NOAA GML Trends in CO₂ | Direct instrumental atmospheric observation |
| USSA 1976 reference sea-level constants (288.15 K, 101,325 Pa, 1.225 kg m⁻³) | `ussa1976` | `NASA-TM-X-74335` / `NOAA-S/T-76-1562` | Idealized static reference model |
| Hydrostatic balance $dP/dz = -\rho g$, ideal-gas law, scale height $H = R_{\mathrm{spec}}T/g$ | `wallace2006_atmospheric` | 2nd ed., Ch. 1 & Ch. 3 | Classical continuum physical derivation |
| Qualitative effects of pressure, temperature, and humidity on air density | `faa2023_phak`, `anderson2022_intro_flight` | PHAK Ch. 4; Intro to Flight 9th ed. | Nonoperational conceptual aerospace literacy |

## 3. Mathematical and Computational Verification

- **Dimensional Verification (PASS):** SymPy symbolic checks confirmed $[P/(\rho R_{\mathrm{spec}} T)] = 1$, $[(dP/dz)/(-\rho g)] = 1$, and $[R_{\mathrm{spec}} T / g] = \mathrm{L}$.
- **Independent Expected-Value Verification (PASS):** Exact manual arithmetic verified all 12 cases in `test_cases.json` (exact BIPM offsets, exact rational ratios 5/8 = 0.625 and 5/2 = 2.5, exact analytical $e^{-1} = 0.36787944117144233$, and boundary/invalid-input guards).
- **Execution Status:** `PASS` on prototype source execution (12/12 in Python 3.11.8 with double-call deterministic reproducibility check); post-repository-write CI execution remains `NOT RUN`.

## 4. Physical Assumptions, Coordinate/Unit Conventions, and Limitations

- **Coordinates & Units:** $+z$ upward; strict SI base/derived units (K, Pa, kg m⁻³, m) and explicit dimensionless ratios (`1`).
- **Numerical Limitations:** IEEE-754 double-precision floating-point arithmetic; `dimensionless_isothermal_pressure_ratio` caps `normalized_height <= 700.0` to prevent silent exponential underflow to zero.
- **Observed vs. Synthetic Data:** NOAA and NASA figures represent empirical Earth observations; all function tests in `examples.py` evaluate synthetic dimensionless ratios or canonical educational boundaries and are not newly acquired experimental evidence.
- **Educational vs. Operational Boundary:** Idealized dry isothermal and standard-atmosphere relations omit weather systems, humidity thermodynamics, non-hydrostatic storms, and rarefied upper-atmosphere kinetics; strictly unsuitable for operational aviation altimetry, flight planning, or weather decisions.
- **Remaining Uncertainties:** Upper-thermospheric density fluctuates strongly with solar EUV and geomagnetic activity, and real pause altitudes vary continuously with latitude and season.

## 5. Governance and Disclosure

- **AI-Generated Research Disclosure:** Synthesized with AI research assistance from verified external primary and textbook sources.
- **Pending Reviews:** Independent human scientific peer review and formal rights clearance remain deferred (`validation.level = "L0"`, `license = "NOASSERTION"`).
