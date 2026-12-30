"""
Reaction kinetics for the microfluidic system.

Reaction: A + B -> P
Rate law: r = k * CA * CB
"""

def reaction_rate(k, CA, CB):
    """Calculate the second-order reaction rate."""

    if k < 0:
        raise ValueError("Rate constant cannot be negative.")

    if CA < 0 or CB < 0:
        raise ValueError("Concentrations cannot be negative.")

    return k * CA * CB


def species_rates(k, CA, CB):
    """Calculate concentration change rates of A, B and P."""

    rate = reaction_rate(k, CA, CB)

    return {
        "A": -rate,
        "B": -rate,
        "P": rate
    }