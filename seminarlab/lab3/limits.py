"""Part F: the objection. Landgrebe and Smith argue that what a machine
learned yesterday says nothing about tomorrow when the world does not hold
still. Three small things to look at: a gamble in which the average player
gets rich and almost every player goes broke, Part D's wood after its rule
has moved, and a test that some of the learned mushrooms have leaked into."""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from math import comb

import numpy as np

from seminarlab.lab3 import trust

# --- the gamble -------------------------------------------------------------------------------

WIN, LOSE = 1.5, 0.6                 # heads: your money times 1.5. Tails: times 0.6
STAKE = 100.0                        # what every player starts with


@dataclass(frozen=True)
class Gamble:
    """Where the players stand after a number of rounds, worked out exactly."""
    rounds: int
    average: float                   # the money of the average player: add everybody's up and share it out
    typical: float                   # the money of the player in the middle: half have more, half have less
    behind: float                    # the share of players who have less than they started with


def after(rounds: int) -> Gamble:
    """The gamble after this many rounds. Nothing is simulated: a player who
    won k rounds has STAKE * WIN**k * LOSE**(rounds - k), and the number of
    players with k wins is known."""
    if rounds < 0:
        raise ValueError("The number of rounds cannot be negative.")
    wins = np.arange(rounds + 1)
    chance = np.array([comb(rounds, int(k)) for k in wins], float) / 2.0 ** rounds
    money = STAKE * WIN ** wins * LOSE ** (rounds - wins)
    middle = money[np.searchsorted(np.cumsum(chance), 0.5)]
    return Gamble(rounds, float((chance * money).sum()), float(middle), float(chance[money < STAKE].sum()))


def players(how_many: int, rounds: int, seed: int = 1) -> np.ndarray:
    """Let some players play. One row per player: their money before the
    first round and after every round."""
    if how_many < 1 or rounds < 0:
        raise ValueError("At least one player, and no fewer than zero rounds.")
    heads = np.random.default_rng(seed).random((how_many, rounds)) < 0.5
    steps = np.where(heads, WIN, LOSE)
    return STAKE * np.column_stack([np.ones(how_many), np.cumprod(steps, axis=1)])


# --- the wood changes -------------------------------------------------------------------------

FURTHEST = 6.0                       # how far, in centimetres of cap, the rule of the wood may move


def rule_after(where: np.ndarray, moved: float) -> np.ndarray:
    """The rule of the wood after it has moved: the same bowl as in Part D,
    slid sideways by `moved` centimetres of cap."""
    cap, stem = np.asarray(where, float).T
    return trust.rule_of_the_world(np.column_stack([cap - moved, stem]))


@lru_cache(maxsize=None)
def later_mushrooms(moved: float, how_many: int = trust.NEW) -> trust.Mushrooms:
    """New mushrooms from the wood as it is later. The same places and the
    same exceptions as Part D's new mushrooms; only the rule has moved, so
    with `moved=0` these are exactly Part D's."""
    if not 0.0 <= moved <= FURTHEST:
        raise ValueError(f"The rule can move between 0 and {FURTHEST:g} cm.")
    rng = np.random.default_rng([10_000, 0])                    # the stream trust.pick uses for its new mushrooms
    where = rng.uniform(trust.SMALLEST, trust.LARGEST, (how_many, 2))
    odd = rng.random(how_many) < trust.ODD_ONES
    return trust.Mushrooms(where, rule_after(where, moved) ^ odd)


def scores_later(moved: float) -> dict[str, float]:
    """What Part D's three machines, taught before the change, get right afterwards."""
    later = later_mushrooms(moved)
    return {machine.name: machine.right(later) for machine in trust.the_three()}


# --- the leaked test --------------------------------------------------------------------------

TEST = 100                           # mushrooms in the test


def scores_on_test(leaked: int) -> dict[str, float]:
    """The three machines on a test of TEST mushrooms of which `leaked` are
    mushrooms they learned from. The rest are new. Worked out from the two
    shares each machine gets right, so no luck of the draw comes into it."""
    if not 0 <= leaked <= min(TEST, trust.SEEN):
        raise ValueError(f"Between 0 and {min(TEST, trust.SEEN)} of the test can be mushrooms it learned from.")
    new = trust.new_mushrooms()
    share = leaked / TEST
    return {machine.name: share * machine.on_seen + (1 - share) * machine.right(new) for machine in trust.the_three()}


def winner(scores: dict[str, float]) -> str:
    """The machine a test with these scores would pick."""
    return max(scores, key=scores.get)
