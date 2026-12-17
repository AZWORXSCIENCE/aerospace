# Orbital Mechanics

## 1. Concept Identity and Version

- **Concept ID:** `aerospace.fundamentals.orbital-mechanics`
- **Domain:** `aerospace`
- **Level:** `intermediate`
- **Version:** `0.1.0`
- **Schema Version:** `1.2.0`
- **Validation Level:** `L0`
- **Prerequisites:** `astronomy.mechanics.gravitation-orbits`, `physics.mechanics.energy-conservation`

## 2. Scientific Introduction

**Orbital mechanics** investigates the curved trajectories traced by celestial bodies moving freely under mutual gravitational attraction [@curtis2020_orbital; @murray1999_ssd; @anderson2022_intro_flight]. Extending foundational astronomy (`astronomy.mechanics.gravitation-orbits`) and mechanical energy conservation (`physics.mechanics.energy-conservation`), this aerospace science concept develops the analytical conic geometry, conservation invariants, and Keplerian laws of the **idealized Newtonian two-body problem** for natural planets, stars, moons, and normalized synthetic systems—explicitly excluding spacecraft launch, orbital transfer, or targeting calculations.

## 3. Learning Objectives

1. Formulate the Newtonian two-body central-force equation of motion and relate inertial barycentric frames to relative primary-centered coordinates.
2. Interpret bound elliptical and circular orbit geometry ($a, e, b, p, r_p, r_a, \nu$).
3. Connect conservation of angular momentum and mechanical energy directly to Kepler's three laws and the vis-viva equation.
4. Compute bound orbital periods, apsidal speeds, specific energies, and areal velocities for normalized or natural celestial systems.
5. Identify gravitational perturbations and general relativity as physical limits of the Newtonian two-body idealization.

## 4. Relevant Physical Foundations

Under Newton's universal law of gravitation, two spherically symmetric masses $m_1$ and $m_2$ separated by relative vector $\vec{r} = \vec{r}_2 - \vec{r}_1$ attract along their line of centers with magnitude $F = G m_1 m_2 / r^2$ [@taylor2005_mechanics; @openstax_up1_2016]. Because the force acts strictly radially and depends solely on separation $r$, gravity is a **central conservative force**. In coherent SI units [@bipm2026_si_brochure], the CODATA 2022 recommended gravitational constant is $G = 6.67430(15) \times 10^{-11}$ m³ kg⁻¹ s⁻² (22 ppm relative standard uncertainty) [@mohr2025_codata2022]. Because the combined gravitational product $\mu = GM$ is determined from orbital tracking far more precisely than $G$ or $M$ individually, International Astronomical Union (IAU) 2015 Resolution B3 defines exact nominal conversion constants $(GM)_\odot^{\mathrm{N}} = 1.3271244 \times 10^{20}$ m³ s⁻² and $(GM)_{\mathrm{E}}^{\mathrm{N}} = 3.986004 \times 10^{14}$ m³ s⁻² [@iau2015_resb3].

## 5. Scientific Definitions

- **Two-Body Gravitational Parameter ($\mu$):** $\mu = G(m_1 + m_2)$ (m³ s⁻²); in the test-mass limit $m_2 \ll m_1$, $\mu \approx G m_1$.
- **Semimajor Axis ($a$):** Half the longest diameter of a bound ellipse; determines specific orbital energy and orbital period [@curtis2020_orbital].
- **Eccentricity ($e$):** Dimensionless shape parameter ($0 \le e < 1$ for bound orbits): $e = 0$ is a circle; larger $e$ elongates the ellipse while keeping the primary at one focus [@openstax_astronomy2e_2022].
- **Periapsis ($r_p$) & Apoapsis ($r_a$):** Closest and farthest distances from the occupied focus, satisfying $r_p = a(1 - e)$, $r_a = a(1 + e)$, and invariant $r_p + r_a = 2a$.
- **True Anomaly ($\nu$):** Angle in the orbital plane measured from periapsis to the instantaneous position vector (rad).
- **Orbital Period ($T$):** Duration of one complete closed revolution (s or normalized time units).

## 6. Fundamental Principles

### Reference Frames and Central-Force Planarity

Both celestial bodies orbit their shared center of mass (**barycenter**) in an inertial frame [@murray1999_ssd; @taylor2005_mechanics]. Expressing body 2 relative to body 1 yields $\ddot{\vec{r}} = -(\mu/r^3)\vec{r}$, for which $\vec{r} \times \ddot{\vec{r}} = \vec{0}$. Consequently, **specific angular momentum** $\vec{h} = \vec{r} \times \vec{v}$ is strictly constant in magnitude and direction, confining every idealized two-body trajectory permanently to a single fixed plane perpendicular to $\vec{h}$ [@curtis2020_orbital; @bate2020_astrodynamics].

### Kepler's Three Laws and Mechanical Energy Conservation

Gravitational potential energy per unit mass is $u_g = -\mu/r$ (zero at infinity). Total **specific mechanical energy** $\varepsilon = \frac{1}{2}v^2 - \mu/r = -\mu/(2a)$ remains constant along the orbit and is strictly negative for all bound orbits [@bate2020_astrodynamics; @curtis2020_orbital]. Together, angular momentum conservation and inverse-square gravity yield Kepler's three laws:
1. **First Law (Ellipses):** Bound orbits follow closed ellipses $r(\nu) = a(1 - e^2)/(1 + e\cos\nu)$ with the primary focus at the origin [@murray1999_ssd].
2. **Second Law (Equal Areas in Equal Times):** The radius vector sweeps area at constant rate $dA/dt = h/2$, so bodies move fastest at periapsis and slowest at apoapsis [@taylor2005_mechanics; @openstax_astronomy2e_2022].
3. **Third Law (Harmonic Period Law):** $T^2 = (4\pi^2 / \mu)\,a^3$, depending solely on semimajor axis $a$ and total mass $(m_1 + m_2)$, independent of eccentricity $e$ [@murray1999_ssd; @curtis2020_orbital].

## 7. Mathematical Descriptions

For any bound two-body ellipse ($a > 0$, $0 \le e < 1$, $\mu > 0$):

$$r_p = a(1 - e), \qquad r_a = a(1 + e), \qquad b = a\sqrt{1 - e^2}, \qquad p = a(1 - e^2)$$

$$h = \sqrt{\mu p} = \sqrt{\mu a(1 - e^2)}, \qquad v = \sqrt{\mu\!\left(\frac{2}{r} - \frac{1}{a}\right)}, \qquad T = 2\pi\sqrt{\frac{a^3}{\mu}}$$

In the circular limit ($e = 0$), $r = a$ everywhere, $v = \sqrt{\mu/a}$, and $h = \sqrt{\mu a}$.

## 8. Idealized Scientific Models

The **isolated Newtonian two-body model** is the exact analytical benchmark of celestial mechanics [@curtis2020_orbital; @murray1999_ssd]. For planets orbiting a vastly more massive star, it captures short-term motion accurately before mutual planetary perturbations gradually accumulate.

## 9. Worked Educational Examples

1. **Normalized Heliocentric Kepler Scaling:** In astronomical units ($a$ in AU, $T$ in yr, $\mu = 4\pi^2 \approx 39.4784176$ AU³ yr⁻²), a hypothetical asteroid with $a = 4.0$ AU has orbital period $T = 2\pi\sqrt{4^3/(4\pi^2)} = \sqrt{64} = 8.0$ yr.
2. **Synthetic Bound Orbit Conservation Check:** For normalized parameters $a = 5.0$, $e = 0.6$, and $\mu = 10.0$, we obtain $r_p = 2.0$, $r_a = 8.0$, $b = 4.0$, and $p = 3.2$. Vis-viva speeds are $v_p = \sqrt{8} = 2\sqrt{2} \approx 2.8284$ and $v_a = \sqrt{0.5} \approx 0.7071$. Both apsides yield identical specific energy $\varepsilon = -1.0$ and specific angular momentum $h = r_p v_p = r_a v_a = 4\sqrt{2} \approx 5.6569$, with constant areal velocity $dA/dt = h/2 = 2\sqrt{2} \approx 2.8284$.
3. **Natural Earth–Moon Two-Body Comparison:** Using IAU nominal $(GM)_{\mathrm{E}}^{\mathrm{N}} = 3.986004 \times 10^{14}$ m³ s⁻² [@iau2015_resb3], lunar mass 7.346 × 10²² kg, and semimajor axis 384,400 km [@nasa_moon_factsheet_2024], the pure two-body formula including lunar mass predicts 27.285 days (test-mass limit: 27.452 days), close to—yet slightly distinct from—the observed sidereal period 27.3217 days because solar gravitational perturbations modify the real lunar orbit.

## 10. Physical Assumptions

Spherically symmetric point masses; isolated two-body system; inverse-square Newtonian gravity; classical Euclidean spacetime; bound orbits ($0 \le e < 1$).

## 11. Scientific Observational Context

Earth's observed heliocentric orbit has semimajor axis 149.598 × 10⁶ km, low eccentricity 0.0167, and sidereal period 365.256 days [@nasa_earth_factsheet_2024]. Precision planetary observations also establish the limits of pure Newtonian gravity: beyond the large perihelion precession induced by mutual planetary perturbations, Mercury exhibits a small unexplained anomalous perihelion advance of ~43 arcseconds per century that is accurately accounted for by Einstein's General Relativity [@openstax_astronomy2e_2022; @murray1999_ssd].

## 12. Common Misconceptions

Orbiting bodies are not in "zero gravity"; gravity supplies the centripetal attraction that continuously bends their free-fall motion around the primary [@openstax_up1_2016]. Likewise, changing orbital eccentricity at fixed semimajor axis $a$ does not change the ideal two-body period $T$, and the primary body is never strictly motionless—both masses revolve about their shared barycenter, which matters measurably in systems like Earth–Moon ($m_2/m_1 \approx 0.0123$) [@nasa_moon_factsheet_2024; @murray1999_ssd].

## 13. Model Limitations

The isolated two-body model ignores $N$-body perturbations (which cause precession and long-term dynamical chaos [@murray1999_ssd]), planetary oblateness ($J_2$), tidal dissipation, atmospheric drag, and relativistic spacetime curvature. Spacecraft launch trajectories, orbital transfers, injection Delta-V, targeting, guidance, and operational mission design are strictly excluded.

## 14. Connections to Related Disciplines

This module extends `astronomy.mechanics.gravitation-orbits` without duplicating introductory astronomy, synthesizes `physics.mechanics.energy-conservation` and central-force classical mechanics [@taylor2005_mechanics; @mit_ocw_1607_2009], and provides the direct mathematical foundation for `aerospace.fundamentals.satellite-motion`.

## 15. Inline Scientific Citation Keys

Verified citation keys: `bipm2026_si_brochure`, `mohr2025_codata2022`, `iau2015_resb3`, `curtis2020_orbital`, `bate2020_astrodynamics`, `taylor2005_mechanics`, `murray1999_ssd`, `openstax_astronomy2e_2022`, `openstax_up1_2016`, `anderson2022_intro_flight`, `mit_ocw_1607_2009`, `nasa_earth_factsheet_2024`, and `nasa_moon_factsheet_2024`.

## 16. Summary

Newtonian two-body orbital mechanics derives Kepler's three laws directly from inverse-square gravitation and conservation of angular momentum and mechanical energy, while comparisons against real Earth, Moon, and Mercury observations clarify where $N$-body perturbations and General Relativity become essential.
