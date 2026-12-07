"""Operator allocation policies kept separate from the genetic algorithm."""

from __future__ import annotations

from typing import Dict

import numpy as np

from .game_component import normalize_generation_rewards, replicator_update


class OperatorSelector:
    """Small selector interface consumed by ``GeneticAlgorithm``."""

    name = "selector"

    def __init__(self, n_operators: int, probability_floor: float = 0.10):
        self.n_operators = int(n_operators)
        self.probability_floor = float(probability_floor)
        if self.n_operators < 1:
            raise ValueError("Il faut au moins un opérateur.")
        if not 0.0 <= self.probability_floor < 1.0:
            raise ValueError("Le plancher doit appartenir à [0, 1).")
        self._probabilities = np.full(self.n_operators,
                                      1.0 / self.n_operators)

    def probabilities(self) -> np.ndarray:
        return self._probabilities.copy()

    def choose(self, rng: np.random.Generator) -> int:
        return int(rng.choice(self.n_operators, p=self._probabilities))

    def update(self, batch_info: Dict[str, object]) -> None:
        raise NotImplementedError

    def equilibrium(self) -> np.ndarray:
        return self.probabilities()


class FixedSelector(OperatorSelector):
    """Uniform fixed mixture; integer sampling preserves the v1 RNG stream."""

    name = "fixed"

    def choose(self, rng: np.random.Generator) -> int:
        return int(rng.integers(self.n_operators))

    def update(self, batch_info: Dict[str, object]) -> None:
        return None


class SingleOperatorSelector(OperatorSelector):
    """Control that always applies one selected operator."""

    name = "single"

    def __init__(self, n_operators: int, k: int):
        super(SingleOperatorSelector, self).__init__(n_operators, 0.0)
        self.k = int(k)
        self.name = "single:%d" % self.k
        if not 0 <= self.k < self.n_operators:
            raise ValueError("Indice d'opérateur hors limites.")
        self._probabilities[:] = 0.0
        self._probabilities[self.k] = 1.0

    def choose(self, rng: np.random.Generator) -> int:
        return self.k

    def update(self, batch_info: Dict[str, object]) -> None:
        return None


class RouletteSelector(OperatorSelector):
    """Adaptive credit-proportional mixture with a uniform probability floor."""

    name = "roulette"

    def __init__(self, n_operators: int = 2,
                 probability_floor: float = 0.10):
        super(RouletteSelector, self).__init__(n_operators, probability_floor)
        self.reward_memory = np.zeros(self.n_operators, dtype=float)

    def update(self, batch_info: Dict[str, object]) -> None:
        rewards = np.asarray(batch_info["rewards"], dtype=float)
        used = np.asarray(batch_info["used"], dtype=float)
        observed = used > 0.0
        self.reward_memory[observed] = rewards[observed]
        raw = self.reward_memory + 1e-6
        matched = raw / np.sum(raw)
        self._probabilities = (
            (1.0 - self.probability_floor) * matched
            + self.probability_floor / self.n_operators)


class GameSelector(OperatorSelector):
    """Congestion-game replicator over empirical operator rewards."""

    name = "game"

    def __init__(self, n_operators: int = 2, learning_rate: float = 0.35,
                 congestion: float = 0.25, probability_floor: float = 0.10,
                 reward_scaling: str = "generation_max"):
        super(GameSelector, self).__init__(n_operators, probability_floor)
        self.learning_rate = float(learning_rate)
        self.congestion = float(congestion)
        self.reward_scaling = reward_scaling
        if reward_scaling not in ("generation_max", "parent_relative"):
            raise ValueError("Normalisation de récompense inconnue.")
        if self.learning_rate < 0.0:
            raise ValueError("Le taux d'apprentissage ne peut pas être négatif.")
        self.reward_memory = np.zeros(self.n_operators, dtype=float)
        self.last_rewards = np.zeros(self.n_operators, dtype=float)

    def update(self, batch_info: Dict[str, object]) -> None:
        rewards = np.asarray(batch_info["rewards"], dtype=float)
        used = np.asarray(batch_info["used"], dtype=float)
        observed = used > 0.0
        self.reward_memory[observed] = rewards[observed]
        if self.reward_scaling == "generation_max":
            update_rewards = normalize_generation_rewards(rewards)
        else:
            update_rewards = self.reward_memory.copy()
        self.last_rewards = update_rewards
        self._probabilities = replicator_update(
            self._probabilities, update_rewards, self.learning_rate,
            self.congestion, self.probability_floor)

    def equilibrium(self) -> np.ndarray:
        from .game_component import equilibrium_distribution
        return equilibrium_distribution(self.last_rewards, self.congestion)
