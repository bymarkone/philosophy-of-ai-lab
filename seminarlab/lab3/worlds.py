"""A world you can see. A world is a few humps: groups of people (or things)
that each cluster around a typical value. The shape the humps add up to is
the distribution. A model fitted to data is a guessed world of the same kind."""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Hump:
    """One group: what share of everyone it is, its typical value, and how
    far its members stray from that value."""

    name: str
    share: float
    centre: float
    spread: float


@dataclass(frozen=True)
class World:
    humps: tuple[Hump, ...]
    unit: str = "minutes"

    def __post_init__(self) -> None:
        if not self.humps:
            raise ValueError("a world needs at least one hump")
        if any(h.share <= 0 or h.spread <= 0 for h in self.humps):
            raise ValueError("every hump needs a share and a spread above zero")
        object.__setattr__(self, "humps", tuple(self.humps))

    @property
    def shares(self) -> np.ndarray:
        """The shares, scaled so that they add up to one."""
        raw = np.array([h.share for h in self.humps], float)
        return raw / raw.sum()

    def height(self, x: np.ndarray | float) -> np.ndarray:
        """How common the value x is: the height of the shape at x."""
        x = np.asarray(x, float)
        total = np.zeros_like(x)
        for share, h in zip(self.shares, self.humps):
            z = (x - h.centre) / h.spread
            total = total + share * np.exp(-0.5 * z * z) / (h.spread * math.sqrt(2 * math.pi))
        return total

    def ask(self, people: int, seed: int = 0) -> np.ndarray:
        """Ask this many people. Each one first falls into a group, then gets
        a value around that group's centre. Asking more people with the same
        seed keeps the ones already asked and adds new ones."""
        falls = np.random.default_rng([seed, 0]).random(people)
        strays = np.random.default_rng([seed, 1]).standard_normal(people)
        group = np.minimum(np.searchsorted(np.cumsum(self.shares), falls), len(self.humps) - 1)
        centres = np.array([h.centre for h in self.humps])[group]
        spreads = np.array([h.spread for h in self.humps])[group]
        return centres + spreads * strays

    def share_between(self, low: float, high: float) -> float:
        """The share of everyone whose value lies between low and high."""
        def below(x: float, h: Hump) -> float:
            return 0.5 * (1 + math.erf((x - h.centre) / (h.spread * math.sqrt(2))))
        return float(sum(s * (below(high, h) - below(low, h)) for s, h in zip(self.shares, self.humps)))

    def span(self) -> tuple[float, float]:
        """A range wide enough to show the whole shape."""
        low = min(h.centre - 3.5 * h.spread for h in self.humps)
        high = max(h.centre + 3.5 * h.spread for h in self.humps)
        return low, high


COMMUTE = World((
    Hump("Old Town, on foot", share=0.4, centre=12, spread=3),
    Hump("Hillside, by train", share=0.6, centre=50, spread=6),
))
SCENERY = {"river": (25.0, 35.0), "railway": 50.0}      # what else is on the map of that city

# The worlds of the guessing game. Do not read these before you play.
_MYSTERIES: tuple[tuple[str, World], ...] = (
    ("three groups of about the same size",
     World((Hump("a", 1, 20, 5), Hump("b", 1, 50, 5), Hump("c", 1, 80, 5)), unit="")),
    ("a big crowd, and a small group far away from it",
     World((Hump("crowd", 0.92, 30, 6), Hump("few", 0.08, 78, 4)), unit="")),
    ("most are low, and a long tail runs out to the right",
     World((Hump("a", 0.5, 12, 4), Hump("b", 0.3, 24, 8), Hump("c", 0.2, 50, 15)), unit="")),
    ("two groups so close that they look like one",
     World((Hump("a", 0.5, 42, 7), Hump("b", 0.5, 58, 7)), unit="")),
    ("one narrow spike on top of a wide, flat crowd",
     World((Hump("wide", 0.7, 50, 20), Hump("spike", 0.3, 50, 2)), unit="")),
)


def mystery_count() -> int:
    return len(_MYSTERIES)


def mystery(number: int) -> tuple[str, World]:
    """World number 1, 2, ... of the guessing game, with a line that describes it."""
    if not 1 <= number <= len(_MYSTERIES):
        raise ValueError(f"there are {len(_MYSTERIES)} mystery worlds, numbered from 1")
    return _MYSTERIES[number - 1]
