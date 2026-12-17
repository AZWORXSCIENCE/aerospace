# Mathematical Derivations: Satellite Motion (`aerospace.fundamentals.satellite-motion`, v0.1.0)

## Derivation 1: Keplerian Multi-Satellite Scaling, Mean Motion, and Laplace Resonance Residual

### 1. Starting Physical Principle
Two-body Kepler's third law $T = 2\pi\sqrt{a^3/\mu}$ applied to multiple low-mass natural satellites orbiting a shared central primary of mass $M \gg m_k$ [@murray1999_ssd; @curtis2020_orbital].

### 2. Variable Definitions and Units

| Symbol | Meaning | Unit |
| :--- | :--- | :--- |
| $a_k$ | Semimajor axis of natural satellite $k$ | m (or normalized length) |
| $T_k$ | Sidereal orbital period of satellite $k$ | s (or days) |
| $n_k = 2\pi / T_k$ | Mean orbital angular rate (mean motion) | rad s⁻¹ (or rad day⁻¹) |
| $i, \Omega$ | Orbital inclination ($0 \le i \le \pi$), ascending node longitude | rad (or deg) |
| $\hat{h}$ | Unit normal vector to the orbital plane | 1 (dimensionless) |
| $T_{\mathrm{syn}}$ | Coplanar prograde synodic alignment period | s (or days) |

### 3. Step-by-Step Derivation
For two low-mass satellites sharing $\mu \approx G M$, dividing Kepler's third law cancels $2\pi$ and $\mu$ identically:

$$\frac{T_2}{T_1} = \frac{2\pi\sqrt{a_2^3/\mu}}{2\pi\sqrt{a_1^3/\mu}} = \left(\frac{a_2}{a_1}\right)^{3/2} \iff \frac{a_2}{a_1} = \left(\frac{T_2}{T_1}\right)^{2/3}.$$

For three moons ordered inner to outer in an exact 4:2:1 period hierarchy ($T_1 : T_2 : T_3 = 1 : 2 : 4$), their mean motions satisfy $n_2 = n_1/2$ and $n_3 = n_1/4$, yielding the dimensionless **Laplace resonance residual**:

$$\Delta_{\mathrm{Laplace}} \equiv \frac{n_1 - 3n_2 + 2n_3}{n_1} = 1 - 3\frac{T_1}{T_2} + 2\frac{T_1}{T_3} = 1 - \frac{3}{2} + \frac{2}{4} = 0.$$

Even when individual pairwise period ratios deviate slightly from 2 due to apsidal precession, dynamical locking preserves $\Delta_{\mathrm{Laplace}} \approx 0$ (observed Io–Europa–Ganymede: $\Delta_{\mathrm{Laplace}} \approx -1.41 \times 10^{-7}$) [@murray1999_ssd; @nasa_jovian_sats_2023].

---

## Derivation 2: 3D Orbital Plane Unit Normal Vector $\hat{h}$ and Norm Invariant

### 1. Coordinate Convention
In an inertial primary-centered Cartesian frame $(x, y, z)$ with $+z$ along the primary's reference north pole and $+x$ along the equatorial reference direction, the ascending node unit vector lies in the $(x, y)$ plane at angle $\Omega$: $\hat{u}_{\Omega} = (\cos\Omega, \sin\Omega, 0)$ [@curtis2020_orbital].

### 2. Derivation
Rotating the reference equatorial normal $\hat{k} = (0, 0, 1)$ by inclination $i$ about the line of nodes $\hat{u}_\Omega$ (right-hand rule) yields $\hat{h} = \hat{k}\cos i + (\hat{u}_\Omega \times \hat{k})\sin i$. Using $\hat{u}_\Omega \times \hat{k} = (\sin\Omega, -\cos\Omega, 0)$ gives:

$$\hat{h} = (\sin\Omega\sin i,\; -\cos\Omega\sin i,\; \cos i).$$

**Unit-Norm Invariant Verification:** $\|\hat{h}\|^2 = (\sin^2\Omega + \cos^2\Omega)\sin^2 i + \cos^2 i = \sin^2 i + \cos^2 i = 1$ identically. Boundary checks confirm $i = 0^\circ \implies \hat{h} = (0, 0, 1)$ (equatorial prograde), $i = 90^\circ \implies h_z = 0$ (polar), and $i = 180^\circ \implies \hat{h} = (0, 0, -1)$ (equatorial retrograde).

---

## Derivation 3: Coplanar Prograde Synodic Alignment Period

For two coplanar prograde circular bodies with constant mean angular rates $n_{\mathrm{in}} = 2\pi/T_{\mathrm{in}} > n_{\mathrm{out}} = 2\pi/T_{\mathrm{out}}$, the inner body laps the outer body by $2\pi$ radians in one synodic period $T_{\mathrm{syn}}$ [@openstax_astronomy2e_2022]:

$$(n_{\mathrm{in}} - n_{\mathrm{out}}) T_{\mathrm{syn}} = 2\pi \implies \frac{1}{T_{\mathrm{syn}}} = \frac{1}{T_{\mathrm{in}}} - \frac{1}{T_{\mathrm{out}}} \implies T_{\mathrm{syn}} = \frac{T_{\mathrm{in}} T_{\mathrm{out}}}{T_{\mathrm{out}} - T_{\mathrm{in}}}.$$

### Dimensional Consistency, Limitations, and Supporting References
Every ratio ($T_2/T_1, a_2/a_1, \Delta_{\mathrm{Laplace}}, \hat{h}$) is dimensionless (`1`), $[n] = \mathrm{rad\,T^{-1}}$, and $[T_{\mathrm{syn}}] = \mathrm{T}^2/\mathrm{T} = \mathrm{T}$ [@bipm2026_si_brochure]. Limitations: excludes mutual $N$-body pulls, oblateness $J_2$, atmospheric drag, and operational spacecraft tracking. References: [@murray1999_ssd; @curtis2020_orbital; @openstax_astronomy2e_2022; @nasa_jovian_sats_2023; @bipm2026_si_brochure].
