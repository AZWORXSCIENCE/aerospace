"""Educational computational examples for aerospace.fundamentals.flight-stability.

Scope:
    Abstract dimensionless mathematical stability models using scalar discrete-time
    recurrence relations (x_{n+1} = r * x_n), damped discrete cosine envelopes,
    conceptual static-vs-dynamic consistency classification, and canonical principal
    rotation-axis terminology (pitch, roll, yaw).

Nonoperational Boundary:
    All state variables and multipliers are dimensionless abstract classroom symbols
    that do NOT represent any real aircraft. Does NOT design flight controllers,
    size control surfaces, tune gains, perform weight-and-balance calculations, or
    establish real-world aviation safety.

Standard Library Only | Offline | Deterministic | No Side Effects on Import.
"""

from __future__ import annotations

import math

MAX_STEPS: int = 1000


def _validate_finite_real(value: float, name: str) -> float:
    """Validate that a numeric input is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}.")
    return result


def _validate_steps(steps: int, name: str = "steps") -> int:
    """Validate non-negative bounded integer step count."""
    if isinstance(steps, bool) or not isinstance(steps, int):
        raise TypeError(f"{name} must be an integer, got {type(steps).__name__}.")
    if steps < 0 or steps > MAX_STEPS:
        raise ValueError(f"{name} must satisfy 0 <= {name} <= {MAX_STEPS}, got {steps}.")
    return steps


def iterate_scalar_perturbation(x0: float, multiplier: float, steps: int) -> list[float]:
    """Iterate the dimensionless scalar recurrence x_{n+1} = r * x_n from x_0.

    Model (Elaydi 1999, Ch. 1 & 4):
        Equilibrium is x_eq = 0.
        |r| < 1 -> asymptotically stable (returns toward equilibrium)
        |r| = 1 -> neutrally stable (perturbation magnitude unchanged)
        |r| > 1 -> unstable (moves farther away from equilibrium for x0 != 0)
        r < 0   -> sign alternates at each step (oscillatory response)
    """
    x_init = _validate_finite_real(x0, "x0")
    r_val = _validate_finite_real(multiplier, "multiplier")
    n_steps = _validate_steps(steps, "steps")
    trajectory = [x_init]
    current = x_init
    for _ in range(n_steps):
        current = current * r_val
        if not math.isfinite(current):
            raise OverflowError("Perturbation magnitude overflowed finite floating-point range.")
        trajectory.append(current)
    return trajectory


def closed_form_scalar_perturbation(x0: float, multiplier: float, step: int) -> float:
    """Evaluate exact analytical solution x_n = x_0 * r^n of x_{n+1} = r * x_n."""
    x_init = _validate_finite_real(x0, "x0")
    r_val = _validate_finite_real(multiplier, "multiplier")
    n_step = _validate_steps(step, "step")
    result = x_init * (r_val ** n_step)
    if not math.isfinite(result):
        raise OverflowError("Closed-form perturbation overflowed finite floating-point range.")
    return result


def classify_scalar_recurrence_stability(
    multiplier: float,
    tol: float = 1e-12,
) -> dict[str, object]:
    """Classify stability and oscillation regime of scalar recurrence x_{n+1} = r * x_n."""
    r_val = _validate_finite_real(multiplier, "multiplier")
    tol_val = _validate_finite_real(tol, "tol")
    if tol_val < 0.0:
        raise ValueError(f"tol must be non-negative, got {tol_val}.")

    abs_r = abs(r_val)
    if abs_r <= tol_val:
        return {
            "stability": "asymptotically_stable",
            "mode": "deadbeat",
            "oscillatory": False,
            "converges_to_equilibrium": True,
        }
    if abs(abs_r - 1.0) <= tol_val:
        if r_val > 0.0:
            return {
                "stability": "neutrally_stable",
                "mode": "constant_offset",
                "oscillatory": False,
                "converges_to_equilibrium": False,
            }
        return {
            "stability": "neutrally_stable",
            "mode": "undamped_oscillatory",
            "oscillatory": True,
            "converges_to_equilibrium": False,
        }
    if abs_r < 1.0:
        if r_val > 0.0:
            return {
                "stability": "asymptotically_stable",
                "mode": "monotonic_decay",
                "oscillatory": False,
                "converges_to_equilibrium": True,
            }
        return {
            "stability": "asymptotically_stable",
            "mode": "damped_oscillatory",
            "oscillatory": True,
            "converges_to_equilibrium": True,
        }
    if r_val > 0.0:
        return {
            "stability": "unstable",
            "mode": "monotonic_divergence",
            "oscillatory": False,
            "converges_to_equilibrium": False,
        }
    return {
        "stability": "unstable",
        "mode": "divergent_oscillatory",
        "oscillatory": True,
        "converges_to_equilibrium": False,
    }


def classify_conceptual_static_dynamic(
    initial_tendency: str,
    time_envelope: str,
) -> str:
    """Map qualitative static tendency and dynamic time-envelope to stability terminology.

    Valid initial_tendency: "restoring", "neutral", "diverging".
    Valid time_envelope:    "decaying", "constant", "growing".

    Enforces the classical linear stability consistency rule (Nelson 1998; FAA PHAK Ch. 5):
    positive static stability ("restoring") is a necessary condition for passive dynamic
    convergence ("decaying"). Unforced diverging static systems cannot passively decay.
    """
    valid_static = {"restoring", "neutral", "diverging"}
    valid_dynamic = {"decaying", "constant", "growing"}
    if initial_tendency not in valid_static:
        raise ValueError(f"initial_tendency must be one of {sorted(valid_static)}, got {initial_tendency!r}.")
    if time_envelope not in valid_dynamic:
        raise ValueError(f"time_envelope must be one of {sorted(valid_dynamic)}, got {time_envelope!r}.")

    if initial_tendency == "restoring":
        if time_envelope == "decaying":
            return "statically_stable_dynamically_stable"
        if time_envelope == "constant":
            return "statically_stable_dynamically_neutral"
        return "statically_stable_dynamically_unstable"
    if initial_tendency == "neutral":
        if time_envelope == "constant":
            return "statically_neutral_dynamically_neutral"
        raise ValueError(
            f"Inconsistent unforced linear combination: neutral static tendency with {time_envelope!r} envelope."
        )
    if time_envelope == "growing":
        return "statically_unstable_dynamically_unstable"
    raise ValueError(
        f"Inconsistent unforced linear combination: diverging static tendency cannot yield {time_envelope!r} envelope."
    )


def damped_discrete_oscillator_samples(
    x0: float,
    envelope_factor: float,
    angular_step_rad: float,
    steps: int,
) -> list[float]:
    """Generate dimensionless samples x_n = x_0 * rho^n * cos(n * omega).

    Illustrates qualitative damping (0 < rho < 1), undamped oscillation (rho = 1),
    and divergent oscillation (rho > 1) using abstract dimensionless parameters.
    """
    x_init = _validate_finite_real(x0, "x0")
    rho = _validate_finite_real(envelope_factor, "envelope_factor")
    omega = _validate_finite_real(angular_step_rad, "angular_step_rad")
    n_steps = _validate_steps(steps, "steps")
    if rho <= 0.0:
        raise ValueError(f"envelope_factor must be strictly positive, got {rho}.")
    samples: list[float] = []
    for n in range(n_steps + 1):
        val = x_init * (rho ** n) * math.cos(n * omega)
        if not math.isfinite(val):
            raise OverflowError("Oscillator sample overflowed finite floating-point range.")
        samples.append(val)
    return samples


def describe_principal_rotation_axis(motion_name: str) -> dict[str, str]:
    """Return canonical aerospace terminology for pitch, roll, and yaw orientations.

    Reference: NASA Glenn Research Center (Aircraft Rotations) and FAA PHAK Ch. 5.
    """
    if not isinstance(motion_name, str):
        raise TypeError("motion_name must be a string.")
    key = motion_name.strip().lower()
    mapping = {
        "pitch": {
            "motion": "pitch",
            "axis": "lateral_axis",
            "stability_category": "longitudinal_stability",
            "orientation_change": "nose_up_or_down",
        },
        "roll": {
            "motion": "roll",
            "axis": "longitudinal_axis",
            "stability_category": "lateral_stability",
            "orientation_change": "wingtip_up_or_down",
        },
        "yaw": {
            "motion": "yaw",
            "axis": "vertical_axis",
            "stability_category": "directional_stability",
            "orientation_change": "nose_left_or_right",
        },
    }
    if key not in mapping:
        raise ValueError(f"motion_name must be one of {sorted(mapping.keys())}, got {motion_name!r}.")
    return mapping[key]
