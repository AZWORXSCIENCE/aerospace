# Mathematical Derivations: Atmosphere (`aerospace.fundamentals.atmosphere`, v0.1.0)

## Derivation 1: Hydrostatic Equilibrium and the Dimensionless Isothermal Barometric Law

### 1. Starting Physical Principles
1. **Newton's First Law (Static Mechanical Equilibrium)** applied to a thin horizontal fluid slab in a uniform gravitational field [@wallace2006_atmospheric; @openstax_up1_2016].
2. **Ideal-Gas Equation of State** for a bulk gas of uniform composition [@wallace2006_atmospheric].

### 2. Variable Definitions and Units

| Symbol | Meaning | SI Unit |
| :--- | :--- | :--- |
| $z$ | Geometric altitude measured upward from reference level | m |
| $A$ | Horizontal cross-sectional area of fluid slab | m² |
| $P(z)$ | Static atmospheric pressure at altitude $z$ | Pa (kg m⁻¹ s⁻²) |
| $\rho(z)$ | Local air mass density | kg m⁻³ |
| $g$ | Constant reference gravitational acceleration magnitude | m s⁻² |
| $T$ | Absolute thermodynamic temperature | K |
| $R$ | Exact SI molar gas constant ($N_A k_B = 8.314462618\dots$) | J mol⁻¹ K⁻¹ |
| $M$ | Mean molar mass of dry gas | kg mol⁻¹ |
| $R_{\mathrm{spec}}$ | Specific gas constant ($R / M$) | J kg⁻¹ K⁻¹ (m² s⁻² K⁻¹) |
| $H$ | Isothermal pressure scale height | m |
| $\zeta = z/H$ | Dimensionless normalized altitude | 1 (dimensionless) |

### 3. Coordinate and Sign Conventions
The vertical coordinate $+z$ points radially upward from the reference surface ($z = 0$), and gravitational force acts along $-z$.

### 4. Mathematical and Physical Assumptions
Continuum fluid with negligible vertical acceleration ($a_z = 0$) and zero vertical viscous shear; ideal gas behavior $P = \rho R_{\mathrm{spec}} T$; and constant $T$, $g$, and $R_{\mathrm{spec}}$ across the column for the isothermal exponential integration step.

### 5. Step-by-Step Derivation
Consider a horizontal cylindrical fluid element of cross-sectional area $A$ between altitudes $z$ and $z + dz$, having volume $dV = A\,dz$ and mass $dm = \rho A\,dz$. Three vertical forces act on the slab: an upward pressure force $+P(z)\,A$ on the bottom face, a downward pressure force $-[P(z) + (dP/dz)\,dz]\,A$ on the top face, and a downward gravitational weight $-\rho g A\,dz$. Enforcing vertical force balance ($\sum F_z = 0$) yields hydrostatic equilibrium:

$$P(z)\,A - \left[P(z) + \frac{dP}{dz}\,dz\right] A - \rho g A\,dz = 0 \implies \frac{dP}{dz} = -\rho g.$$

Substituting the ideal-gas density $\rho = P / (R_{\mathrm{spec}} T)$ gives:

$$\frac{dP}{dz} = -\frac{g}{R_{\mathrm{spec}} T} P = -\frac{P}{H}, \qquad H \equiv \frac{R_{\mathrm{spec}} T}{g}.$$

Separating variables for constant $H$ and integrating from $z = 0$ ($P = P_{\mathrm{ref}}$) to altitude $z$ ($P = P(z)$) gives:

$$\int_{P_{\mathrm{ref}}}^{P(z)} \frac{dP'}{P'} = -\int_0^z \frac{dz'}{H} \implies \ln\!\left(\frac{P(z)}{P_{\mathrm{ref}}}\right) = -\frac{z}{H} \implies \frac{P(z)}{P_{\mathrm{ref}}} = \exp\!\left(-\frac{z}{H}\right) = e^{-\zeta}.$$

### 6. Dimensional Consistency Verification
In hydrostatic balance, $[dP/dz] = \mathrm{Pa\,m^{-1}} = \mathrm{kg\,m^{-2}\,s^{-2}}$ matches $[\rho g] = (\mathrm{kg\,m^{-3}})(\mathrm{m\,s^{-2}}) = \mathrm{kg\,m^{-2}\,s^{-2}}$. The scale height satisfies $[H] = [R_{\mathrm{spec}} T / g] = (\mathrm{m^2\,s^{-2}\,K^{-1}})(\mathrm{K}) / (\mathrm{m\,s^{-2}}) = \mathrm{m}$. The normalized argument $\zeta = z/H$ has dimension $\mathrm{m}/\mathrm{m} = 1$, satisfying dimensional requirements for the transcendental exponential function.

### 7. Scientific Interpretation
Pressure decays exponentially with normalized altitude because the weight of air in each slab is proportional to the density—and hence pressure—already supported at that level. At $z = H$, pressure drops to $e^{-1} \approx 0.3679\,P_{\mathrm{ref}}$; at $z = H \ln 2 \approx 0.6931\,H$, pressure halves.

### 8. Limitations
Real atmospheres exhibit nonzero vertical temperature gradients (lapse rates), variable water vapor altering $R_{\mathrm{spec}}$, weak inverse-square gravity variation with height, and rarefied breakdown of continuum hydrostatics in the upper thermosphere and exosphere [@wallace2006_atmospheric; @ussa1976].

---

## Derivation 2: Dimensionless Ideal-Gas Density and Scale-Height Scaling Ratios

### 1. Starting Physical Principle
Ideal-gas equation of state $P = \rho R_{\mathrm{spec}} T$ and scale height $H = R T / (M g)$ evaluated at a synthetic target state and a reference state [@wallace2006_atmospheric; @bipm2026_si_brochure].

### 2. Step-by-Step Algebraic Ratio Reasoning
Dividing $P = \rho R_{\mathrm{spec}} T$ by $P_{\mathrm{ref}} = \rho_{\mathrm{ref}} R_{\mathrm{spec}} T_{\mathrm{ref}}$ under fixed composition cancels $R_{\mathrm{spec}}$ identically:

$$\frac{P}{P_{\mathrm{ref}}} = \frac{\rho}{\rho_{\mathrm{ref}}} \cdot \frac{T}{T_{\mathrm{ref}}} \implies \frac{\rho}{\rho_{\mathrm{ref}}} = \frac{P / P_{\mathrm{ref}}}{T / T_{\mathrm{ref}}}.$$

Similarly, for two planetary atmospheres of molar masses $M, M_{\mathrm{ref}}$, temperatures $T, T_{\mathrm{ref}}$, and gravities $g, g_{\mathrm{ref}}$, the universal molar gas constant $R$ cancels identically:

$$\frac{H}{H_{\mathrm{ref}}} = \frac{R T / (M g)}{R T_{\mathrm{ref}} / (M_{\mathrm{ref}} g_{\mathrm{ref}})} = \frac{T / T_{\mathrm{ref}}}{(g / g_{\mathrm{ref}})(M / M_{\mathrm{ref}})}.$$

### 3. Dimensional Consistency and Interpretation
Every numerator and denominator is a dimensionless ratio of unit 1 [@bipm2026_si_brochure]. The scaling clarifies why hotter, lower-gravity, lighter-molecule planetary atmospheres possess larger vertical scale heights.

### 4. Supporting References
[@bipm2026_si_brochure; @mohr2025_codata2022; @wallace2006_atmospheric; @ussa1976; @openstax_up1_2016].
