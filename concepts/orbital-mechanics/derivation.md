# Mathematical Derivations: Orbital Mechanics (`aerospace.fundamentals.orbital-mechanics`, v0.1.0)

## Derivation 1: Reduction of the Two-Body Problem, Conservation Laws, and Kepler's Three Laws

### 1. Starting Physical Principles
1. Newton's second and third laws of motion in an inertial reference frame.
2. Newton's universal law of gravitation for two spherically symmetric masses [@taylor2005_mechanics; @curtis2020_orbital; @murray1999_ssd].

### 2. Variable Definitions and Units

| Symbol | Meaning | SI Unit |
| :--- | :--- | :--- |
| $m_1, m_2$ | Masses of primary and secondary celestial bodies | kg |
| $\vec{R}_1, \vec{R}_2$ | Inertial position vectors of $m_1, m_2$ | m |
| $\vec{r} = \vec{R}_2 - \vec{R}_1$ | Relative position vector from $m_1$ to $m_2$; $r = \|\vec{r}\|$ | m |
| $\vec{v} = \dot{\vec{r}}$ | Relative orbital velocity vector | m s⁻¹ |
| $G$ | Newtonian gravitational constant (6.67430 × 10⁻¹¹) | m³ kg⁻¹ s⁻² |
| $\mu = G(m_1 + m_2)$ | Two-body gravitational parameter | m³ s⁻² |
| $\vec{h} = \vec{r} \times \vec{v}$ | Specific relative angular momentum | m² s⁻¹ |
| $\varepsilon$ | Specific mechanical orbital energy | m² s⁻² (J kg⁻¹) |
| $a, b, p$ | Semimajor axis, semiminor axis, semi-latus rectum | m |
| $e, \nu$ | Eccentricity ($0 \le e < 1$), true anomaly | 1, rad |

### 3. Coordinate and Sign Conventions
Origin placed at $m_1$ with non-rotating inertial axes; polar coordinates $(r, \nu)$ in the orbital plane with $\nu = 0$ at periapsis and gravitational potential zero at $r \to \infty$.

### 4. Mathematical and Physical Assumptions
Isolated two-body point-mass Newtonian gravitation; no third-body perturbations, planetary oblateness, non-gravitational drag, or relativistic corrections.

### 5. Step-by-Step Derivation

**Step A (Relative Equation of Motion):** In an inertial frame, $m_1 \ddot{\vec{R}}_1 = +(G m_1 m_2 / r^3)\vec{r}$ and $m_2 \ddot{\vec{R}}_2 = -(G m_1 m_2 / r^3)\vec{r}$. Dividing by the respective masses and subtracting yields:

$$\ddot{\vec{r}} = \ddot{\vec{R}}_2 - \ddot{\vec{R}}_1 = -\frac{G(m_1 + m_2)}{r^3}\vec{r} = -\frac{\mu}{r^3}\vec{r}.$$

**Step B (Angular Momentum Conservation & Kepler's Second Law):** Differentiating $\vec{h} = \vec{r} \times \vec{v}$ gives $d\vec{h}/dt = \vec{v}\times\vec{v} + \vec{r}\times\ddot{\vec{r}} = \vec{0}$, so $\vec{h}$ is constant and the orbit stays planar ($\vec{r}\cdot\vec{h} = 0$). In polar coordinates $(r, \nu)$, $h = r^2\dot{\nu}$, and the differential sector area $dA = \frac{1}{2}r^2 d\nu$ yields **Kepler's Second Law**:

$$\frac{dA}{dt} = \frac{1}{2}r^2\dot{\nu} = \frac{h}{2} = \mathrm{constant}.$$

**Step C (Conic Orbit Equation — Kepler's First Law):** Evaluating $\ddot{\vec{r}}\times\vec{h} = -(\mu/r^3)(\vec{r}\times(\vec{r}\times\vec{v}))$ via the vector triple product and $\vec{r}\cdot\vec{v} = r\dot{r}$ yields $\frac{d}{dt}(\vec{v}\times\vec{h}) = \mu\frac{d}{dt}(\vec{r}/r)$. Integrating gives the constant eccentricity vector $\vec{e}$:

$$\vec{v}\times\vec{h} = \mu\!\left(\frac{\vec{r}}{r} + \vec{e}\right).$$

Taking the dot product with $\vec{r}$ and using $\vec{r}\cdot(\vec{v}\times\vec{h}) = h^2$ and $\vec{r}\cdot\vec{e} = r e \cos\nu$ produces $r(\nu) = (h^2/\mu)/(1 + e\cos\nu) = p/(1 + e\cos\nu)$. For bound orbits ($0 \le e < 1$), $2a = r_p + r_a = p/(1+e) + p/(1-e) = 2p/(1-e^2)$, yielding $p = a(1-e^2)$, $b = a\sqrt{1-e^2}$, $h = \sqrt{\mu a(1-e^2)}$, and **Kepler's First Law**:

$$r(\nu) = \frac{a(1 - e^2)}{1 + e\cos\nu}.$$

**Step D (Specific Mechanical Energy & Vis-Viva Equation):** Taking the dot product of $\ddot{\vec{r}} = -(\mu/r^3)\vec{r}$ with $\vec{v}$ gives $\frac{d}{dt}(\frac{1}{2}v^2 - \mu/r) = 0$, so $\varepsilon = \frac{1}{2}v^2 - \mu/r$ is constant. Evaluating at periapsis ($\dot{r} = 0$, $v_p = h/r_p$) gives:

$$\varepsilon = \frac{\mu(1+e)}{2a(1-e)} - \frac{\mu}{a(1-e)} = -\frac{\mu}{2a} \implies v = \sqrt{\mu\!\left(\frac{2}{r} - \frac{1}{a}\right)}.$$

**Step E (Kepler's Third Law):** Integrating $dA/dt = h/2$ over one full revolution sweeps the total ellipse area $A_{\mathrm{ellipse}} = \pi a b = \pi a^2\sqrt{1-e^2}$:

$$T = \frac{2 A_{\mathrm{ellipse}}}{h} = \frac{2\pi a^2\sqrt{1-e^2}}{\sqrt{\mu a(1-e^2)}} = 2\pi\sqrt{\frac{a^3}{\mu}}.$$

Because $\sqrt{1-e^2}$ cancels identically, orbital period $T$ depends solely on $a$ and $\mu$, independent of eccentricity $e$ [@curtis2020_orbital; @taylor2005_mechanics].

### 6. Dimensional Consistency Verification
We verify $[\mu] = [G M] = \mathrm{m^3\,s^{-2}}$, $[T] = \sqrt{\mathrm{m^3}/(\mathrm{m^3\,s^{-2}})} = \mathrm{s}$, $[v] = \sqrt{(\mathrm{m^3\,s^{-2}})/\mathrm{m}} = \mathrm{m\,s^{-1}}$, $[\varepsilon] = \mathrm{m^2\,s^{-2}}$, and $[h] = \sqrt{(\mathrm{m^3\,s^{-2}})\mathrm{m}} = \mathrm{m^2\,s^{-1}} = [r v]$.

### 7. Limitations and Supporting References
Excludes $N$-body perturbations, planetary oblateness, drag, and relativistic curvature. References: [@taylor2005_mechanics; @curtis2020_orbital; @bate2020_astrodynamics; @murray1999_ssd; @mohr2025_codata2022; @iau2015_resb3; @bipm2026_si_brochure].
