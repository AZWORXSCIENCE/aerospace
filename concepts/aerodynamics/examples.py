"""Educational computational examples for aerospace.fundamentals.aerodynamics.

Scope:
    General conceptual fluid mechanics and dimensionless aerodynamic classification
    (continuity, Reynolds number, Mach number, idealized Bernoulli pressure coefficient,
    and quantitative refutation of the equal-transit-time misconception).

Nonoperational Boundary:
    Uses abstract, dimensionless, and synthetic educational quantities. Does NOT
    design airfoils, optimize wings, size propulsion, or compute operational aircraft
    lift, drag, or performance.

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


def continuity_speed_ratio(area_ratio_a1_over_a2: float) -> float:
    """Compute dimensionless speed ratio V2 / V1 from 1D steady incompressible continuity.

    From conservation of mass A1 * V1 = A2 * V2 (constant density):
        V2 / V1 = A1 / A2.
    Input area_ratio_a1_over_a2 must be strictly positive.
    """
    ratio = _validate_finite_real(area_ratio_a1_over_a2, "area_ratio_a1_over_a2")
    if ratio <= 0.0:
        raise ValueError(f"area_ratio_a1_over_a2 must be strictly positive, got {ratio}.")
    return ratio


def dimensionless_reynolds_number(
    density: float,
    speed: float,
    characteristic_length: float,
    dynamic_viscosity: float,
) -> float:
    """Compute dimensionless Reynolds number Re = (rho * V * L) / mu.

    Inputs may be in coherent SI units (kg/m^3, m/s, m, Pa*s) or coherent
    synthetic dimensionless scales. Result is dimensionless [1].
    """
    rho = _validate_finite_real(density, "density")
    vel = _validate_finite_real(speed, "speed")
    length = _validate_finite_real(characteristic_length, "characteristic_length")
    mu = _validate_finite_real(dynamic_viscosity, "dynamic_viscosity")
    if rho <= 0.0:
        raise ValueError(f"density must be strictly positive, got {rho}.")
    if vel < 0.0:
        raise ValueError(f"speed must be non-negative, got {vel}.")
    if length <= 0.0:
        raise ValueError(f"characteristic_length must be strictly positive, got {length}.")
    if mu <= 0.0:
        raise ValueError(f"dynamic_viscosity must be strictly positive, got {mu}.")
    return (rho * vel * length) / mu


def classify_flow_regime_reynolds(reynolds_number: float) -> str:
    """Classify idealized smooth circular-pipe flow regime using Reynolds number.

    Educational reference thresholds (Reynolds 1883; geometry-dependent):
        Re < 2000          -> "laminar"
        2000 <= Re <= 4000 -> "transitional"
        Re > 4000          -> "turbulent"

    Limitation:
        Critical Reynolds numbers depend strongly on geometry, surface roughness,
        and inflow disturbances; these thresholds apply only as a textbook pipe reference.
    """
    re_val = _validate_finite_real(reynolds_number, "reynolds_number")
    if re_val < 0.0:
        raise ValueError(f"reynolds_number must be non-negative, got {re_val}.")
    if re_val < 2000.0:
        return "laminar"
    if re_val <= 4000.0:
        return "transitional"
    return "turbulent"


def dimensionless_mach_number(flow_speed: float, speed_of_sound: float) -> float:
    """Compute dimensionless Mach number M = V / a using coherent speed units."""
    vel = _validate_finite_real(flow_speed, "flow_speed")
    a_sound = _validate_finite_real(speed_of_sound, "speed_of_sound")
    if vel < 0.0:
        raise ValueError(f"flow_speed must be non-negative, got {vel}.")
    if a_sound <= 0.0:
        raise ValueError(f"speed_of_sound must be strictly positive, got {a_sound}.")
    return vel / a_sound


def classify_compressibility_regime(mach_number: float) -> str:
    """Classify conceptual aerodynamic compressibility regime by Mach number.

    Standard educational boundaries (Anderson & Cadou 2024; NASA GRC):
        0 <= M < 0.3    -> "incompressible_subsonic_approx"
        0.3 <= M < 0.8  -> "compressible_subsonic"
        0.8 <= M <= 1.2 -> "transonic"
        1.2 < M < 5.0   -> "supersonic"
        M >= 5.0        -> "hypersonic"
    """
    mach = _validate_finite_real(mach_number, "mach_number")
    if mach < 0.0:
        raise ValueError(f"mach_number must be non-negative, got {mach}.")
    if mach < 0.3:
        return "incompressible_subsonic_approx"
    if mach < 0.8:
        return "compressible_subsonic"
    if mach <= 1.2:
        return "transonic"
    if mach < 5.0:
        return "supersonic"
    return "hypersonic"


def bernoulli_dimensionless_pressure_coeff(speed_ratio_v_over_vinf: float) -> float:
    """Compute idealized Bernoulli pressure coefficient C_p = 1 - (V / V_inf)^2.

    Assumptions:
        Steady, inviscid, incompressible flow along a streamline with negligible
        elevation change and no external heat or shaft work.
        speed_ratio_v_over_vinf = V / V_inf >= 0 (dimensionless).
    """
    ratio = _validate_finite_real(speed_ratio_v_over_vinf, "speed_ratio_v_over_vinf")
    if ratio < 0.0:
        raise ValueError(f"speed_ratio_v_over_vinf must be non-negative, got {ratio}.")
    return 1.0 - (ratio * ratio)


def equal_transit_time_misconception_check(
    upper_path_ratio: float,
    observed_speed_ratio: float,
) -> dict[str, float | bool]:
    """Compare hypothetical/observed flow transit times against the equal-transit fallacy.

    Given dimensionless path-length ratio s_u / s_l > 0 and mean speed ratio V_u / V_l > 0:
        transit_time_ratio = t_u / t_l = (s_u / s_l) / (V_u / V_l).

    Demonstrates mathematically that when V_u / V_l > s_u / s_l (as shown in
    experimental streamline visualizations, Babinsky 2003 / NASA GRC), upper fluid
    parcels reach the trailing edge BEFORE lower parcels (transit_time_ratio < 1),
    refuting the equal-transit-time assumption.
    """
    path_r = _validate_finite_real(upper_path_ratio, "upper_path_ratio")
    speed_r = _validate_finite_real(observed_speed_ratio, "observed_speed_ratio")
    if path_r <= 0.0:
        raise ValueError(f"upper_path_ratio must be strictly positive, got {path_r}.")
    if speed_r <= 0.0:
        raise ValueError(f"observed_speed_ratio must be strictly positive, got {speed_r}.")
    transit_ratio = path_r / speed_r
    equal_transit_holds = math.isclose(transit_ratio, 1.0, rel_tol=1e-9, abs_tol=1e-12)
    upper_arrives_first = (not equal_transit_holds) and (transit_ratio < 1.0)
    return {
        "equal_transit_required_speed_ratio": path_r,
        "transit_time_ratio": transit_ratio,
        "equal_transit_holds": equal_transit_holds,
        "upper_arrives_first": upper_arrives_first,
    }
