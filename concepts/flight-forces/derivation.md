# Mathematical Derivations: Flight Forces (`aerospace.fundamentals.flight-forces`, v0.1.0)

## Derivation 1: Vector Composition and Dimensionless Newtonian Equation of Motion in a 2D Aligned Frame

### 1. Starting Physical Principle
Newton's second law for a constant-mass point particle in an inertial reference frame: $\sum \vec{F} = m\vec{a}$ [@taylor2005_mechanics; @openstax_up1_2016].

### 2. Variable Definitions and Units

| Symbol | Meaning | Unit |
| :--- | :--- | :--- |
| $\vec{L}, \vec{W}, \vec{D}, \vec{T}$ | Dimensional lift, weight, drag, and thrust vectors | N (kg m s⁻²) |
| $F_{\mathrm{ref}} > 0$ | Arbitrary positive reference force scale (e.g., $W$) | N |
| $L^*, W^*, D^*, T^*$ | Dimensionless force magnitudes ($F / F_{\mathrm{ref}}$) | 1 (dimensionless) |
| $m^*$ | Dimensionless mass scale ($m / m_{\mathrm{ref}} > 0$) | 1 (dimensionless) |
| $\vec{a}^*$ | Dimensionless acceleration ($\vec{a} / (F_{\mathrm{ref}}/m_{\mathrm{ref}})$) | 1 (dimensionless) |
| $\hat{i}, \hat{j}$ | Orthonormal Cartesian unit vectors ($+x$ forward, $+y$ upward) | 1 (dimensionless) |

### 3. Coordinate and Sign Conventions
For idealized horizontal level motion against uniform relative airflow along $-x$: $\vec{T}^* = (+T^*)\hat{i}$, $\vec{D}^* = (-D^*)\hat{i}$, $\vec{L}^* = (+L^*)\hat{j}$, and $\vec{W}^* = (-W^*)\hat{j}$.

### 4. Mathematical and Physical Assumptions
All four forces act concurrently at a single point mass (zero net torque assumed); motion lies strictly in the 2D $(x, y)$ vertical plane; mass $m > 0$ is constant; thrust aligns with $+x$ and relative airflow is strictly horizontal along $-x$.

### 5. Step-by-Step Derivation
Summing the four dimensionless vectors componentwise yields:

$$\vec{F}_{\mathrm{net}}^* = \vec{T}^* + \vec{D}^* + \vec{L}^* + \vec{W}^* = (T^* - D^*)\hat{i} + (L^* - W^*)\hat{j}$$

with Euclidean magnitude $\|\vec{F}_{\mathrm{net}}^*\| = \sqrt{(T^* - D^*)^2 + (L^* - W^*)^2}$. Dividing dimensional Newton's second law $\vec{F}_{\mathrm{net}} = m\vec{a}$ by $F_{\mathrm{ref}}$ gives:

$$\frac{\vec{F}_{\mathrm{net}}}{F_{\mathrm{ref}}} = \left(\frac{m}{m_{\mathrm{ref}}}\right)\left(\frac{\vec{a}}{F_{\mathrm{ref}}/m_{\mathrm{ref}}}\right) \implies \vec{F}_{\mathrm{net}}^* = m^*\vec{a}^* \implies a_x^* = \frac{T^* - D^*}{m^*}, \quad a_y^* = \frac{L^* - W^*}{m^*}.$$

Translational equilibrium holds if and only if $\vec{a}^* = \vec{0}$, i.e., $T^* = D^*$ and $L^* = W^*$.

### 6. Dimensional Consistency Verification
The reference acceleration scale satisfies $[F_{\mathrm{ref}}/m_{\mathrm{ref}}] = (\mathrm{kg\,m\,s^{-2}})/\mathrm{kg} = \mathrm{m\,s^{-2}} = [\vec{a}]$, ensuring every starred quantity is strictly dimensionless of unit 1 [@bipm2026_si_brochure].

---

## Derivation 2: General 2D Force Resolution for Inclined Flight Paths

### 1. Starting Principle
Orthogonal projection of a 2D Euclidean vector onto orthonormal Cartesian axes $(\hat{i}, \hat{j})$.

### 2. Derivation
An abstract dimensionless vector $\vec{F}^*$ of magnitude $F^* \ge 0$ oriented counterclockwise at angle $\theta$ from $+x$ decomposes as $F_x^* = F^*\cos\theta$ and $F_y^* = F^*\sin\theta$, preserving Euclidean norm invariance $\sqrt{(F_x^*)^2 + (F_y^*)^2} = F^*\sqrt{\cos^2\theta + \sin^2\theta} = F^*$.

In a conceptual steady climb or unpowered glide tilted by flight-path angle $\gamma$ relative to horizontal, lift acts perpendicular to the path ($\gamma + \pi/2$) and drag acts along $\gamma + \pi$ while weight stays vertical ($-\pi/2$). Projecting onto path-aligned axes shows steady inclined motion requires $L^* = W^*\cos\gamma$ and $T^* - D^* = W^*\sin\gamma$, explaining why $L^* = W^*$ holds strictly only for level flight ($\gamma = 0$) and why an unpowered glider ($T^* = 0$) achieves steady descent ($\gamma < 0$) when $-W^*\sin\gamma = D^*$ [@nasa_grc_bga_2024; @anderson2022_intro_flight].

### 3. Scientific Interpretation and Limitations
These identities verify geometric consistency while reminding learners that rotational moment equilibrium ($\sum \vec{M} = \vec{0}$) and 3D aerodynamic coupling lie outside point-mass translation [@nelson1998_stability; @mit_ocw_1607_2009].

### 4. Supporting References
[@bipm2026_si_brochure; @nasa_grc_bga_2024; @taylor2005_mechanics; @openstax_up1_2016; @anderson2022_intro_flight; @nelson1998_stability].
