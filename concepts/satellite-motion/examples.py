"""Educational computational examples for aerospace.fundamentals.satellite-motion.

Scope:
    Natural planet-moon orbital period scaling, mean motion, 3D orbital plane
    inclination geometry, mean-motion and three-body Laplace resonance checks,
    and coplanar synodic relative-alignment periods for natural or synthetic
    celestial satellite systems.

Nonoperational Boundary:
    Strictly educational natural celestial geometry and normalized orbital ratios.
    Does NOT perform real-time artificial satellite tracking, ephemeris propagation,
    ground-track generation, collision avoidance, maneuver planning, or guidance.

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


def kepler_period_ratio_from_semimajor_axes(a1: float, a2: float) -> float:
    """Compute dimensionless Keplerian period ratio T2 / T1 = (a2 / a1)^(3/2).

    Assumes two natural satellites of negligible mass compared to the same
    central planet (m_1, m_2 << M_planet) moving under idealized Newtonian gravity.
    """
    a1_val = _validate_finite_real(a1, "a1")
    a2_val = _validate_finite_real(a2, "a2")
    if a1_val <= 0.0:
        raise ValueError(f"a1 must be strictly positive, got {a1_val}.")
    if a2_val <= 0.0:
        raise ValueError(f"a2 must be strictly positive, got {a2_val}.")
    return (a2_val / a1_val) ** 1.5


def semimajor_axis_ratio_from_period_ratio(period_ratio_t2_over_t1: float) -> float:
    """Compute inverse Keplerian scaling a2 / a1 = (T2 / T1)^(2/3) for same primary."""
    t_ratio = _validate_finite_real(period_ratio_t2_over_t1, "period_ratio_t2_over_t1")
    if t_ratio <= 0.0:
        raise ValueError(f"period_ratio_t2_over_t1 must be strictly positive, got {t_ratio}.")
    return t_ratio ** (2.0 / 3.0)


def mean_motion_from_period(period: float) -> float:
    """Compute mean orbital angular rate n = 2*pi / T (rad per unit time)."""
    t_val = _validate_finite_real(period, "period")
    if t_val <= 0.0:
        raise ValueError(f"period must be strictly positive, got {t_val}.")
    return (2.0 * math.pi) / t_val


def classify_orbital_inclination(inclination_deg: float, tol: float = 1e-12) -> str:
    """Classify orbital plane inclination i in [0, 180] degrees geometrically.

    Reference convention (Curtis 2020 Ch. 4; Murray & Dermott 1999 Ch. 2):
        i = 0 deg        -> "equatorial_prograde"
        0 < i < 90 deg   -> "inclined_prograde"
        i = 90 deg       -> "polar"
        90 < i < 180 deg -> "inclined_retrograde"
        i = 180 deg      -> "equatorial_retrograde"
    """
    inc = _validate_finite_real(inclination_deg, "inclination_deg")
    tol_val = _validate_finite_real(tol, "tol")
    if tol_val < 0.0:
        raise ValueError(f"tol must be non-negative, got {tol_val}.")
    if inc < 0.0 or inc > 180.0:
        raise ValueError(f"inclination_deg must lie in [0, 180], got {inc}.")
    if inc <= tol_val:
        return "equatorial_prograde"
    if abs(inc - 90.0) <= tol_val:
        return "polar"
    if abs(inc - 180.0) <= tol_val:
        return "equatorial_retrograde"
    if inc < 90.0:
        return "inclined_prograde"
    return "inclined_retrograde"


def orbital_plane_normal_vector(
    inclination_deg: float,
    ascending_node_deg: float,
) -> tuple[float, float, float]:
    """Compute unit angular-momentum normal vector h_hat of an inclined orbital plane.

    Standard celestial coordinate frame (z along reference north pole, x along
    reference vernal/equatorial direction):
        h_hat = (sin(Omega)*sin(i), -cos(Omega)*sin(i), cos(i)).
    Invariant: ||h_hat|| = 1 for all valid angles.
    """
    inc = _validate_finite_real(inclination_deg, "inclination_deg")
    omega = _validate_finite_real(ascending_node_deg, "ascending_node_deg")
    if inc < 0.0 or inc > 180.0:
        raise ValueError(f"inclination_deg must lie in [0, 180], got {inc}.")
    i_rad = math.radians(inc)
    om_rad = math.radians(omega)
    hx = math.sin(om_rad) * math.sin(i_rad)
    hy = -math.cos(om_rad) * math.sin(i_rad)
    hz = math.cos(i_rad)
    return (hx, hy, hz)


def check_mean_motion_resonance(
    period_inner: float,
    period_outer: float,
    p_outer_orbits: int,
    q_inner_orbits: int,
    tolerance: float = 0.02,
) -> dict[str, float | bool]:
    """Evaluate closeness of two natural satellite periods to a q:p mean-motion resonance.

    In an ideal q:p resonance, the inner moon completes q orbits while the outer moon
    completes p orbits (q > p >= 1), giving ideal T_outer / T_inner = q / p.
    """
    t_in = _validate_finite_real(period_inner, "period_inner")
    t_out = _validate_finite_real(period_outer, "period_outer")
    tol_val = _validate_finite_real(tolerance, "tolerance")
    if t_in <= 0.0 or t_out <= 0.0:
        raise ValueError("Both orbital periods must be strictly positive.")
    if t_in >= t_out:
        raise ValueError(f"period_inner ({t_in}) must be strictly less than period_outer ({t_out}).")
    if isinstance(p_outer_orbits, bool) or not isinstance(p_outer_orbits, int):
        raise TypeError("p_outer_orbits must be an integer.")
    if isinstance(q_inner_orbits, bool) or not isinstance(q_inner_orbits, int):
        raise TypeError("q_inner_orbits must be an integer.")
    if p_outer_orbits < 1 or q_inner_orbits <= p_outer_orbits:
        raise ValueError("Integers must satisfy 1 <= p_outer_orbits < q_inner_orbits.")
    if tol_val < 0.0:
        raise ValueError(f"tolerance must be non-negative, got {tol_val}.")

    observed_ratio = t_out / t_in
    target_ratio = q_inner_orbits / p_outer_orbits
    rel_dev = abs(observed_ratio - target_ratio) / target_ratio
    return {
        "observed_period_ratio": observed_ratio,
        "target_period_ratio": target_ratio,
        "relative_deviation": rel_dev,
        "within_tolerance": rel_dev <= tol_val,
    }


def laplace_resonance_residual(
    period_1: float,
    period_2: float,
    period_3: float,
) -> float:
    """Compute normalized three-body Laplace resonance residual (n1 - 3*n2 + 2*n3) / n1.

    Here n_k = 2*pi / T_k is the mean motion of satellite k (ordered inner to outer).
    Equals 0 identically for an exact 4:2:1 period hierarchy (T1 : T2 : T3 = 1 : 2 : 4),
    and is ~ -1.41e-7 for Jupiter's Galilean moons Io, Europa, and Ganymede.
    """
    t1 = _validate_finite_real(period_1, "period_1")
    t2 = _validate_finite_real(period_2, "period_2")
    t3 = _validate_finite_real(period_3, "period_3")
    if t1 <= 0.0 or t2 <= 0.0 or t3 <= 0.0:
        raise ValueError("All three orbital periods must be strictly positive.")
    n1 = mean_motion_from_period(t1)
    n2 = mean_motion_from_period(t2)
    n3 = mean_motion_from_period(t3)
    return (n1 - 3.0 * n2 + 2.0 * n3) / n1


def synodic_period_coplanar_prograde(
    period_inner: float,
    period_outer: float,
) -> float:
    """Compute synodic alignment period T_syn = (T_in * T_out) / (T_out - T_in).

    Describes relative apparent conjunction period between two coplanar prograde
    circular bodies (e.g., two natural moons or a rotating observer and a moon).
    """
    t_in = _validate_finite_real(period_inner, "period_inner")
    t_out = _validate_finite_real(period_outer, "period_outer")
    if t_in <= 0.0 or t_out <= 0.0:
        raise ValueError("Both periods must be strictly positive.")
    if t_in >= t_out:
        raise ValueError(f"period_inner ({t_in}) must be strictly less than period_outer ({t_out}).")
    return (t_in * t_out) / (t_out - t_in)
