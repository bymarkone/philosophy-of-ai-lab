"""Part D: can we trust what a machine learned? A small made-up world of
mushrooms, three machines that learn to tell the poisonous from the edible,
and a way to count how much a machine is able to fit at all.

A mushroom is two numbers: how wide its cap is and how tall its stem is,
both in centimetres. The world decides which are poisonous by a rule the
machines are never told, and then gets about one in eight wrong on purpose:
nature is not tidy."""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from itertools import product

import numpy as np

from seminarlab.lab2.perceptron import Perceptron, new_perceptron

SMALLEST, LARGEST = 2.0, 14.0        # centimetres, for cap and for stem
ODD_ONES = 0.12                      # the share of mushrooms that break the world's rule
SEEN, NEW = 60, 2000                 # mushrooms to learn from, and mushrooms kept aside
WALK = 4                             # which walk in the woods the notebook uses
STRAIGHT, BENT, BY_HEART = "the straight line", "the bent line", "the memoriser"
MACHINES = (STRAIGHT, BENT, BY_HEART)


@dataclass(frozen=True)
class Mushrooms:
    where: np.ndarray                # one row per mushroom: cap width, stem height
    poisonous: np.ndarray            # True or False for each

    def __len__(self) -> int:
        return len(self.poisonous)


def rule_of_the_world(where: np.ndarray) -> np.ndarray:
    """What the world goes by, before it makes its exceptions: a mushroom is
    poisonous when its stem is tall for its cap. The line between the two is
    a bowl, lowest for caps of middle width."""
    cap, stem = np.asarray(where, float).T
    return stem > 5.0 + 0.16 * (cap - 8.0) ** 2


def pick(how_many: int, seed: int = 1, by_coin: bool = False) -> Mushrooms:
    """Go out and pick mushrooms. With `by_coin`, the world has no rule at
    all: a coin decides which are poisonous, so there is nothing to learn."""
    if how_many < 1:
        raise ValueError("Pick at least one mushroom.")
    rng = np.random.default_rng([seed, int(by_coin)])
    where = rng.uniform(SMALLEST, LARGEST, (how_many, 2))
    odd = rng.random(how_many) < ODD_ONES
    coin = rng.random(how_many) < 0.5
    return Mushrooms(where, coin if by_coin else rule_of_the_world(where) ^ odd)


@dataclass(frozen=True)
class Learned:
    """A machine after it has learned from some mushrooms."""
    name: str
    model: object
    seen: Mushrooms

    def say(self, where: np.ndarray) -> np.ndarray:
        """Poisonous or not, for each mushroom."""
        return np.asarray(self.model.predict(np.asarray(where, float)), bool)

    def right(self, mushrooms: Mushrooms) -> float:
        """The share of these mushrooms it gets right."""
        return float(np.mean(self.say(mushrooms.where) == mushrooms.poisonous))

    @property
    def on_seen(self) -> float:
        return self.right(self.seen)


class _Memory:
    """Keeps every mushroom it was shown. For a new one it finds the most
    similar one it has kept and says the same."""

    def __init__(self, mushrooms: Mushrooms) -> None:
        self._where, self._poisonous = mushrooms.where, mushrooms.poisonous

    def predict(self, where: np.ndarray) -> np.ndarray:
        apart = ((where[:, None, :] - self._where[None, :, :]) ** 2).sum(axis=2)
        return self._poisonous[apart.argmin(axis=1)]


def teach(name: str, mushrooms: Mushrooms) -> Learned:
    """Let one of the three machines learn from these mushrooms."""
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import PolynomialFeatures, StandardScaler

    if name not in MACHINES:
        raise ValueError(f"No machine is called {name!r}. There are: {', '.join(MACHINES)}.")
    if name == BY_HEART:
        return Learned(name, _Memory(mushrooms), mushrooms)
    if len(set(mushrooms.poisonous.tolist())) < 2:
        raise ValueError("To draw a line the machine needs at least one mushroom of each kind.")
    steps = [StandardScaler()] + ([PolynomialFeatures(2, include_bias=False)] if name == BENT else [])
    model = make_pipeline(*steps, LogisticRegression(max_iter=5000)).fit(mushrooms.where, mushrooms.poisonous)
    return Learned(name, model, mushrooms)


@lru_cache(maxsize=None)
def the_three(by_coin: bool = False, how_many: int = SEEN, seed: int = WALK) -> tuple[Learned, ...]:
    """The three machines, all taught on the same mushrooms."""
    seen = pick(how_many, seed, by_coin)
    return tuple(teach(name, seen) for name in MACHINES)


@lru_cache(maxsize=None)
def new_mushrooms(by_coin: bool = False) -> Mushrooms:
    """Mushrooms from the same world that no machine has learned from."""
    return pick(NEW, seed=10_000, by_coin=by_coin)


def verdict(bet: str) -> str:
    """What became of a bet on one of the three machines, in a sentence."""
    if bet not in MACHINES:
        raise ValueError(f"You can bet on: {', '.join(MACHINES)}.")
    new = new_mushrooms()
    scores = {machine.name: machine.right(new) for machine in the_three()}
    best = max(scores, key=scores.get)
    if bet == best:
        return f"You bet on {bet}, and it is the best of the three on new mushrooms: {scores[bet]:.0%}."
    return (f"You bet on {bet}. On new mushrooms it gets {scores[bet]:.0%} right. "
            f"The best of the three is {best}, with {scores[best]:.0%}.")


def best_possible() -> float:
    """What anybody could get right on new mushrooms who knew the world's rule."""
    return 1.0 - ODD_ONES


@lru_cache(maxsize=None)
def as_mushrooms_grow(sizes: tuple[int, ...] = (20, 40, 80, 160, 320, 640, 1280), walks: int = 12
                      ) -> dict[str, tuple[tuple[float, float], ...]]:
    """For each machine and each number of mushrooms to learn from: the share
    right on those mushrooms and on new ones, averaged over several walks."""
    new = new_mushrooms()
    scores = {name: [] for name in MACHINES}
    for size in sizes:
        runs = [the_three(False, size, seed) for seed in range(1, walks + 1)]
        for k, name in enumerate(MACHINES):
            scores[name].append((float(np.mean([run[k].on_seen for run in runs])),
                                 float(np.mean([run[k].right(new) for run in runs]))))
    return {name: tuple(pairs) for name, pairs in scores.items()}


# --- how much can a straight line fit at all? -----------------------------------------------

THREE_DOTS = np.array([[1.0, 1.0], [3.0, 1.2], [2.0, 2.8]])
FOUR_DOTS = np.array([[1.0, 1.0], [3.0, 1.0], [1.0, 3.0], [3.0, 3.0]])
TRIES = 2000                         # rounds Lab 2's perceptron gets before we say it cannot be done


def dots(how_many: int) -> np.ndarray:
    if how_many not in (3, 4):
        raise ValueError("The game is played with 3 dots or with 4.")
    return THREE_DOTS if how_many == 3 else FOUR_DOTS


def split(points: np.ndarray, colours: tuple[int, ...]) -> Perceptron | None:
    """Lab 2's perceptron tries to put one straight line between the two
    colours. Returns the perceptron if it manages, and None if it does not."""
    points, colours = np.asarray(points, float), np.asarray(colours, int)
    if len(points) != len(colours):
        raise ValueError("Every dot needs a colour.")
    model = new_perceptron(points.shape[1])
    for _ in range(TRIES):
        mistakes = 0
        for x, y in zip(points, colours):
            model, mistake = model.learn(x, int(y))
            mistakes += mistake
        if mistakes == 0:
            return model
    return None


def colourings_it_can_do(points: np.ndarray) -> tuple[int, int]:
    """Of all the ways to colour these dots in two colours, how many can one
    straight line separate, and how many ways are there."""
    every = list(product((0, 1), repeat=len(points)))
    return sum(split(points, colours) is not None for colours in every), len(every)
