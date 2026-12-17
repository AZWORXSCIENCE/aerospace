"""Educational computational examples for aerospace.fundamentals.flight-forces.

Scope:
    Abstract, dimensionless 2D vector arithmetic, idealized four-force resultant
    composition, equilibrium classification, and Newton's second law demonstration.

Coordinate Convention (Wind/Airflow-Aligned 2D Level Idealization):
    +x : forward (along flight direction, opposite to relative airflow)
    +y : upward (perpendicular to horizontal flight direction)
    Thrust = (+T*, 0), Drag = (-D*, 0), Lift = (0, +L*), Weight = (0, -W*).

Nonoperational Boundary:
    All force and mass quantities are abstract dimensionless classroom symbols.
    Does NOT compute actual aircraft thrust, performance, takeoff/landing distances,
    stall speeds, load factors, or propulsion specifications.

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


def add_vectors_2d(vectors: list[tuple[float, float]]) -> tuple[float, float]:
    """Compute the 2D vector sum of a finite list of dimensionless (fx, fy) pairs."""
    if not isinstance(vectors, (list, tuple)):
        raise TypeError("vectors must be a list or tuple of 2D numeric pairs.")
    if len(vectors) > 1000:
        raise ValueError("vectors exceeds bounded educational size limit (1000).")
    sum_x = 0.0
    sum_y = 0.0
    for idx, vec in enumerate(vectors):
        if not isinstance(vec, (list, tuple)) or len(vec) != 2:
            raise ValueError(f"Element at index {idx} must be a 2-element pair (fx, fy).")
        fx = _validate_finite_real(vec[0], f"vectors[{idx}][0]")
        fy = _validate_finite_real(vec[1], f"vectors[{idx}][1]")
        sum_x += fx
        sum_y += fy
    return (sum_x, sum_y)


def vector_magnitude_2d(fx: float, fy: float) -> float:
    """Compute Euclidean magnitude ||F|| = sqrt(fx^2 + fy^2) of a 2D vector."""
    vx = _validate_finite_real(fx, "fx")
    vy = _validate_finite_real(fy, "fy")
    return math.hypot(vx, vy)


def four_force_resultant(
    lift: float,
    weight: float,
    drag: float,
    thrust: float,
) -> tuple[float, float]:
    """Compute net dimensionless force (Fx_net, Fy_net) in an idealized 4-force diagram.

    Sign convention:
        Fx_net = thrust - drag
        Fy_net = lift - weight
    All four scalar force magnitudes must be finite and non-negative.
    """
    l_val = _validate_finite_real(lift, "lift")
    w_val = _validate_finite_real(weight, "weight")
    d_val = _validate_finite_real(drag, "drag")
    t_val = _validate_finite_real(thrust, "thrust")
    for name, val in (("lift", l_val), ("weight", w_val), ("drag", d_val), ("thrust", t_val)):
        if val < 0.0:
            raise ValueError(f"{name} magnitude must be non-negative, got {val}.")
    return (t_val - d_val, l_val - w_val)


def classify_force_balance(
    lift: float,
    weight: float,
    drag: float,
    thrust: float,
    tol: float = 1e-12,
) -> dict[str, object]:
    """Classify translational balance in the idealized 2D four-force point-mass model.

    Limitation:
        Zero net force implies constant velocity (translational equilibrium) only under
        point-mass idealization; rotational moments and 3D coupling are not modeled.
    """
    tol_val = _validate_finite_real(tol, "tol")
    if tol_val < 0.0:
        raise ValueError(f"tol must be non-negative, got {tol_val}.")
    fx_net, fy_net = four_force_resultant(lift, weight, drag, thrust)

    if abs(fx_net) <= tol_val:
        horiz = "balanced"
    elif fx_net > 0.0:
        horiz = "forward_acceleration"
    else:
        horiz = "backward_deceleration"

    if abs(fy_net) <= tol_val:
        vert = "balanced"
    elif fy_net > 0.0:
        vert = "upward_acceleration"
    else:
        vert = "downward_acceleration"

    return {
        "net_fx": fx_net,
        "net_fy": fy_net,
        "net_magnitude": math.hypot(fx_net, fy_net),
        "horizontal_state": horiz,
        "vertical_state": vert,
        "in_equilibrium": (horiz == "balanced") and (vert == "balanced"),
    }


def dimensionless_acceleration_2d(
    net_fx: float,
    net_fy: float,
    mass_star: float,
) -> tuple[float, float]:
    """Compute abstract 2D acceleration a* = F_net* / m* from Newton's second law."""
    fx = _validate_finite_real(net_fx, "net_fx")
    fy = _validate_finite_real(net_fy, "net_fy")
    m_val = _validate_finite_real(mass_star, "mass_star")
    if m_val <= 0.0:
        raise ValueError(f"mass_star must be strictly positive, got {m_val}.")
    return (fx / m_val, fy / m_val)


def resolve_force_components(magnitude: float, angle_deg: float) -> tuple[float, float]:
    """Resolve an abstract dimensionless force vector into Cartesian (Fx, Fy) components.

    angle_deg is measured counterclockwise from the +x axis in degrees.
    """
    mag = _validate_finite_real(magnitude, "magnitude")
    ang = _validate_finite_real(angle_deg, "angle_deg")
    if mag < 0.0:
        raise ValueError(f"magnitude must be non-negative, got {mag}.")
    rad = math.radians(ang)
    return (mag * math.cos(rad), mag * math.sin(rad))
