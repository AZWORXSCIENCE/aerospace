"""Educational computational examples for aerospace.fundamentals.atmosphere.

Scope:
    Civilian aerospace scientific literacy and introductory atmospheric physics.
    Provides exact SI unit conversions, conceptual thermal-layer classification,
    and purely synthetic dimensionless thermodynamic/hydrostatic ratios.

Nonoperational Boundary:
    These functions use idealized models and synthetic or dimensionless inputs.
    They MUST NOT be used for operational aviation altitude-performance tables,
    altimeter calibration, flight planning, weather forecasting, or safety-critical
    decisions.

Standard Library Only | Offline | Deterministic | No Side Effects on Import.
"""

from __future__ import annotations

import math

ABSOLUTE_ZERO_C: float = -273.15
KELVIN_OFFSET: float = 273.15
HPA_TO_PA: float = 100.0


def _validate_finite_real(value: float, name: str) -> float:
    """Validate that a numeric input is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}.")
    return result


def celsius_to_kelvin(temp_c: float) -> float:
    """Convert Celsius temperature to SI thermodynamic temperature in kelvin.

    Definition (BIPM SI Brochure, 9th ed.): T / K = t / degC + 273.15.
    Rejects temperatures below physical absolute zero (-273.15 degC).
    """
    t_c = _validate_finite_real(temp_c, "temp_c")
    if t_c < ABSOLUTE_ZERO_C:
        raise ValueError(f"temp_c must be >= {ABSOLUTE_ZERO_C} degC, got {t_c}.")
    return t_c + KELVIN_OFFSET


def pressure_hpa_to_pa(pressure_hpa: float) -> float:
    """Convert pressure from hectopascals (hPa) to SI pascals (Pa).

    Exact SI prefix relation: 1 hPa = 100 Pa (1 Pa = 1 N/m^2 = 1 kg/(m*s^2)).
    """
    p_hpa = _validate_finite_real(pressure_hpa, "pressure_hpa")
    if p_hpa < 0.0:
        raise ValueError(f"pressure_hpa must be non-negative, got {p_hpa}.")
    return p_hpa * HPA_TO_PA


def classify_earth_atmosphere_layer(altitude_km: float) -> str:
    """Classify an idealized mid-latitude geometric altitude into Earth's thermal layers.

    Uses canonical educational reference boundaries (NOAA JetStream / USSA 1976):
        [0, 12) km       -> "troposphere" (real tropopause varies ~6 km poles to ~20 km equator)
        [12, 50) km      -> "stratosphere"
        [50, 85) km      -> "mesosphere"
        [85, 600) km     -> "thermosphere"
        [600, 10000] km  -> "exosphere"
        > 10000 km       -> "interplanetary_space"

    Limitations:
        Real pause altitudes vary strongly with latitude, season, weather, and solar activity.
    """
    alt = _validate_finite_real(altitude_km, "altitude_km")
    if alt < 0.0:
        raise ValueError(f"altitude_km must be non-negative, got {alt}.")
    if alt < 12.0:
        return "troposphere"
    if alt < 50.0:
        return "stratosphere"
    if alt < 85.0:
        return "mesosphere"
    if alt < 600.0:
        return "thermosphere"
    if alt <= 10000.0:
        return "exosphere"
    return "interplanetary_space"


def dimensionless_ideal_gas_density_ratio(
    pressure_ratio: float,
    temperature_ratio: float,
) -> float:
    """Compute dimensionless air density ratio rho / rho_ref for an ideal gas.

    Assumptions:
        - Ideal gas equation of state: P = rho * R_specific * T.
        - Fixed molecular composition (constant specific gas constant R_specific).
        - Synthetic dimensionless ratios: pressure_ratio = P / P_ref > 0,
          temperature_ratio = T / T_ref > 0.

    Returns:
        Dimensionless ratio rho / rho_ref = (P / P_ref) / (T / T_ref).
    """
    p_ratio = _validate_finite_real(pressure_ratio, "pressure_ratio")
    t_ratio = _validate_finite_real(temperature_ratio, "temperature_ratio")
    if p_ratio <= 0.0:
        raise ValueError(f"pressure_ratio must be strictly positive, got {p_ratio}.")
    if t_ratio <= 0.0:
        raise ValueError(f"temperature_ratio must be strictly positive, got {t_ratio}.")
    return p_ratio / t_ratio


def dimensionless_isothermal_pressure_ratio(normalized_height: float) -> float:
    """Compute dimensionless hydrostatic pressure ratio P / P_ref = exp(-z / H).

    Assumptions:
        - Idealized isothermal hydrostatic column (constant T, g, and molar mass M).
        - normalized_height = z / H >= 0 is dimensionless altitude in scale heights.
        - Not valid as an operational Earth atmosphere profile where T varies with z.
    """
    zeta = _validate_finite_real(normalized_height, "normalized_height")
    if zeta < 0.0:
        raise ValueError(f"normalized_height must be non-negative, got {zeta}.")
    if zeta > 700.0:
        raise ValueError("normalized_height exceeds safe educational domain (<= 700.0).")
    return math.exp(-zeta)


def dimensionless_scale_height_ratio(
    temperature_ratio: float,
    gravity_ratio: float,
    molar_mass_ratio: float,
) -> float:
    """Compute dimensionless scale-height ratio H / H_ref for planetary comparison.

    From H = (R * T) / (M * g), for synthetic planetary atmosphere ratios:
        H / H_ref = (T / T_ref) / ((g / g_ref) * (M / M_ref)).
    All inputs are strictly positive dimensionless ratios.
    """
    t_r = _validate_finite_real(temperature_ratio, "temperature_ratio")
    g_r = _validate_finite_real(gravity_ratio, "gravity_ratio")
    m_r = _validate_finite_real(molar_mass_ratio, "molar_mass_ratio")
    if t_r <= 0.0:
        raise ValueError(f"temperature_ratio must be strictly positive, got {t_r}.")
    if g_r <= 0.0:
        raise ValueError(f"gravity_ratio must be strictly positive, got {g_r}.")
    if m_r <= 0.0:
        raise ValueError(f"molar_mass_ratio must be strictly positive, got {m_r}.")
    return t_r / (g_r * m_r)
