"""Pictures for section 2 of Part C: the table that counting would have to
fill. One line of it, drawn on a digit, and the whole of it for a picture
small enough to fit on the screen."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import Rectangle

from seminarlab.lab2.perceptronplots import GREY, INK
from seminarlab.lab3 import pixelchain
from seminarlab.lab3.digitplots import HAND, NET

KNOWN_PAPER = "#dce9f3"      # a white pixel the line already knows about
LATER = "0.94"               # a pixel that comes later: the line does not look at it
UNSEEN_INK, UNSEEN_PAPER = 0.80, 0.955
SEEN_PAPER = np.array(to_rgb("#f6d5cf"))
ACROSS, DOWN = 32, 16        # the 512 small pictures, laid out as a sheet
STEP_X, STEP_Y = 4, 5        # a small picture is 3 by 3; one more column of air, two more rows for its count


def draw_chain_line(digit: int = 3, pixel: int = 20, which: int = 1) -> plt.Figure:
    """One line of the table, drawn on one picture. The pixel asked about has a
    red frame. The pixels before it are what the line is given. The pixels
    after it are greyed out: the line does not look at them."""
    line = pixelchain.line_for(digit, pixel, which)
    fig, (ax, words) = plt.subplots(1, 2, figsize=(9.4, 4.3), gridspec_kw={"width_ratios": (1, 1.25)})
    for k, black in enumerate(line.picture.ravel(), start=1):
        row, col = divmod(k - 1, 8)
        if k < pixel:
            face, text = (INK, "white") if black else (KNOWN_PAPER, HAND)
        elif k == pixel:
            face, text = "white", NET
        else:
            face, text = LATER, "0.72"
        ax.add_patch(Rectangle((col, row), 1, 1, facecolor=face, edgecolor="white", lw=1.2))
        ax.text(col + 0.5, row + 0.5, "?" if k == pixel else str(k), ha="center", va="center", color=text,
                fontsize=13 if k == pixel else 7.5, fontweight="bold" if k == pixel else "normal")
    row, col = divmod(pixel - 1, 8)
    ax.add_patch(Rectangle((col, row), 1, 1, facecolor="none", edgecolor=NET, lw=2.6, zorder=5))
    ax.set_xlim(-0.05, 8.05)
    ax.set_ylim(8.05, -0.05)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"Picture {which} of the {digit}s, read like a page", fontsize=10, color=INK, loc="left")

    words.axis("off")
    before = pixel - 1
    given = "nothing, it is the first pixel" if before == 0 else (
        "the 1 pixel before it" if before == 1 else f"the {before} pixels before it, exactly as drawn")
    ours = len(pixelchain.black_and_white(digit))
    if line.seen == 1:
        counted = (f"Only 1 of our {ours} pictures agrees with what is given:\nthis one. In it, X{pixel} is "
                   f"{'black' if line.black else 'white'}.\nThe line is filled from a single picture.")
    else:
        agreeing = f"All {ours} pictures count" if before == 0 else f"{line.seen} of our {ours} pictures agree with what is given"
        counted = f"{agreeing}.\nIn {line.black} of them, X{pixel} is black."
    seen = pixelchain.situations_seen(pixelchain.black_and_white(digit), pixel)
    lines = (
        (0.96, f"The line for pixel {pixel}", INK, 12, "bold"),
        (0.84, f"Asked:  is X{pixel} black?", NET, 11, "normal"),
        (0.74, f"Given:  {given}.", HAND, 11, "normal"),
        (0.56, counted, INK, 11, "normal"),
        (0.22, f"This is one line. Pixel {pixel} has {pixelchain.situations(pixel):,} line{'' if pixel == 1 else 's'},\n"
               f"one for each way the pixels before it can look.\n"
               f"Our {digit}s give something to count in {seen:,} of them.", GREY, 10, "normal"),
    )
    for y, text, colour, size, weight in lines:
        words.text(0.0, y, text, transform=words.transAxes, color=colour, fontsize=size, fontweight=weight,
                   va="top", linespacing=1.5)
    fig.tight_layout()
    fig.subplots_adjust(top=0.9)
    return fig


def _sheet(table: np.ndarray) -> np.ndarray:
    """Every small picture pasted onto one sheet. A picture that turns up in
    ours is in full ink on tinted paper; one that never turns up is faint."""
    sheet = np.ones((DOWN * STEP_Y, ACROSS * STEP_X, 3))
    for code, (picture, times) in enumerate(zip(pixelchain.every_small_picture(), table)):
        row, col = divmod(code, ACROSS)
        ink, paper = (np.array(to_rgb(INK)), SEEN_PAPER) if times else (np.full(3, UNSEEN_INK), np.full(3, UNSEEN_PAPER))
        tile = np.where(picture[..., None], ink, paper)
        sheet[row * STEP_Y:row * STEP_Y + pixelchain.SMALL, col * STEP_X:col * STEP_X + pixelchain.SMALL] = tile
    return sheet


def draw_whole_table(digit: int = 3) -> plt.Figure:
    """The whole table for a picture of 3 by 3: all 512 pictures it could be,
    and under each the number of ours that look like it."""
    table = pixelchain.whole_table(digit)
    fig, ax = plt.subplots(figsize=(12.4, 8.0))
    ax.imshow(_sheet(table), interpolation="nearest", extent=(0, ACROSS * STEP_X, DOWN * STEP_Y, 0))
    for code in np.flatnonzero(table):
        row, col = divmod(int(code), ACROSS)
        ax.text(col * STEP_X + pixelchain.SMALL / 2, row * STEP_Y + pixelchain.SMALL + 0.15, str(table[code]),
                ha="center", va="top", fontsize=7.5, color=NET, fontweight="bold")
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"Every picture that nine black-or-white pixels can make: 512 of them. "
                 f"Our {table.sum()} {digit}s, shrunk to 3 by 3, land on {np.count_nonzero(table)}.\n"
                 f"The number under a picture is how many of ours look like it. "
                 f"The other {int(np.sum(table == 0))} lines of the table stay empty.",
                 fontsize=10, color=INK, loc="left", linespacing=1.5)
    fig.tight_layout()
    return fig


def draw_black_and_white(digit: int = 3, each: int = 10) -> plt.Figure:
    """The pictures the table is about. On top a few pictures of the digit as
    they come, in shades of grey. Under each, the same picture with every
    pixel made black or white."""
    grey = pixelchain.digits.of(digit)[:each]
    plain = pixelchain.black_and_white(digit)[:each].reshape(-1, 8, 8)
    fig, axes = plt.subplots(2, each, figsize=(0.92 * each, 2.5))
    for row, pictures in zip(axes, (grey, plain)):
        for ax, picture in zip(row, pictures):
            ax.imshow(picture, cmap="Greys", vmin=0, vmax=1, interpolation="nearest")
            ax.set_xticks([])
            ax.set_yticks([])
            for side in ax.spines.values():
                side.set_color("0.85")
    fig.suptitle(f"Top: {each} of our {digit}s as they come. Bottom: the same pictures, every pixel black or white. "
                 f"The table is about the bottom row.", fontsize=10, color=INK, x=0.02, ha="left", y=0.99)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.03, top=0.86, wspace=0.1, hspace=0.1)
    return fig
