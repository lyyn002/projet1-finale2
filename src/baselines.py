"""Constructeurs nommés des méthodes de référence."""

from __future__ import annotations

from .base_algo import GeneticAlgorithm
from .operator_selectors import (FixedSelector, RouletteSelector,
                                 SingleOperatorSelector)


def make_baseline(name: str, **kwargs) -> GeneticAlgorithm:
    """Build a fixed, roulette, or single-operator baseline."""
    n_operators = int(kwargs.pop("n_operators", 5))
    probability_floor = float(kwargs.get("probability_floor", 0.10))
    if name == "fixed":
        selector = FixedSelector(n_operators, probability_floor)
    elif name == "roulette":
        selector = RouletteSelector(n_operators, probability_floor)
    elif name.startswith("single:"):
        selector = SingleOperatorSelector(n_operators, int(name.split(":", 1)[1]))
    else:
        raise ValueError("Baseline inconnue: " + name)
    return GeneticAlgorithm(selector=selector, **kwargs)
