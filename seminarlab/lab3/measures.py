"""Hand-made measurements of a digit. Each one is a person's idea of what
matters in a picture, turned into one number. A picture is 8 rows of 8
pixels, each between 0 (paper) and 1 (full ink)."""

from __future__ import annotations

from typing import Callable

import numpy as np

Measure = Callable[[np.ndarray], float]
INKY, BLANK = 0.3, 0.25      # a pixel darker than INKY counts as a stroke, lighter than BLANK as paper


def strokes(line: np.ndarray) -> int:
    """How many separate strokes a straight cut through the picture crosses."""
    on = np.asarray(line) > INKY
    return int(on[0]) + int(np.sum(on[1:] & ~on[:-1]))


def closed_in(picture: np.ndarray) -> int:
    """How many paper pixels are closed in by ink: paper you cannot reach from
    the edge of the picture without crossing a stroke."""
    paper = np.asarray(picture) < BLANK
    rows, cols = paper.shape
    reached = np.zeros_like(paper)
    todo = [(r, c) for r in range(rows) for c in range(cols) if r in (0, rows - 1) or c in (0, cols - 1)]
    while todo:
        r, c = todo.pop()
        if 0 <= r < rows and 0 <= c < cols and paper[r, c] and not reached[r, c]:
            reached[r, c] = True
            todo += [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]
    return int(np.sum(paper & ~reached))


MEASURES: dict[str, Measure] = {
    "ink in total": lambda p: p.sum(),
    "ink in the top half": lambda p: p[:4].sum(),
    "ink in the bottom half": lambda p: p[4:].sum(),
    "ink on the left": lambda p: p[:, :4].sum(),
    "ink on the right": lambda p: p[:, 4:].sum(),
    "ink in the top right corner": lambda p: p[:4, 4:].sum(),
    "ink in the bottom left corner": lambda p: p[4:, :4].sum(),
    "ink in the middle": lambda p: p[2:6, 2:6].sum(),
    "left and right alike": lambda p: -np.abs(p - p[:, ::-1]).sum(),
    "top and bottom alike": lambda p: -np.abs(p - p[::-1]).sum(),
    "strokes across the middle": lambda p: strokes(p[4]),
    "paper closed in by ink": closed_in,
}
MY_OWN = "my own measurement"
NONE = "(none)"


def names() -> list[str]:
    return list(MEASURES)


def add(name: str, measure: Measure) -> None:
    """Put a new measurement on the list, or replace one. Anything the lab
    worked out with the old one is forgotten."""
    if not callable(measure):
        raise ValueError("A measurement is a function that takes a picture and gives back one number.")
    probe = np.asarray(measure(np.zeros((8, 8))), float)
    if probe.shape != () or not np.isfinite(probe):
        raise ValueError(f"'{name}' has to give back one number for a picture. It gave back {probe!r}.")
    MEASURES[name] = measure
    from seminarlab.lab3 import cultures
    cultures.forget()


def chosen(*picked: str) -> tuple[str, ...]:
    """The measurements picked in a form, without the empty choices and
    without doubles. Says plainly if a name is not on the list."""
    out: list[str] = []
    for name in picked:
        if name in (NONE, "", None) or name in out:
            continue
        if name not in MEASURES:
            hint = " Run the cell that defines it first." if name == MY_OWN else ""
            raise ValueError(f"There is no measurement called '{name}'.{hint}")
        out.append(name)
    return tuple(out)


def measure(picked: tuple[str, ...], pictures: np.ndarray) -> np.ndarray:
    """One row per picture, one column per measurement."""
    return np.array([[float(MEASURES[name](p)) for name in picked] for p in np.asarray(pictures)]).reshape(len(pictures), len(picked))
