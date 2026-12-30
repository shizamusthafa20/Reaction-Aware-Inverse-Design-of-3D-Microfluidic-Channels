import pytest

from src.reaction import reaction_rate, species_rates


def test_reaction_rate():
    result = reaction_rate(0.1, 10, 20)
    assert result == pytest.approx(20)


def test_species_rates():
    result = species_rates(0.1, 10, 20)

    assert result["A"] == pytest.approx(-20)
    assert result["B"] == pytest.approx(-20)
    assert result["P"] == pytest.approx(20)


def test_negative_concentration():
    with pytest.raises(ValueError):
        reaction_rate(0.1, -10, 20)


def test_negative_rate_constant():
    with pytest.raises(ValueError):
        reaction_rate(-0.1, 10, 20)