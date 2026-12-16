"""Two ways to learn to read digits, after Breiman's two cultures.

By hand: a person picks a few measurements, and a simple model weighs them.
By network: Lab 2's network gets the raw pixels and a few hidden units, and
finds its own measurements. Both are scored on pictures kept aside."""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations

import numpy as np

from seminarlab.lab2.mlp import Network, new_network, train
from seminarlab.lab3 import digits, measures

LEARN_FROM = 1200            # pictures to learn from; the rest are kept aside
CHANCE = 0.1                 # ten digits, so a blind guess is right one time in ten
ROUNDS, RATE, SCALE = 3000, 2.0, 0.5


@lru_cache(maxsize=None)
def split() -> tuple[np.ndarray, np.ndarray]:
    """Which pictures the learner sees, and which are kept aside as new."""
    order = np.random.default_rng(0).permutation(len(digits.load()[1]))
    return order[:LEARN_FROM], order[LEARN_FROM:]


def new_pictures() -> tuple[np.ndarray, np.ndarray]:
    """The pictures kept aside, with the digit each one shows."""
    images, labels = digits.load()
    return images[split()[1]], labels[split()[1]]


@dataclass(frozen=True)
class ByHand:
    picked: tuple[str, ...]
    model: object
    on_seen: float           # share right on the pictures it learned from
    on_new: float            # share right on the pictures kept aside

    def say(self, pictures: np.ndarray) -> np.ndarray:
        return self.model.predict(measures.measure(self.picked, pictures))


@lru_cache(maxsize=4096)
def by_hand(picked: tuple[str, ...]) -> ByHand:
    """Weigh the picked measurements to tell the ten digits apart."""
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    picked = tuple(picked)
    if not picked:
        raise ValueError("Pick at least one measurement.")
    images, labels = digits.load()
    seen, new = split()
    table = _table(picked)
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)).fit(table[seen], labels[seen])
    return ByHand(picked, model, float(model.score(table[seen], labels[seen])), float(model.score(table[new], labels[new])))


def _table(picked: tuple[str, ...]) -> np.ndarray:
    return np.column_stack([_column(name) for name in picked])


@lru_cache(maxsize=None)
def _column(name: str) -> np.ndarray:
    return measures.measure((name,), digits.load()[0])[:, 0]


@dataclass(frozen=True)
class ByNetwork:
    net: Network
    on_seen: float
    on_new: float

    def say(self, pictures: np.ndarray) -> np.ndarray:
        return self.net.predict(flat(pictures)).argmax(axis=1)

    def describe(self, pictures: np.ndarray) -> np.ndarray:
        """What the hidden units say about each picture: the network's own
        measurements, one number between 0 and 1 per hidden unit."""
        return self.net.forward(flat(pictures))[0]


def flat(pictures: np.ndarray) -> np.ndarray:
    pictures = np.asarray(pictures, float)
    return pictures.reshape(-1, 64)


@lru_cache(maxsize=64)
def by_network(hidden: int, start: int = 1) -> ByNetwork:
    """Train Lab 2's network on the raw pixels, with `hidden` hidden units.
    `start` picks the random weights it starts from."""
    if hidden < 1:
        raise ValueError("The network needs at least one hidden unit.")
    images, labels = digits.load()
    seen, new = split()
    pixels, wanted = flat(images), np.eye(10)[labels]
    net = train(new_network(64, hidden, 10, seed=start, scale=SCALE), pixels[seen], wanted[seen],
                epochs=ROUNDS, rate=RATE, every=ROUNDS).snapshots[-1][1]
    right = net.predict(pixels).argmax(axis=1) == labels
    return ByNetwork(net, float(right[seen].mean()), float(right[new].mean()))


@lru_cache(maxsize=None)
def weigh_the_pixels() -> float:
    """No hand-made measurements and no hidden layer: one weight for every
    pixel and digit. Returns the share of new pictures it gets right."""
    from sklearn.linear_model import LogisticRegression

    images, labels = digits.load()
    seen, new = split()
    model = LogisticRegression(max_iter=3000).fit(flat(images)[seen], labels[seen])
    return float(model.score(flat(images)[new], labels[new]))


@lru_cache(maxsize=8)
def best_sets(size: int, keep: int = 10) -> tuple[tuple[float, tuple[str, ...]], ...]:
    """Try every set of `size` measurements and return the best ones, with
    the share each gets right on new pictures."""
    scored = [(by_hand(names).on_new, names) for names in combinations(measures.names(), size)]
    return tuple(sorted(scored, key=lambda item: -item[0])[:keep])


@lru_cache(maxsize=2)
def one_at_a_time(most: int = 12) -> tuple[tuple[str, float], ...]:
    """Build a set of measurements greedily: start with the best single one,
    then keep adding whichever helps most. Returns each addition and the
    score on new pictures after it."""
    picked: tuple[str, ...] = ()
    steps = []
    while len(picked) < min(most, len(measures.names())):
        left = [n for n in measures.names() if n not in picked]
        score, name = max((by_hand(picked + (n,)).on_new, n) for n in left)
        picked += (name,)
        steps.append((name, score))
    return tuple(steps)


@dataclass(frozen=True)
class Rule:
    measure: str
    low: int                 # the digit the rule says below the cut
    high: int                # and above it
    cut: float
    on_seen: float
    on_new: float


def two_digit_rule(name: str, a: int, b: int) -> Rule:
    """The simplest model there is: one measurement and one cut. Below the
    cut say one digit, above it the other. The cut is the one that gets most
    right on the pictures to learn from."""
    if a == b:
        raise ValueError("Pick two different digits.")
    _, labels = digits.load()
    seen, new = split()
    values = _column(name)
    seen, new = seen[np.isin(labels[seen], (a, b))], new[np.isin(labels[new], (a, b))]
    low, high = (a, b) if values[seen][labels[seen] == a].mean() <= values[seen][labels[seen] == b].mean() else (b, a)
    ordered = np.unique(values[seen])
    cuts = (ordered[:-1] + ordered[1:]) / 2 if len(ordered) > 1 else ordered

    def right(which: np.ndarray, cut: float) -> float:
        return float(np.mean(np.where(values[which] > cut, high, low) == labels[which]))

    cut = max(cuts, key=lambda c: right(seen, c))
    return Rule(name, low, high, float(cut), right(seen, cut), right(new, cut))


def forget() -> None:
    """Throw away everything worked out from the measurements. Called when a
    measurement is added or changed."""
    for cached in (by_hand, _column, best_sets, one_at_a_time):
        cached.cache_clear()
