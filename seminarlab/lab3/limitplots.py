"""Pictures for Part F: the gamble, Part D's machines in a wood whose rule
has moved, and a test with learned mushrooms leaked into it."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from seminarlab.lab2.perceptronplots import GREY, INK
from seminarlab.lab3 import limits, trust
from seminarlab.lab3.trustplots import POISON, SHOWN_NEW, _panel

AVERAGE, TYPICAL = "#b03a2e", "#1f618d"                  # the average player is red, the player in the middle blue
COLOUR = {trust.STRAIGHT: "#1f618d", trust.BENT: "#1e8449", trust.BY_HEART: "#b03a2e"}
DRAWN = 60                                               # how many players' paths are drawn


def _plain(ax: plt.Axes) -> None:
    ax.tick_params(colors=GREY, labelsize=8)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)


def draw_gamble(rounds: int = 50) -> plt.Figure:
    """Some players' money round by round, with the average player and the
    player in the middle drawn over them. The money axis multiplies: each
    step up is ten times as much."""
    paths = limits.players(DRAWN, rounds)
    steps = np.arange(rounds + 1)
    exact = [limits.after(int(r)) for r in steps]
    fig, ax = plt.subplots(figsize=(9.2, 4.6))
    for path in paths:
        ax.plot(steps, path, color="0.55", lw=0.6, alpha=0.55)
    ax.plot(steps, [g.average for g in exact], color=AVERAGE, lw=2.2)
    ax.plot(steps, [g.typical for g in exact], color=TYPICAL, lw=2.2)
    ax.axhline(limits.STAKE, color=GREY, lw=0.8, ls=":")
    ax.set_yscale("log")
    ax.set_xlim(0, rounds)
    ax.set_xlabel("rounds played", fontsize=9, color=INK)
    ax.set_ylabel("money", fontsize=9, color=INK)
    ax.text(rounds, exact[-1].average * 1.5, "the average player", color=AVERAGE, fontsize=9, ha="right")
    ax.text(rounds, exact[-1].typical / 2.6, "the player in the middle", color=TYPICAL, fontsize=9, ha="right")
    ax.text(0.4, limits.STAKE * 1.25, "everybody starts with 100", color=GREY, fontsize=8)
    _plain(ax)
    ax.set_title(f"After {rounds} rounds: the average player has {exact[-1].average:,.0f}, "
                 f"the player in the middle has {exact[-1].typical:,.0f}.", fontsize=10, color=INK, loc="left")
    fig.tight_layout()
    return fig


def draw_wood_later(moved: float = 0.0) -> plt.Figure:
    """Part D's three machines, taught before the change, on new mushrooms
    from the wood as it is afterwards. The dashed line is the rule the wood
    goes by now."""
    later = limits.later_mushrooms(float(moved))
    shown = trust.Mushrooms(later.where[:SHOWN_NEW], later.poisonous[:SHOWN_NEW])
    caps = np.linspace(trust.SMALLEST - 0.6, trust.LARGEST + 0.6, 200)
    fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.9), sharey=True)
    for ax, machine in zip(axes, trust.the_three()):
        _panel(ax, machine, shown, f"{machine.name}\nright on {len(later):,} new ones: {machine.right(later):.0%}")
        ax.plot(caps, 5.0 + 0.16 * (caps - moved - 8.0) ** 2, color=INK, lw=1.3, ls=(0, (4, 3)), zorder=5)
    axes[0].set_ylabel("how tall the stem is (cm)", fontsize=9, color=INK)
    fig.suptitle(f"The rule has moved {moved:g} cm.  Red ground: what the machine learned to call poisonous. "
                 f"Dashed: the rule of the wood now. Ring: the machine is wrong.",
                 fontsize=10, color=INK, x=0.01, ha="left", y=0.995)
    fig.tight_layout(rect=(0, 0.02, 1, 0.97))
    return fig


def draw_drift() -> plt.Figure:
    """What each machine gets right as the rule moves further from where it was learned."""
    moves = np.linspace(0.0, limits.FURTHEST, 13)
    scores = [limits.scores_later(float(m)) for m in moves]
    fig, ax = plt.subplots(figsize=(8.6, 4.0))
    for name in trust.MACHINES:
        ax.plot(moves, [s[name] for s in scores], color=COLOUR[name], lw=2.0, marker="o", ms=4, label=name)
    ax.axhline(trust.best_possible(), color=GREY, lw=0.9, ls=":")
    ax.text(limits.FURTHEST, trust.best_possible() + 0.012, "what somebody who knew the new rule would get", color=GREY,
            fontsize=8, ha="right")
    ax.axhline(0.5, color=GREY, lw=0.9, ls=":")
    ax.text(limits.FURTHEST, 0.512, "tossing a coin", color=GREY, fontsize=8, ha="right")
    ax.set_ylim(0.45, 0.95)
    ax.set_yticks([0.5, 0.6, 0.7, 0.8, 0.9], ["50%", "60%", "70%", "80%", "90%"])
    ax.set_xlabel("how far the rule has moved (cm of cap)", fontsize=9, color=INK)
    ax.set_ylabel("right on new mushrooms", fontsize=9, color=INK)
    ax.legend(frameon=False, fontsize=9, loc="lower left")
    _plain(ax)
    fig.tight_layout()
    return fig


def draw_leak(leaked: int = 0) -> plt.Figure:
    """The three machines' scores on the test as more of it is made of
    mushrooms they learned from. A dot marks the test you chose."""
    most = min(limits.TEST, trust.SEEN)
    counts = np.arange(most + 1)
    scores = [limits.scores_on_test(int(k)) for k in counts]
    here = limits.scores_on_test(leaked)
    fig, ax = plt.subplots(figsize=(8.6, 4.0))
    for name in trust.MACHINES:
        ax.plot(counts, [s[name] for s in scores], color=COLOUR[name], lw=2.0, label=name)
        ax.scatter([leaked], [here[name]], s=60, color=COLOUR[name], edgecolor="white", zorder=3)
    ax.axvline(leaked, color=GREY, lw=0.8, ls=":")
    ax.set_ylim(0.7, 0.95)
    ax.set_yticks([0.7, 0.75, 0.8, 0.85, 0.9, 0.95], ["70%", "75%", "80%", "85%", "90%", "95%"])
    ax.set_xlim(0, most)
    ax.set_xlabel(f"mushrooms in the test of {limits.TEST} that the machines learned from", fontsize=9, color=INK)
    ax.set_ylabel("score on the test", fontsize=9, color=INK)
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    _plain(ax)
    ax.set_title(f"With {leaked} leaked, the test picks {limits.winner(here)}.", fontsize=10, color=INK, loc="left")
    fig.tight_layout()
    return fig
