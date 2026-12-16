"""Drawings for Part A: a world as a shaded shape, the people we asked as
dots, a model as a line on top, and a small gallery of real distributions."""

from __future__ import annotations

from collections.abc import Callable

import matplotlib.pyplot as plt
import numpy as np

from seminarlab.lab2.perceptronplots import CLASS, GREY, INK
from seminarlab.lab3 import digits, texts
from seminarlab.lab3.worlds import World

SHAPE, MODEL = CLASS          # the world is blue, a model's guess is red
BARS_FROM = 50                # with fewer dots than this, bars would only mislead


def _tidy(ax: plt.Axes, title: str | None) -> None:
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("0.8")
    ax.tick_params(colors=GREY, labelsize=8)
    ax.set_yticks([])
    if title:
        ax.set_title(title, fontsize=10, color=INK, loc="left")


def draw_world(world: World | None = None, sample: np.ndarray | None = None, model: World | None = None,
               title: str | None = None, span: tuple[float, float] | None = None,
               sample_label: str = "the people we asked", ax: plt.Axes | None = None) -> plt.Axes:
    """Any of three things on one axis: the world as a shaded shape, the
    people we asked as dots (and bars, once there are enough), a model as a line."""
    only_dots = world is None and model is None and (sample is None or len(sample) < BARS_FROM)
    if ax is None:
        _, ax = plt.subplots(figsize=(7, 1.5 if only_dots else 3))
    if span is None:
        spans = [w.span() for w in (world, model) if w is not None]
        if sample is not None and len(sample):
            spans.append((float(np.min(sample)) - 2, float(np.max(sample)) + 2))
        span = (min(s[0] for s in spans), max(s[1] for s in spans))
    xs = np.linspace(span[0], span[1], 600)
    top = 0.0
    if world is not None:
        ys = world.height(xs)
        ax.fill_between(xs, ys, color=SHAPE, alpha=0.22, lw=0, label="the world")
        ax.plot(xs, ys, color=SHAPE, lw=1.2)
        top = max(top, float(ys.max()))
    if sample is not None and len(sample) >= BARS_FROM:
        heights, _, _ = ax.hist(sample, bins=np.linspace(span[0], span[1], 41), density=True,
                                color="0.55", alpha=0.35, lw=0)
        top = max(top, float(heights.max()))
    if model is not None:
        ys = model.height(xs)
        ax.plot(xs, ys, color=MODEL, lw=2, label="the model's guess")
        top = max(top, min(float(ys.max()), 3 * top if top else float(ys.max())))
    top = top or 1.0
    if sample is not None and len(sample):
        jitter = np.random.default_rng(0).uniform(-0.13, -0.03, len(sample)) * top
        ax.scatter(sample, jitter, s=14 if len(sample) <= 200 else 5, color=INK,
                   alpha=0.75 if len(sample) <= 200 else 0.3, lw=0, label=sample_label)
    ax.axhline(0, color="0.8", lw=0.8)
    ax.set_xlim(*span)
    ax.set_ylim(-0.16 * top, (0.3 if only_dots else 1.12) * top)
    unit = (world or model).unit if (world or model) is not None else ""
    if unit:
        ax.set_xlabel(unit, color=GREY, fontsize=9)
    if not only_dots:
        ax.set_ylabel("how common", color=GREY, fontsize=9)
        ax.legend(loc="upper right", fontsize=8, frameon=False)
    _tidy(ax, title)
    return ax


def _bars(ax: plt.Axes, names: list, counts: list, title: str, rotate: bool = False) -> None:
    ax.bar(range(len(counts)), counts, color=SHAPE, alpha=0.75)
    ax.set_xticks(range(len(names)))
    ax.set_xticklabels(names, rotation=60 if rotate else 0, ha="right" if rotate else "center")
    _tidy(ax, title)


def _letters(ax: plt.Axes) -> None:
    count = texts.letters(texts.alice())
    _bars(ax, list(texts.ALPHABET), [count[c] for c in texts.ALPHABET],
          "Letters in one English book: a few do most of the work")


def _word_lengths(ax: plt.Axes) -> None:
    count = texts.word_lengths(texts.alice())
    sizes = list(range(1, 15))
    _bars(ax, sizes, [count[n] for n in sizes], "How many letters a word has: one hump")
    ax.set_xlabel("letters in the word", color=GREY, fontsize=9)


def _word_counts(ax: plt.Axes) -> None:
    top = texts.word_counts(texts.alice()).most_common(40)
    _bars(ax, [w for w, _ in top], [n for _, n in top],
          "The 40 most used words: a few giants, then a long tail", rotate=True)


def _pixels(ax: plt.Axes) -> None:
    images, _ = digits.load()
    ax.hist(images.ravel(), bins=17, color=SHAPE, alpha=0.75)
    ax.set_xlabel("paper  ←  how dark the pixel is  →  ink", color=GREY, fontsize=9)
    _tidy(ax, "Every pixel of 1,797 handwritten digits: mostly paper, some full ink")


GALLERY: dict[str, Callable[[plt.Axes], None]] = {
    "letters in English": _letters,
    "how long words are": _word_lengths,
    "how often each word is used": _word_counts,
    "how dark a pixel is": _pixels,
}
INK_OF_A_DIGIT = "where the ink of a 7 falls"
GALLERY_NAMES = (*GALLERY, INK_OF_A_DIGIT)


def draw_gallery(which: str, digit: int = 7) -> plt.Figure:
    """One of the five pictures of a distribution taken from real data."""
    if which == INK_OF_A_DIGIT:
        return draw_ink(digit)
    if which not in GALLERY:
        raise ValueError(f"pick one of: {', '.join(GALLERY_NAMES)}")
    fig, ax = plt.subplots(figsize=(7.5, 3))
    GALLERY[which](ax)
    return fig


def draw_ink(digit: int = 7, examples: int = 6) -> plt.Figure:
    """A few handwritten examples of one digit, then all of them laid on top
    of each other: dark where ink is common, pale where it is rare."""
    pictures = digits.of(digit)
    fig, axes = plt.subplots(1, examples + 1, figsize=(1.25 * (examples + 1) + 0.6, 1.9),
                             gridspec_kw={"width_ratios": [1] * examples + [1.5]})
    for ax, picture in zip(axes[:examples], pictures):
        ax.imshow(picture, cmap="Greys", vmin=0, vmax=1)
    axes[-1].imshow(pictures.mean(axis=0), cmap="Greys", vmin=0, vmax=1)
    axes[-1].set_title(f"all {len(pictures)} at once", fontsize=9, color=INK)
    for ax in axes:
        ax.set_xticks([])
        ax.set_yticks([])
        for s in ax.spines.values():
            s.set_color("0.8")
    fig.suptitle(f"Six people's {digit}, and where the ink of a {digit} usually falls",
                 fontsize=10, color=INK, x=0.02, ha="left")
    fig.tight_layout()
    return fig


def draw_next_words(word: str, most: int = 12) -> plt.Figure:
    """The words that follow `word` in the book, most common first."""
    follow = texts.after(texts.alice(), word)
    if not follow:
        raise ValueError(f'"{word}" is not followed by anything in this book; try another word')
    top = follow.most_common(most)
    fig, ax = plt.subplots(figsize=(7.5, 3))
    _bars(ax, [w for w, _ in top], [n for _, n in top],
          f'What comes after "{word}"? {sum(follow.values())} times in the book, {len(follow)} different words',
          rotate=True)
    return fig
