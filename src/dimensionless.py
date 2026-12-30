"""
Dimensionless parameters for microfluidic flow.
"""

def hydraulic_diameter(width, height):
    """Calculate hydraulic diameter of a rectangular channel."""
    if width <= 0 or height <= 0:
        raise ValueError("Width and height must be positive.")

    return (2 * width * height) / (width + height)


def reynolds_number(density, velocity, hydraulic_diameter, viscosity):
    """Calculate Reynolds number."""
    if density <= 0 or viscosity <= 0:
        raise ValueError("Density and viscosity must be positive.")

    return (
        density * velocity * hydraulic_diameter
    ) / viscosity


def peclet_number(velocity, length, diffusivity):
    """Calculate Péclet number."""
    if length <= 0 or diffusivity <= 0:
        raise ValueError("Length and diffusivity must be positive.")

    return (velocity * length) / diffusivity
def damkohler_number(
    rate_constant,
    reference_concentration,
    length,
    velocity
):
    """Calculate Damköhler number for a second-order reaction."""

    if rate_constant <= 0:
        raise ValueError("Rate constant must be positive.")

    if reference_concentration <= 0:
        raise ValueError("Reference concentration must be positive.")

    if length <= 0 or velocity <= 0:
        raise ValueError("Length and velocity must be positive.")

    return (
        rate_constant
        * reference_concentration
        * length
    ) / velocity