"""Educational computational examples for aerospace.fundamentals.orbital-mechanics.

Scope:
    Idealized natural Newtonian two-body orbital geometry, Kepler's laws,
    specific mechanical energy, specific angular momentum, and conservation-law
    invariants for synthetic or natural astronomical celestial systems.

Nonoperational Boundary:
    Assumes idealized isolated two-body point-mass Newtonian gravitation without
    perturbations or thrust. Uses normalized celestial parameters or natural
    astronomical systems. Does NOT compute spacecraft launches, transfers, maneuvers,
    targeting, interception, guidance, or operational mission plans.

Standard Library Only | Offline | Deterministic | No Side Effects on Import.
"""

from __future__ import annotations

import math


def _validate_finite_real(value: float, name: str) -> float:
    """Validate that a numeric input is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}.")
    return result


def _validate_bound_orbit(semimajor_axis: float, eccentricity: float) -> tuple[float, float]:
    """Validate semimajor axis a > 0 and bound elliptical eccentricity 0 <= e < 1."""
    a_val = _validate_finite_real(semimajor_axis, "semimajor_axis")
    e_val = _validate_finite_real(eccentricity, "eccentricity")
    if a_val <= 0.0:
        raise ValueError(f"semimajor_axis must be strictly positive, got {a_val}.")
    if e_val < 0.0 or e_val >= 1.0:
        raise ValueError(f"eccentricity for a bound orbit must satisfy 0 <= e < 1, got {e_val}.")
    return (a_val, e_val)


def ellipse_apsidal_distances(semimajor_axis: float, eccentricity: float) -> tuple[float, float]:
    """Compute periapsis r_p = a(1 - e) and apoapsis r_a = a(1 + e) for a bound ellipse."""
    a_val, e_val = _validate_bound_orbit(semimajor_axis, eccentricity)
    return (a_val * (1.0 - e_val), a_val * (1.0 + e_val))


def ellipse_semiminor_and_latus_rectum(
    semimajor_axis: float,
    eccentricity: float,
) -> tuple[float, float]:
    """Compute semiminor axis b = a*sqrt(1 - e^2) and semi-latus rectum p = a(1 - e^2)."""
    a_val, e_val = _validate_bound_orbit(semimajor_axis, eccentricity)
    one_minus_e2 = 1.0 - (e_val * e_val)
    return (a_val * math.sqrt(one_minus_e2), a_val * one_minus_e2)


def conic_orbital_radius(
    semimajor_axis: float,
    eccentricity: float,
    true_anomaly_rad: float,
) -> float:
    """Evaluate polar conic equation r(nu) = a(1 - e^2) / (1 + e*cos(nu)) for 0 <= e < 1."""
    a_val, e_val = _validate_bound_orbit(semimajor_axis, eccentricity)
    nu = _validate_finite_real(true_anomaly_rad, "true_anomaly_rad")
    p_val = a_val * (1.0 - e_val * e_val)
    return p_val / (1.0 + e_val * math.cos(nu))


def kepler_third_law_period(semimajor_axis: float, mu: float) -> float:
    """Compute idealized two-body orbital period T = 2*pi*sqrt(a^3 / mu).

    Uses coherent length and time units (e.g., normalized units with mu = 4*pi^2
    for AU/yr/M_sun, normalized mu = 1, or SI m^3/s^2 for natural celestial bodies).
    """
    a_val = _validate_finite_real(semimajor_axis, "semimajor_axis")
    mu_val = _validate_finite_real(mu, "mu")
    if a_val <= 0.0:
        raise ValueError(f"semimajor_axis must be strictly positive, got {a_val}.")
    if mu_val <= 0.0:
        raise ValueError(f"mu must be strictly positive, got {mu_val}.")
    return 2.0 * math.pi * math.sqrt((a_val ** 3) / mu_val)


def vis_viva_speed(radius: float, semimajor_axis: float, mu: float) -> float:
    """Compute bound two-body orbital speed v = sqrt(mu * (2/r - 1/a)).

    Requires 0 < r < 2*a (physically achievable non-degenerate radial range of
    a bound ellipse satisfying r_p <= r <= r_a < 2*a).
    """
    r_val = _validate_finite_real(radius, "radius")
    a_val = _validate_finite_real(semimajor_axis, "semimajor_axis")
    mu_val = _validate_finite_real(mu, "mu")
    if a_val <= 0.0:
        raise ValueError(f"semimajor_axis must be strictly positive, got {a_val}.")
    if mu_val <= 0.0:
        raise ValueError(f"mu must be strictly positive, got {mu_val}.")
    if r_val <= 0.0 or r_val >= 2.0 * a_val:
        raise ValueError(
            f"radius for a non-degenerate bound orbit must satisfy 0 < r < 2*a ({2.0 * a_val}), got {r_val}."
        )
    return math.sqrt(mu_val * (2.0 / r_val - 1.0 / a_val))


def specific_orbital_energy_and_angular_momentum(
    semimajor_axis: float,
    eccentricity: float,
    mu: float,
) -> tuple[float, float]:
    """Compute bound-orbit specific mechanical energy eps = -mu/(2a) and h = sqrt(mu*a*(1-e^2))."""
    a_val, e_val = _validate_bound_orbit(semimajor_axis, eccentricity)
    mu_val = _validate_finite_real(mu, "mu")
    if mu_val <= 0.0:
        raise ValueError(f"mu must be strictly positive, got {mu_val}.")
    specific_energy = -mu_val / (2.0 * a_val)
    specific_h = math.sqrt(mu_val * a_val * (1.0 - e_val * e_val))
    return (specific_energy, specific_h)


def verify_two_body_invariants_at_apsides(
    semimajor_axis: float,
    eccentricity: float,
    mu: float,
) -> dict[str, float]:
    """Compute energy, angular momentum, and areal velocity at periapsis and apoapsis.

    Demonstrates conservation of specific mechanical energy (eps_p == eps_a == -mu/(2a))
    and Kepler's second law (h_p == h_a == 2 * dA/dt) across opposite ends of an ellipse.
    """
    a_val, e_val = _validate_bound_orbit(semimajor_axis, eccentricity)
    mu_val = _validate_finite_real(mu, "mu")
    if mu_val <= 0.0:
        raise ValueError(f"mu must be strictly positive, got {mu_val}.")
    r_p, r_a = ellipse_apsidal_distances(a_val, e_val)
    v_p = vis_viva_speed(r_p, a_val, mu_val)
    v_a = vis_viva_speed(r_a, a_val, mu_val)
    eps_p = 0.5 * v_p * v_p - mu_val / r_p
    eps_a = 0.5 * v_a * v_a - mu_val / r_a
    h_p = r_p * v_p
    h_a = r_a * v_a
    return {
        "r_p": r_p,
        "r_a": r_a,
        "v_p": v_p,
        "v_a": v_a,
        "energy_periapsis": eps_p,
        "energy_apoapsis": eps_a,
        "h_periapsis": h_p,
        "h_apoapsis": h_a,
        "areal_velocity": 0.5 * h_p,
    }
