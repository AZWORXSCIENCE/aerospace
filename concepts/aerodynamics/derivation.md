# Mathematical Derivations and Rigorous Fluid Reasoning: Aerodynamics (`aerospace.fundamentals.aerodynamics`, v0.1.0)

## Derivation 1: Steady Inviscid Momentum Balance Along a Streamline (Bernoulli's Equation and $C_p$)

### 1. Starting Physical Principle
Newton's second law applied to an infinitesimal fluid parcel moving along a steady streamline in the absence of viscous shear and body forces (Euler's streamline momentum equation) [@anderson2024_aerodynamics; @nasa_grc_bga_2024].

### 2. Variable Definitions and Units

| Symbol | Meaning | SI Unit |
| :--- | :--- | :--- |
| $s$ | Arc-length coordinate along a streamline | m |
| $p(s)$ | Static fluid pressure | Pa (kg m⁻¹ s⁻²) |
| $\rho$ | Fluid mass density | kg m⁻³ |
| $V(s)$ | Local speed tangent to the streamline | m s⁻¹ |
| $p_t$ | Total (stagnation) pressure | Pa |
| $p_\infty, V_\infty$ | Undisturbed freestream static pressure and speed | Pa, m s⁻¹ |
| $C_p$ | Dimensionless pressure coefficient | 1 (dimensionless) |

### 3. Coordinate and Sign Conventions
Coordinate $+s$ increases in the downstream velocity direction along the streamline.

### 4. Mathematical and Physical Assumptions
Steady flow ($\partial/\partial t = 0$), inviscid flow ($\mu = 0$), incompressible flow ($\rho = \mathrm{const}$), negligible gravitational potential difference ($g\,\Delta z \approx 0$), and no shaft work or heat addition.

### 5. Step-by-Step Derivation
For a cylindrical fluid element of cross-sectional area $dA$ and length $ds$ aligned with a streamline, its mass is $dm = \rho\,dA\,ds$, and the net pressure force along $+s$ is:

$$dF_s = p\,dA - \left(p + \frac{dp}{ds}\,ds\right) dA = -\frac{dp}{ds}\,ds\,dA.$$

In steady flow, streamwise parcel acceleration is $a_s = dV/dt = (dV/ds)(ds/dt) = V\,dV/ds$. Equating $dF_s = dm\,a_s$ gives Euler's streamline equation:

$$-\frac{dp}{ds}\,ds\,dA = (\rho\,dA\,ds)\,V\frac{dV}{ds} \implies dp + \rho V\,dV = 0.$$

Integrating along the streamline under constant density $\rho$ yields Bernoulli's equation:

$$p + \frac{1}{2}\rho V^2 = p_\infty + \frac{1}{2}\rho V_\infty^2 = p_t = \mathrm{constant}.$$

Subtracting $p_\infty$ and dividing by freestream dynamic pressure $q_\infty = \frac{1}{2}\rho V_\infty^2 > 0$ yields the dimensionless pressure coefficient:

$$C_p \equiv \frac{p - p_\infty}{\frac{1}{2}\rho V_\infty^2} = \frac{\frac{1}{2}\rho(V_\infty^2 - V^2)}{\frac{1}{2}\rho V_\infty^2} = 1 - \left(\frac{V}{V_\infty}\right)^2.$$

### 6. Dimensional Consistency Verification
Dynamic pressure satisfies $[\frac{1}{2}\rho V^2] = (\mathrm{kg\,m^{-3}})(\mathrm{m^2\,s^{-2}}) = \mathrm{kg\,m^{-1}\,s^{-2}} = \mathrm{Pa} = [p]$, and $[C_p] = \mathrm{Pa}/\mathrm{Pa} = 1 = [(V/V_\infty)^2]$.

---

## Derivation 2: Role of the Mach Number in Density Variations

### 1. Starting Physical Principles
Euler streamline momentum balance $dp = -\rho V\,dV$ coupled with the isentropic speed of sound definition $a^2 = (\partial p/\partial \rho)_s$ [@nasa_grc_bga_2024; @anderson2024_aerodynamics].

### 2. Step-by-Step Derivation
For small isentropic perturbations, $dp = a^2\,d\rho$. Substituting into $\rho V\,dV = -dp$:

$$\rho V\,dV = -a^2\,d\rho \implies \frac{d\rho}{\rho} = -\left(\frac{V^2}{a^2}\right)\frac{dV}{V} = -M^2 \frac{dV}{V}.$$

For finite isentropic deceleration from Mach $M$ to stagnation ($M = 0$) in a calorically perfect gas ($\gamma = 1.4$ for dry air), $\rho/\rho_0 = [1 + \frac{\gamma-1}{2}M^2]^{-1/(\gamma-1)}$. Evaluating across Mach numbers shows stagnation density change is 0.50% at $M = 0.1$, 1.97% at $M = 0.2$, 4.36% at $M = 0.3$, 11.48% at $M = 0.5$, 26.00% at $M = 0.8$, and 36.61% at $M = 1.0$, quantitatively grounding the conventional $M \approx 0.3$ incompressible boundary [@anderson2024_aerodynamics; @nasa_grc_bga_2024].

---

## Derivation 3: Dimensional Analysis of Reynolds Number and Streamline-Curvature Refutation of Equal Transit Time

### 1. Reynolds Number Dimensional Check
For $\mathrm{Re} = \rho V L / \mu$:

$$[\mathrm{Re}] = \frac{(\mathrm{kg\,m^{-3}})(\mathrm{m\,s^{-1}})(\mathrm{m})}{\mathrm{kg\,m^{-1}\,s^{-1}}} = 1.$$

Order-of-magnitude scaling of advective inertia ($\sim \rho V^2 / L$) divided by viscous shear gradient ($\sim \mu V / L^2$) recovers $(\rho V^2/L)/(\mu V/L^2) = \rho V L / \mu = \mathrm{Re}$ [@reynolds1883_sinuous; @nasa_grc_bga_2024].

### 2. Streamline Curvature and Equal-Transit-Time Refutation
For a fluid parcel traversing a curved streamline of radius of curvature $R_c$, centripetal balance requires a normal pressure gradient $\partial p / \partial n = \rho V^2 / R_c$ (with $+n$ pointing outward from the center of curvature) [@babinsky2003_wings]. Above a lifting surface, streamlines bend downward toward the surface, so pressure decreases toward the upper wall (below $p_\infty$); underneath, pressure increases toward the lower wall. Entering lower pressure accelerates upper fluid far beyond the geometric path ratio $s_u/s_l$, yielding $t_u/t_l = (s_u/V_u)/(s_l/V_l) = (s_u/s_l)/(V_u/V_l) < 1$ [@babinsky2003_wings; @nasa_grc_bga_2024].

### 3. Limitations and Supporting References
All derivations exclude 3D turbulence, real-gas dissociation, and non-continuum rarefaction. References: [@anderson2024_aerodynamics; @babinsky2003_wings; @reynolds1883_sinuous; @prandtl1928_boundary_layer; @nasa_grc_bga_2024; @bipm2026_si_brochure].
