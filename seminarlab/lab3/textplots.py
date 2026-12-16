"""Drawings for Part B: what the machine expects next, a film of it writing
one letter at a time, and how its surprise falls as it looks further back."""

from __future__ import annotations

import math
import random

import matplotlib.pyplot as plt

from seminarlab.lab2.film import to_film
from seminarlab.lab2.perceptronplots import CLASS, GREY, INK
from seminarlab.lab3.ngrams import LETTERS, Machine, plain, plain_prefix, questions_curve

BAR, PICK = CLASS
SPACE = "␣"      # how a space is shown under a bar


def _show(piece: str) -> str:
    return SPACE if piece == " " else piece


def _expect(ax: plt.Axes, machine: Machine, written: tuple[str, ...], picked: str | None = None, most: int = 28) -> None:
    seen, follow = machine.what_follows(written)
    total = sum(follow.values())
    if machine.unit == LETTERS:
        names = sorted(machine.notes[0][()], key=lambda c: (c == " ", c))
    else:
        names = [w for w, _ in follow.most_common(most)]
    shares = [follow.get(n, 0) / total for n in names]
    colours = [PICK if n == picked else BAR for n in names]
    ax.bar(range(len(names)), shares, color=colours, alpha=0.85)
    ax.set_xticks(range(len(names)))
    ax.set_xticklabels([_show(n) for n in names], fontsize=10 if machine.unit == LETTERS else 8,
                       rotation=0 if machine.unit == LETTERS else 60)
    ax.set_ylim(0, max(0.35, max(shares) * 1.1))
    ax.set_yticks([])
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("0.8")
    ax.tick_params(colors=INK, length=0)
    after = f'after "{machine.join(seen)}"' if seen else "knowing nothing about what came before"
    ax.set_title(f"What the machine expects next, {after}  (it saw this {total:,} times)",
                 fontsize=10, color=INK, loc="left")


def draw_next(machine: Machine, written: str) -> plt.Figure:
    """Bars for what may come next after the text `written`: the taller the
    bar, the more often that piece followed in the text the machine read."""
    fig, ax = plt.subplots(figsize=(8.5, 2.6))
    pieces = tuple(plain_prefix(written)) if machine.unit == LETTERS else machine.split(written)
    _expect(ax, machine, pieces)
    return fig


def film_writing(machine: Machine, length: int = 40, seed: int = 0, interval_ms: int = 700):
    """A film of the machine writing. Each frame: what it has written, what it
    expects next, and in red the piece that the dice picked."""
    rng = random.Random(seed)
    steps: list[tuple[tuple[str, ...], str]] = []
    out = list(machine.pieces[:machine.look_back])
    for _ in range(length):
        follow = machine.what_follows(out)[1]
        pick = rng.choices(list(follow), weights=list(follow.values()))[0]
        steps.append((tuple(out), pick))
        out.append(pick)
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(8.5, 3.6), gridspec_kw={"height_ratios": [1, 2.6]})

    def frame(k: int) -> None:
        written, pick = steps[k]
        top.clear()
        top.axis("off")
        top.text(0.0, 0.5, machine.join(written)[-70:], fontsize=14, family="monospace", color=INK, va="center")
        top.text(1.0, 0.5, f" ← {_show(pick)}", fontsize=14, family="monospace", color=PICK, va="center", ha="right")
        bottom.clear()
        _expect(bottom, machine, written, picked=pick)

    return to_film(fig, frame, len(steps), interval_ms)


def draw_questions(text: str, deepest: int = 8) -> plt.Figure:
    """How many yes/no questions per letter the machine needs, for each
    look-back: on text it has read, and on text it has not."""
    read_before, unseen = questions_curve(text, deepest)
    fig, ax = plt.subplots(figsize=(7.5, 3.4))
    depth = range(deepest + 1)
    nothing = math.log2(len(set(plain(text))))
    ax.axhline(nothing, color=GREY, lw=1, ls="--")
    ax.text(deepest, nothing + 0.08, "knowing nothing: every symbol equally likely", ha="right", fontsize=8, color=GREY)
    ax.plot(depth, read_before, color=GREY, marker="o", lw=1.6, label="on text it has read")
    ax.plot(depth, unseen, color=PICK, marker="o", lw=2.2, label="on text it has never seen")
    for k, value in zip(depth, unseen):
        ax.text(k, value + 0.16, f"{value:.1f}", ha="center", fontsize=8, color=PICK)
    ax.set_ylim(0, nothing + 0.5)
    ax.set_xlabel("how many letters back the machine looks", color=GREY, fontsize=9)
    ax.set_ylabel("yes/no questions per letter", color=GREY, fontsize=9)
    ax.tick_params(colors=GREY, labelsize=8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(fontsize=8, frameon=False, loc="lower left")
    ax.set_title("How surprised is the machine by the next letter?", fontsize=10, color=INK, loc="left")
    return fig

