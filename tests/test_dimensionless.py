import pytest

from src.dimensionless import (
    hydraulic_diameter,
    reynolds_number,
    peclet_number
)


def test_hydraulic_diameter():
    result = hydraulic_diameter(100e-6, 50e-6)
    assert result == pytest.approx(66.6667e-6, rel=1e-4)


def test_reynolds_number():
    result = reynolds_number(
        density=1000,
        velocity=0.01,
        hydraulic_diameter=66.6667e-6,
        viscosity=0.001
    )
    assert result == pytest.approx(0.666667, rel=1e-4)


def test_peclet_number():
    result = peclet_number(
        velocity=0.01,
        length=0.01,
        diffusivity=1e-9
    )
    assert result == pytest.approx(100000)


def test_invalid_channel_dimensions():
    with pytest.raises(ValueError):
        hydraulic_diameter(-100e-6, 50e-6)


def test_invalid_viscosity():
    with pytest.raises(ValueError):
        reynolds_number(1000, 0.01, 66e-6, 0)
def test_damkohler_number():
    from src.dimensionless import damkohler_number

    result = damkohler_number(
        rate_constant=0.1,
        reference_concentration=10,
        length=0.01,
        velocity=0.01
    )

    assert result == pytest.approx(1.0)