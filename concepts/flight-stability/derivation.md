# Mathematical Derivations: Flight Stability (`aerospace.fundamentals.flight-stability`, v0.1.0)

## Derivation 1: Closed-Form Solution and Stability Theorem for Scalar Linear Recurrence Relations

### 1. Starting Mathematical Principle
Autonomous first-order linear homogeneous difference equation representing discrete-time evolution of an abstract perturbation about equilibrium $x_{\mathrm{eq}} = 0$ [@elaydi1999_difference].

### 2. Variable Definitions and Units

| Symbol | Meaning | Unit |
| :--- | :--- | :--- |
| $n \in \mathbb{Z}_{\ge 0}$ | Discrete step index | 1 (dimensionless) |
| $x_n \in \mathbb{R}$ | Abstract perturbation state at step $n$ | 1 (dimensionless) |
| $x_0 \in \mathbb{R}$ | Initial perturbation at step $n = 0$ | 1 (dimensionless) |
| $r \in \mathbb{R}$ | Constant linear step multiplier | 1 (dimensionless) |

### 3. Coordinate and Sign Conventions
Equilibrium is centered at $x_{\mathrm{eq}} = 0$; positive and negative values of $x_n$ denote opposite directions of displacement from equilibrium.

### 4. Assumptions
Linearity, time-invariance ($r$ constant), unforced autonomy, and single dimensionless scalar state (explicitly not a multi-DOF physical aircraft model).

### 5. Step-by-Step Derivation (Proof by Mathematical Induction)
Starting from $x_{n+1} = r x_n$, the base case $n = 0$ gives $x_0 = r^0 x_0$ (with $0^0 \equiv 1$ for $r = 0, n = 0$). Assuming $x_k = r^k x_0$ for arbitrary $k \ge 0$, we obtain $x_{k+1} = r x_k = r(r^k x_0) = r^{k+1} x_0$, establishing $x_n = r^n x_0$ for all $n \ge 0$ [@elaydi1999_difference].

Taking absolute values gives $|x_n| = |r|^n |x_0|$. For any nonzero perturbation $x_0 \neq 0$ as $n \to \infty$:
1. **$|r| < 1$:** $\lim_{n\to\infty} |r|^n = 0 \implies x_n \to 0$ (**asymptotically stable**; monotonic decay for $r > 0$, deadbeat for $r = 0$, damped alternating oscillation for $-1 < r < 0$).
2. **$|r| = 1$:** $|x_n| = |x_0|$ for all $n$ (**neutrally stable**; constant offset for $r = +1$, undamped oscillation for $r = -1$).
3. **$|r| > 1$:** $|x_n| \to \infty$ (**unstable**; monotonic divergence for $r > 1$, divergent oscillation for $r < -1$).
4. **Fixed-point invariant ($x_0 = 0$):** $x_n = 0$ for all $n$ regardless of $r$, confirming $x = 0$ is always an equilibrium point even when unstable.

---

## Derivation 2: Discrete Damped-Oscillator Envelope and Necessity of Positive Static Stability

### 1. Envelope Bound Derivation
Consider the abstract damped discrete cosine sequence $x_n = x_0 \rho^n \cos(n\omega)$ with $\rho > 0$ and $\omega \in \mathbb{R}$, analogous to uniformly sampling a continuous damped harmonic oscillator $x(t) = x_0 e^{-\zeta\omega_n t}\cos(\omega_d t)$ at interval $\Delta t$ where $\rho = e^{-\zeta\omega_n \Delta t}$ and $\omega = \omega_d \Delta t$ [@taylor2005_mechanics]. Because $|\cos(n\omega)| \le 1$, the amplitude satisfies $|x_n| \le |x_0|\rho^n$, so $0 < \rho < 1$ guarantees asymptotic decay, $\rho = 1$ preserves constant envelope $|x_0|$, and $\rho > 1$ yields divergent oscillation.

### 2. Conceptual Proof of Static-Dynamic Consistency in Unforced Linear Systems
For a single-DOF rotational perturbation $\delta\theta$ modeled conceptually by $I\ddot{\delta\theta} + c\dot{\delta\theta} + k\delta\theta = 0$ (inertia $I > 0$), positive static stability corresponds to restoring stiffness $k > 0$. The characteristic roots are $\lambda = (-c \pm \sqrt{c^2 - 4Ik})/(2I)$ [@taylor2005_mechanics; @nelson1998_stability]. Whenever $k < 0$ (negative static stability), $\sqrt{c^2 - 4Ik} > |c|$ guarantees at least one strictly positive real root $\lambda_+ > 0$ regardless of damping $c$, so unforced divergence is unavoidable. When $k > 0$, convergence additionally requires positive damping $c > 0$; negative damping ($c < 0$) produces $\mathrm{Re}(\lambda) > 0$, yielding **statically stable yet dynamically unstable** growing oscillations.

### 3. Dimensional Verification, Limitations, and Supporting References
All discrete recurrence quantities $x_n, x_0, r, \rho$ are dimensionless (`1`), $n\omega$ is in radians (`1`), and continuous rotational moments carry SI units N m [@bipm2026_si_brochure]. Limitations: excludes multi-DOF coupling, nonlinear stall, control actuators, and real flight safety. References: [@elaydi1999_difference; @taylor2005_mechanics; @nelson1998_stability; @faa2023_phak; @bipm2026_si_brochure].
