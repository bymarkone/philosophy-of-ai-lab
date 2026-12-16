"""A gallery of distributions taken from real data, in three rooms: language
(one English book), images (a photograph and handwritten digits), and
medicine and chemistry (patients, tumours, wines). The medical, chemical and
photo data ship with scikit-learn. The city itself is drawn in cityplots."""

from __future__ import annotations

from collections.abc import Callable

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import hsv_to_rgb, rgb_to_hsv

from seminarlab.lab2.perceptronplots import CLASS, GREY, INK
from seminarlab.lab3 import digits, texts

SHAPE = CLASS[0]
KINDS = ("#1f618d", "#b9770e", "#1e8449")      # one colour per kind of thing, as for the city's neighbourhoods


def _tidy(ax: plt.Axes, title: str | None) -> None:
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("0.8")
    ax.tick_params(colors=GREY, labelsize=8)
    ax.set_yticks([])
    if title:
        ax.set_title(title, fontsize=9.5, color=INK, loc="left")


def _bars(ax: plt.Axes, names: list, counts: list, title: str, rotate: bool = False) -> None:
    ax.bar(range(len(counts)), counts, color=SHAPE, alpha=0.75)
    ax.set_xticks(range(len(names)))
    ax.set_xticklabels(names, rotation=60 if rotate else 0, ha="right" if rotate else "center")
    _tidy(ax, title)


def _kinds(ax: plt.Axes, values: np.ndarray, kind: np.ndarray, names: list[str], title: str, xlabel: str) -> None:
    """One see-through hump per kind of thing, on a shared axis."""
    edges = np.linspace(values.min(), values.max(), 31)
    for k, name in enumerate(names):
        ax.hist(values[kind == k], bins=edges, color=KINDS[k % len(KINDS)], alpha=0.6, label=name)
    ax.legend(fontsize=8, frameon=False)
    ax.set_xlabel(xlabel, color=GREY, fontsize=9)
    _tidy(ax, title)


# --- Language

def _letters(ax: plt.Axes) -> None:
    count = texts.letters(texts.alice())
    _bars(ax, list(texts.ALPHABET), [count[c] for c in texts.ALPHABET], "Letters: a few do most of the work")


def _word_lengths(ax: plt.Axes) -> None:
    count = texts.word_lengths(texts.alice())
    sizes = list(range(1, 15))
    _bars(ax, sizes, [count[n] for n in sizes], "Letters per word: one hump")


def _word_counts(ax: plt.Axes) -> None:
    top = texts.word_counts(texts.alice()).most_common(25)
    _bars(ax, [w for w, _ in top], [n for _, n in top], "The 25 most used words: giants, then a long tail", rotate=True)


# --- Images

def _photo() -> np.ndarray:
    from sklearn.datasets import load_sample_image

    return load_sample_image("flower.jpg")


def _photo_itself(ax: plt.Axes) -> None:
    photo = _photo()
    ax.imshow(photo)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title(f"A photograph: {photo.shape[0] * photo.shape[1]:,} pixels", fontsize=9.5, color=INK, loc="left")


def _photo_colours(ax: plt.Axes) -> None:
    hsv = rgb_to_hsv(_photo().reshape(-1, 3) / 255.0)
    vivid = hsv[(hsv[:, 1] > 0.25) & (hsv[:, 2] > 0.2)]              # leave out grey and near-black pixels
    counts, edges = np.histogram(vivid[:, 0], bins=36, range=(0, 1))
    middles = (edges[:-1] + edges[1:]) / 2
    colours = hsv_to_rgb(np.c_[middles, np.full(36, 0.85), np.full(36, 0.9)])
    ax.bar(middles, counts, width=1 / 36, color=colours)
    ax.set_xticks([])
    ax.set_xlabel("colour", color=GREY, fontsize=9)
    _tidy(ax, "The colours of its pixels")


def _pixels(ax: plt.Axes) -> None:
    images, _ = digits.load()
    ax.hist(images.ravel(), bins=17, color=SHAPE, alpha=0.75)
    ax.set_xlabel("paper  ←  how dark  →  ink", color=GREY, fontsize=9)
    _tidy(ax, "Pixels of 1,797 handwritten digits")


# --- Medicine and chemistry

def _blood_pressure(ax: plt.Axes) -> None:
    from sklearn.datasets import load_diabetes

    data = load_diabetes(scaled=False)
    ax.hist(data.data[:, data.feature_names.index("bp")], bins=24, color=SHAPE, alpha=0.75)
    ax.set_xlabel("average blood pressure", color=GREY, fontsize=9)
    _tidy(ax, "442 diabetes patients: one hump")


def _tumours(ax: plt.Axes) -> None:
    from sklearn.datasets import load_breast_cancer

    data = load_breast_cancer()
    kind = 1 - data.target                                            # benign first
    _kinds(ax, data.data[:, 0], kind, ["benign", "malignant"], "569 breast tumours: two humps that overlap",
           "size of the cell nuclei")


def _wines(ax: plt.Axes) -> None:
    from sklearn.datasets import load_wine

    data = load_wine()
    _kinds(ax, data.data[:, data.feature_names.index("flavanoids")], data.target,
           ["grape 1", "grape 2", "grape 3"], "178 wines, one family of molecules: three humps",
           "flavonoids in the wine")


ROOMS: dict[str, tuple[Callable[[plt.Axes], None], ...]] = {
    "language": (_letters, _word_lengths, _word_counts),
    "images": (_photo_itself, _photo_colours, _pixels),
    "medicine and chemistry": (_blood_pressure, _tumours, _wines),
}


def draw_gallery(room: str) -> plt.Figure:
    """Three pictures of distributions from one room of the gallery."""
    if room not in ROOMS:
        raise ValueError(f"pick one of: {', '.join(ROOMS)}")
    fig, axes = plt.subplots(1, 3, figsize=(12.5, 2.9))
    for ax, draw in zip(axes, ROOMS[room]):
        draw(ax)
    fig.tight_layout()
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
