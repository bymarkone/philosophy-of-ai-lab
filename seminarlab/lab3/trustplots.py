"""Pictures for Part D. Mushrooms on a map of cap width against stem height,
what each machine says about every spot on that map, and the dots of the
3-against-4 game."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.path import Path

from seminarlab.lab2.perceptronplots import GREY, INK
from seminarlab.lab3 import trust

POISON, EDIBLE = "#b03a2e", "#a9824c"            # a poisonous mushroom is red, an edible one is brown
DOT = ("#1f618d", "#b9770e")                     # the two colours of the dot game: blue and orange
DOT_NAMES = ("blue", "orange")
SHOWN_NEW = 150                                  # how many of the new mushrooms are drawn (all are scored)


def _mushroom() -> Path:
    """A small mushroom to use as a marker: a round cap on a stem."""
    arc = np.linspace(np.pi, 0, 14)
    cap = np.column_stack([np.cos(arc), 0.9 * np.sin(arc)])
    stem = np.array([[0.32, 0.0], [0.32, -0.95], [-0.32, -0.95], [-0.32, 0.0], [-1.0, 0.0]])
    return Path(np.vstack([cap, stem]), closed=True)


def _panel(ax: plt.Axes, machine: trust.Learned, shown: trust.Mushrooms, title: str) -> None:
    low, high = trust.SMALLEST - 0.6, trust.LARGEST + 0.6
    xx, yy = np.meshgrid(np.linspace(low, high, 220), np.linspace(low, high, 220))
    says = machine.say(np.column_stack([xx.ravel(), yy.ravel()])).reshape(xx.shape).astype(float)
    ax.contourf(xx, yy, says, levels=[-0.5, 0.5, 1.5], colors=["#f4efe6", "#f3d6d1"])
    ax.contour(xx, yy, says, levels=[0.5], colors=[INK], linewidths=0.9)
    wrong = machine.say(shown.where) != shown.poisonous
    for poisonous, colour in ((False, EDIBLE), (True, POISON)):
        which = shown.poisonous == poisonous
        ax.scatter(*shown.where[which].T, marker=_mushroom(), s=120, color=colour, edgecolor="white", lw=0.5, zorder=3)
    ax.scatter(*shown.where[wrong].T, s=230, facecolor="none", edgecolor=INK, lw=1.1, zorder=4)
    ax.set_xlim(low, high)
    ax.set_ylim(low, high)
    ax.set_aspect("equal")
    ax.set_xlabel("how wide the cap is (cm)", fontsize=9, color=INK)
    ax.tick_params(colors=GREY, labelsize=8)
    for side in ax.spines.values():
        side.set_color("0.85")
    ax.set_title(title, fontsize=10, color=INK, loc="left")


def draw_machines(show: str = "seen", by_coin: bool = False) -> plt.Figure:
    """The three machines side by side. The red ground is where a machine
    says "poisonous". The mushrooms drawn are the ones it learned from
    (`show="seen"`) or new ones (`show="new"`); a ring marks a mistake."""
    if show not in ("seen", "new"):
        raise ValueError('Show the mushrooms it has "seen" or "new" ones.')
    machines = trust.the_three(by_coin)
    fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.9), sharey=True)
    for ax, machine in zip(axes, machines):
        if show == "seen":
            shown, score = machine.seen, machine.on_seen
            title = f"{machine.name}\nright on the {len(shown)} it learned from: {score:.0%}"
        else:
            new = trust.new_mushrooms(by_coin)
            shown = trust.Mushrooms(new.where[:SHOWN_NEW], new.poisonous[:SHOWN_NEW])
            title = f"{machine.name}\nright on {len(new):,} new ones: {machine.right(new):.0%}"
        _panel(ax, machine, shown, title)
    axes[0].set_ylabel("how tall the stem is (cm)", fontsize=9, color=INK)
    what = "The mushrooms the machines learned from" if show == "seen" else f"New mushrooms ({SHOWN_NEW} of them drawn)"
    fig.suptitle(f"{what}.  Red mushroom: poisonous. Brown: edible. Red ground: the machine says poisonous. "
                 f"Ring: the machine is wrong.", fontsize=10, color=INK, x=0.01, ha="left", y=0.995)
    fig.tight_layout(rect=(0, 0.02, 1, 0.97))
    return fig


def draw_gap() -> plt.Figure:
    """For each machine: the share right on the mushrooms it learned from and
    on new ones, as it gets more mushrooms to learn from."""
    sizes = (20, 40, 80, 160, 320, 640, 1280)
    scores = trust.as_mushrooms_grow(sizes)
    fig, axes = plt.subplots(1, 3, figsize=(12.6, 3.7), sharey=True)
    for ax, name in zip(axes, trust.MACHINES):
        seen, new = np.array(scores[name]).T
        ax.fill_between(sizes, new, seen, color=POISON, alpha=0.10)
        ax.plot(sizes, seen, color=INK, lw=1.6, ls="--", marker="o", ms=4)
        ax.plot(sizes, new, color=POISON, lw=2.0, marker="o", ms=4)
        ax.axhline(trust.best_possible(), color=GREY, lw=0.8, ls=":")
        ax.set_xscale("log")
        ax.set_xticks(sizes, [str(s) for s in sizes])
        ax.minorticks_off()
        ax.set_ylim(0.6, 1.02)
        ax.set_yticks([0.6, 0.7, 0.8, 0.9, 1.0], ["60%", "70%", "80%", "90%", "100%"])
        ax.set_xlabel("mushrooms to learn from", fontsize=9, color=INK)
        ax.tick_params(colors=GREY, labelsize=8)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        ax.set_title(name, fontsize=10, color=INK, loc="left")
    axes[0].text(sizes[-1], scores[trust.STRAIGHT][-1][0] + 0.035, "on the ones it learned from", color=INK, fontsize=8, ha="right")
    axes[0].text(sizes[-1], scores[trust.STRAIGHT][-1][1] - 0.055, "on new ones", color=POISON, fontsize=8, ha="right")
    axes[0].text(sizes[0], trust.best_possible() + 0.012, "the best anybody could do", color=GREY, fontsize=8)
    fig.tight_layout()
    return fig


def draw_split(how_many: int, colours: tuple[int, ...]) -> plt.Figure:
    """The dot game. The dots in the colours you gave them, and the straight
    line that separates the two colours, if there is one."""
    points = trust.dots(how_many)
    colours = tuple(colours)[:how_many]
    model = trust.split(points, colours)
    fig, ax = plt.subplots(figsize=(4.4, 4.4))
    low, high = 0.0, 4.0
    if model is not None and np.any(np.abs(model.w) > 1e-9):
        xx, yy = np.meshgrid(np.linspace(low, high, 200), np.linspace(low, high, 200))
        side = (model.w[0] * xx + model.w[1] * yy + model.b >= 0).astype(float)
        ax.contourf(xx, yy, side, levels=[-0.5, 0.5, 1.5], colors=[DOT[0], DOT[1]], alpha=0.13)
        ax.contour(xx, yy, side, levels=[0.5], colors=[INK], linewidths=1.4)
    for k, (point, colour) in enumerate(zip(points, colours), start=1):
        ax.scatter(*point, s=520, color=DOT[colour], edgecolor="white", lw=1.5, zorder=3)
        ax.text(*point, str(k), color="white", fontsize=11, fontweight="bold", ha="center", va="center", zorder=4)
    ax.set_xlim(low, high)
    ax.set_ylim(low, high)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for side in ax.spines.values():
        side.set_color("0.85")
    verdict = "The line did it." if model is not None else "No straight line can do this."
    ax.set_title(f"{how_many} dots.  {verdict}", fontsize=11, color=INK if model is not None else POISON, loc="left")
    fig.tight_layout()
    return fig
