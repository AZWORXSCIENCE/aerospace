# Evidence and Provenance Record: Satellite Motion

- **Concept ID:** `aerospace.fundamentals.satellite-motion`
- **Version:** `0.1.0`
- **Validation Level:** `L0`
- **License:** `NOASSERTION`
- **Status:** Draft-active; pending independent human scientific review and formal rights clearance.

## 1. Research Methodology

Natural satellite dynamics, tidal evolution, orbital resonance, civilian Earth-observation and space-astronomy missions, and orbital-debris sustainability were verified from NASA NSSDCA Fact Sheets (Earth, Moon, Jovian satellites), ILRS Lunar Laser Ranging summaries, Murray & Dermott (1999), Curtis (2020 Ch. 4 & 10), OpenStax Astronomy 2e, Kessler & Cour-Palais (1978), ESA Annual Space Environment Report 2026 and DISCOSweb statistics, IADC Space Debris Mitigation Guidelines Rev. 4 (2025), ESA Copernicus, and NASA Earthdata, Hubble, and Webb official pages.

## 2. Major Claim-to-Source Mappings

| Scientific Claim | Source Key | Specific Location / Identifier | Relationship & Epistemic Category |
| :--- | :--- | :--- | :--- |
| Galilean satellite elements verifying Kepler scaling & Io–Europa–Ganymede 4:2:1 Laplace resonance ($\Delta \approx -1.41 \times 10^{-7}$) | `nasa_jovian_sats_2023`, `murray1999_ssd` | NASA NSSDCA Jovian Satellite Fact Sheet (Dec 2023); Murray Ch. 8 | Empirical ephemeris & celestial mechanics |
| Moon synchronous rotation (655.720 hr = 27.3217 d) and ~3.8 cm/yr tidal recession | `nasa_moon_factsheet_2024`, `ilrs_lunar_2026` | NASA Moon Fact Sheet (Jan 2024); ILRS Lunar Science | Empirical observation & laser ranging |
| 3D orbital inclination classification & unit angular-momentum normal vector $\hat{h}$ | `curtis2020_orbital`, `murray1999_ssd` | Curtis Ch. 4; Murray Ch. 2 | Exact 3D celestial coordinate geometry |
| Civilian Earth observation (Landsat since 1972, Copernicus Sentinels) & space astronomy (Hubble LEO, Webb ~1.5M km) | `nasa_earthdata_2026`, `esa_copernicus_2026`, `nasa_hubble_2026`, `nasa_webb_2026` | Official NASA & ESA mission portals | Institutional civilian science records |
| Collisional debris cascades (Kessler syndrome), ESA 2026 statistics (>300 launches, >4,000 payloads in 2025; DISCOSweb MASTER ~11,300 active payloads, 1.5M 1–10 cm, 230M 1 mm–1 cm), and IADC disposal guidelines | `kessler1978_debris`, `esa2026_space_env`, `iadc2025_mitigation` | *JGR* 83(A6), 2637–2646; ESA 10th ed. 2026 / DISCOSweb; UN `AC105/C.1/2025/CRP.9` | Peer-reviewed model, empirical/modeled agency assessment & international guideline |

## 3. Mathematical and Computational Verification

- **Independent Expected-Value Verification (PASS):** Exact fractional powers ($4^{3/2} = 8$, $8^{2/3} = 4$), exact unit-vector values ($\hat{h}(90^\circ, 90^\circ) = (1, 0, 0)$), exact synodic arithmetic ($12/4 = 3$), exact synthetic Laplace identity ($1 - 3/2 + 2/4 = 0$), and independent arithmetic on NASA NSSDCA Galilean periods verified all 12 cases in `test_cases.json`.
- **Execution Status:** `PASS` on prototype source execution (12/12 in Python 3.11.8 with double-call determinism check); post-repository-write CI execution remains `NOT RUN`.

## 4. Physical Assumptions, Coordinate/Unit Conventions, and Limitations

- **Coordinates & Units:** Inertial primary-centered equatorial frame; inclination $i \in [0^\circ, 180^\circ]$; mean motion in rad time⁻¹; unit normal $\hat{h}$ dimensionless (`1`).
- **Numerical Limitations:** Standard IEEE-754 double precision; strict domain guards enforce $T_{\mathrm{in}} < T_{\mathrm{out}}$ to prevent zero division in synodic periods and $0 \le i \le 180^\circ$ for inclination geometry.
- **Observed vs. Synthetic Data:** NASA NSSDCA natural moon values and ESA space-environment statistics represent empirical observations and agency environment models; synthetic inputs in `examples.py` verify geometric and scaling identities only.
- **Educational vs. Operational Boundary:** Strictly excludes real-time artificial satellite tracking, ephemeris propagation, ground-track computation, collision avoidance, interception, deployment procedures, and spacecraft guidance/navigation.
- **Remaining Uncertainties:** Uncatalogued small debris populations (<10 cm) depend on statistical radar/in-situ sampling models (such as ESA MASTER) whose totals shift rapidly with constellation deployment and breakup events.

## 5. Governance and Disclosure

- **AI-Generated Research Disclosure:** Synthesized with AI research assistance from verified astronomical and space-agency publications.
- **Pending Reviews:** Independent human scientific review and formal rights clearance remain deferred (`L0`, `NOASSERTION`).
