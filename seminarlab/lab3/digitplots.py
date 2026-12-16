"""Pictures for Part C. The digits are always drawn as themselves: lined up
along a measurement, or placed on a map made of two measurements."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb

from seminarlab.lab2.perceptronplots import GREY, INK, draw_weights
from seminarlab.lab3 import cultures, digits
from seminarlab.lab3.cityplots import stack

COLOURS = ("#1f618d", "#b9770e", "#1e8449", "#b03a2e", "#6c3483", "#117a65", "#d35400", "#7f8c8d", "#c2185b", "#2c3e50")
HAND, NET = "#1f618d", "#b03a2e"     # by hand is blue, the network is red


def _tinted(picture: np.ndarray, colour: str) -> np.ndarray:
    """The picture in one colour: full colour where the ink is, clear on paper."""
    rgba = np.empty(picture.shape + (4,))
    rgba[..., :3] = to_rgb(colour)
    rgba[..., 3] = np.clip(picture * 1.25, 0, 1)
    return rgba


def _paste(ax: plt.Axes, picture: np.ndarray, colour: str, x: float, y: float, w: float, h: float) -> None:
    ax.imshow(_tinted(picture, colour), extent=(x - w / 2, x + w / 2, y - h / 2, y + h / 2),
              interpolation="nearest", aspect="auto", zorder=3)


def _bare(ax: plt.Axes, keep_bottom: bool = True) -> None:
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_visible(keep_bottom)
    ax.spines["bottom"].set_color(GREY)
    ax.set_yticks([])
    ax.tick_params(colors=GREY, labelsize=8)


def _key(ax: plt.Axes, which: tuple[int, ...]) -> None:
    """A row of coloured numerals saying which colour is which digit."""
    for i, d in enumerate(which):
        ax.text(1.0 - 0.035 * (len(which) - 1 - i), 1.02, str(d), transform=ax.transAxes, color=COLOURS[d],
                fontsize=11, fontweight="bold", ha="center", va="bottom")


def draw_examples(each: int = 10) -> plt.Figure:
    """A few pictures of every digit, as the machine gets them."""
    images, labels = digits.load()
    fig, axes = plt.subplots(10, each, figsize=(0.62 * each, 6.2))
    for d in range(10):
        for k, ax in enumerate(axes[d]):
            ax.imshow(images[labels == d][k], cmap="Greys", vmin=0, vmax=1, interpolation="nearest")
            ax.axis("off")
    fig.suptitle("Handwritten digits, 8 by 8 pixels. Every row is one digit, every picture another hand.",
                 fontsize=10, color=INK, x=0.02, ha="left")
    fig.tight_layout()
    return fig


def draw_line_up(measure: str, a: int = 0, b: int = 1, each: int = 32, tall: int = 8) -> plt.Figure:
    """Line two digits up along one measurement. Every picture stands at its
    value, on top of the ones already there; a full pile grows sideways. The
    dashed line is the cut of the rule."""
    rule = cultures.two_digit_rule(measure, a, b)
    images, labels = cultures.new_pictures()
    keep = np.sort(np.concatenate([np.flatnonzero(labels == d)[:each] for d in (a, b)]))
    images, labels = images[keep], labels[keep]
    values = cultures.measures.measure((measure,), images)[:, 0]
    low, high = min(values.min(), rule.cut), max(values.max(), rule.cut)
    pad = (high - low) * 0.08 or 1.0
    edges = np.linspace(low - pad, high + pad, 27)
    column, order = stack(values, edges)
    width = edges[1] - edges[0]
    fig, ax = plt.subplots(figsize=(9.2, 3.7))
    for picture, label, c, o in zip(images, labels, column, order):
        piles = int(np.sum(column == c) - 1) // tall + 1                 # how many piles side by side here
        x = edges[c] + width / 2 + (o // tall - (piles - 1) / 2) * width * 0.8
        _paste(ax, picture, COLOURS[0] if label == a else COLOURS[1], x, o % tall + 0.5, width * 0.9, 0.9)
    top = tall + 1.4
    ax.plot([rule.cut, rule.cut], [0, top], color=INK, lw=1.2, ls="--", zorder=2)
    ax.text(rule.cut - width * 0.3, top, f"say {rule.low}  ", ha="right", va="top", fontsize=10, color=INK)
    ax.text(rule.cut + width * 0.3, top, f"  say {rule.high}", ha="left", va="top", fontsize=10, color=INK)
    ax.set_xlim(edges[0] - 2 * width, edges[-1] + 2 * width)
    ax.set_ylim(0, top)
    ax.set_xlabel(f"{measure}   (less on the left, more on the right)", fontsize=9, color=INK)
    _bare(ax)
    ax.set_title(f"{a} (blue) against {b} (orange), lined up by: {measure}.   "
                 f"The rule gets {rule.on_new:.0%} of new pictures right.", fontsize=10, color=INK, loc="left")
    fig.tight_layout()
    return fig


def _map(ax: plt.Axes, spots: np.ndarray, pictures: np.ndarray, labels: np.ndarray, across: str, up: str,
         title: str, most: int = 260, size: float = 0.052) -> None:
    spots = np.asarray(spots, float)[:most]
    low, high = spots.min(axis=0), spots.max(axis=0)
    room = np.where(high > low, high - low, 1.0)
    for (x, y), picture, label in zip((spots - low) / room, pictures[:most], labels[:most]):
        _paste(ax, picture, COLOURS[label], x, y, size, size)
    ax.set_xlim(-0.05, 1.05)
    ax.set_ylim(-0.05, 1.05)
    ax.set_xticks([])
    _bare(ax, keep_bottom=False)
    ax.set_xlabel(f"{across}  →", fontsize=9, color=INK)
    ax.set_ylabel(f"{up}  →", fontsize=9, color=INK)
    ax.set_title(title, fontsize=10, color=INK, loc="left")
    ax.set_facecolor("0.975")


def _jitter(table: np.ndarray, seed: int = 0) -> np.ndarray:
    """Nudge the pictures a little so that equal values do not hide each other."""
    spread = table.std(axis=0)
    return table + np.random.default_rng(seed).normal(0, 0.06, table.shape) * np.where(spread > 0, spread, 1.0)


def draw_map(picked: tuple[str, ...]) -> plt.Figure:
    """New pictures placed by two hand-made measurements. Digits that the
    measurements tell apart end up in different places."""
    if len(picked) < 2:
        raise ValueError("A map needs two measurements.")
    images, labels = cultures.new_pictures()
    table = cultures.measures.measure(tuple(picked[:2]), images)
    fig, ax = plt.subplots(figsize=(6.0, 5.6))
    _map(ax, _jitter(table), images, labels, picked[0], picked[1], "Where your measurements put the digits")
    _key(ax, tuple(range(10)))
    fig.tight_layout()
    return fig


def draw_both_maps(picked: tuple[str, ...], start: int = 1) -> plt.Figure:
    """Side by side: the digits placed by two hand-made measurements, and by
    the two hidden units of a network."""
    images, labels = cultures.new_pictures()
    table = cultures.measures.measure(tuple(picked[:2]), images)
    fit = cultures.by_network(2, start)
    fig, (left, right) = plt.subplots(1, 2, figsize=(11.6, 5.6))
    _map(left, _jitter(table), images, labels, picked[0], picked[1],
         f"By hand: {cultures.by_hand(tuple(picked[:2])).on_new:.0%} right")
    _map(right, _jitter(fit.describe(images)), images, labels, "hidden unit 1", "hidden unit 2",
         f"By network, two hidden units: {fit.on_new:.0%} right")
    _key(right, tuple(range(10)))
    fig.tight_layout()
    return fig


def draw_hidden(fit: cultures.ByNetwork, favourites: int = 5, title: str | None = None) -> plt.Figure:
    """What each hidden unit looks for, drawn back onto the picture: blue
    pixels push the unit on, red pixels push it off. Underneath, the new
    pictures that switch it on the most."""
    images, _ = cultures.new_pictures()
    says = fit.describe(images)
    units = fit.net.W1.shape[0]
    cols = min(units, 8)
    rows = int(np.ceil(units / cols))
    side, gap, head = 1.2, 0.22, 0.5                    # inches: a unit's picture, the space around it, the title
    cell_w, cell_h = side + gap, side + side / favourites + 0.42
    fig = plt.figure(figsize=(max(cols * cell_w + gap, 7.0), rows * cell_h + head))
    wide, high = fig.get_size_inches()
    for u in range(units):
        r, c = divmod(u, cols)
        left, top = gap + c * cell_w, high - head - r * cell_h
        ax = fig.add_axes((left / wide, (top - 0.2 - side) / high, side / wide, side / high))
        draw_weights(fit.net.W1[u], (8, 8), ax=ax, title=f"unit {u + 1}")
        small = side / favourites
        for k, i in enumerate(np.argsort(-says[:, u])[:favourites]):
            spot = fig.add_axes(((left + k * small) / wide, (top - 0.26 - side - small) / high, small / wide, small / high))
            spot.imshow(images[i], cmap="Greys", vmin=0, vmax=1, interpolation="nearest")
            spot.axis("off")
    fig.suptitle(title or f"{units} hidden units: what each looks for, and the pictures it likes best.  "
                 f"{fit.on_new:.0%} right on new pictures.", fontsize=10, color=INK, x=0.02, ha="left", y=0.99)
    return fig


def draw_race(sizes: tuple[int, ...] = (1, 2, 3, 4, 6, 8, 12), start: int = 1) -> plt.Figure:
    """How many new pictures each side gets right, against how many numbers
    it may use to describe a picture."""
    steps = cultures.one_at_a_time()
    hand = [score for _, score in steps]
    net = [cultures.by_network(k, start).on_new for k in sizes]
    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ax.plot(range(1, len(hand) + 1), hand, color=HAND, lw=2, marker="o", ms=5)
    ax.plot(sizes, net, color=NET, lw=2, marker="o", ms=5)
    ax.text(len(hand) + 0.2, hand[-1], "by hand", color=HAND, fontsize=10, va="center")
    ax.text(sizes[-1] + 0.2, net[-1], "network", color=NET, fontsize=10, va="center")
    ax.axhline(cultures.CHANCE, color=GREY, lw=0.8, ls=":")
    ax.text(len(hand) + 0.2, cultures.CHANCE + 0.01, "blind guess", color=GREY, fontsize=9, va="bottom")
    ax.set_xlim(0.5, max(len(hand), sizes[-1]) + 2.2)
    ax.set_ylim(0, 1.02)
    ax.set_xticks(range(1, max(len(hand), sizes[-1]) + 1))
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0], ["0%", "25%", "50%", "75%", "100%"])
    ax.set_xlabel("numbers used to describe a picture: measurements by hand, hidden units in the network",
                  fontsize=9, color=INK)
    ax.tick_params(colors=GREY, labelsize=8)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.set_title("New pictures read correctly", fontsize=10, color=INK, loc="left")
    fig.tight_layout()
    return fig


def draw_made_up(digit: int = 3, look_back: int = 0, roll_again: int = 1, how_many: int = 12) -> plt.Figure:
    """Pictures of a digit made up pixel by pixel. A red frame marks one that
    is a copy of a picture we already had."""
    from seminarlab.lab3 import pixelchain

    made = [pixelchain.make_up(digit, look_back, seed=100 * roll_again + k) for k in range(how_many)]
    fig, axes = plt.subplots(1, how_many, figsize=(0.78 * how_many, 1.35))
    for ax, (picture, copy) in zip(axes, made):
        ax.imshow(picture, cmap="Greys", vmin=0, vmax=1, interpolation="nearest")
        ax.set_xticks([])
        ax.set_yticks([])
        for side in ax.spines.values():
            side.set_color(NET if copy else "0.85")
            side.set_linewidth(2.2 if copy else 0.8)
    copies = sum(copy for _, copy in made)
    fig.suptitle(f"Made-up {digit}s, each pixel drawn given the {look_back} before it.   "
                 f"Copies of a picture we had (red frame): {copies} of {how_many}.",
                 fontsize=10, color=INK, x=0.02, ha="left", y=1.02)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.04, top=0.78, wspace=0.12)
    return fig
