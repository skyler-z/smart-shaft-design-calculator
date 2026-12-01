import math


def calculate_shaft_diameter(
    bending_moment,
    torque,
    allowable_shear_stress
):
    """Calculate solid circular shaft diameter using maximum
    shear stress theory. All inputs use N.mm and N/mm².
    """

    if bending_moment < 0 or torque < 0:
        raise ValueError("Moments and torque cannot be negative.")

    if allowable_shear_stress <= 0:
        raise ValueError("Allowable shear stress must be positive.")

    equivalent_twisting_moment = math.sqrt(
        bending_moment**2 + torque**2
    )

    diameter = (
        (16 * equivalent_twisting_moment)
        / (math.pi * allowable_shear_stress)
    ) ** (1 / 3)

    return {
        "equivalent_twisting_moment": equivalent_twisting_moment,
        "required_diameter": diameter
    }


def calculate_shear_stress(torque, diameter):
    """Maximum shear stress in a solid circular shaft, N/mm²."""

    if diameter <= 0:
        raise ValueError("Diameter must be positive.")

    return (16 * abs(torque)) / (math.pi * diameter**3)


def calculate_factor_of_safety(
    allowable_shear_stress,
    actual_shear_stress
):
    """Calculate factor of safety."""

    if allowable_shear_stress <= 0:
        raise ValueError("Allowable stress must be positive.")

    if actual_shear_stress <= 0:
        raise ValueError("Actual stress must be positive.")

    return allowable_shear_stress / actual_shear_stress