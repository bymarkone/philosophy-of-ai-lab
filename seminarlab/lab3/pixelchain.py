"""A digit as a distribution, built the brute-force way: one pixel at a time,
each pixel given all the pixels before it. This is Part B's machine with
pixels in place of letters. Pixels are read like a page, left to right and
top to bottom, and each one is either black or white."""

from __future__ import annotations

from functools import lru_cache

import numpy as np

from seminarlab.lab3 import digits

PIXELS = 64
BLACK_FROM = 0.5             # a pixel with at least this much ink counts as black
SHADES_OF_GREY = 17          # the shades a pixel has in the original pictures


@lru_cache(maxsize=None)
def black_and_white(digit: int) -> np.ndarray:
    """Every picture of one digit as a row of 64 pixels, True where it is black."""
    return digits.of(digit).reshape(-1, PIXELS) >= BLACK_FROM


def count(pictures: np.ndarray, pixel: int, before: tuple[bool, ...]) -> tuple[int, int]:
    """Among the pictures whose pixels just before `pixel` look like `before`:
    in how many is `pixel` black, and how many are there. Pixels count from 1."""
    start = pixel - 1 - len(before)
    if pixel < 1 or pixel > PIXELS or start < 0:
        raise ValueError(f"Pixel {pixel} does not have {len(before)} pixels before it.")
    same = np.all(pictures[:, start:pixel - 1] == np.array(before, bool), axis=1)
    return int(pictures[same, pixel - 1].sum()), int(same.sum())


def situations(pixel: int) -> int:
    """How many different ways the pixels before this one can look."""
    return 2 ** (pixel - 1)


def situations_seen(pictures: np.ndarray, pixel: int) -> int:
    """How many of those ways turn up in the pictures at least once."""
    return len({row.tobytes() for row in pictures[:, :pixel - 1]})


def numbers_needed(pixels: int = PIXELS, shades: int = 2) -> int:
    """How many chances the full table holds: one for every pixel in every
    situation (and for every shade but the last, which is what is left over)."""
    return shades ** pixels - 1


def first_lines(digit: int, pixels: int = 3) -> list[str]:
    """The first lines of the table, written out, with the count behind each."""
    pictures = black_and_white(digit)
    lines = []
    for pixel in range(1, pixels + 1):
        for code in range(situations(pixel)):
            before = tuple(bool(code >> (pixel - 2 - k) & 1) for k in range(pixel - 1))
            given = ", ".join(f"X{k + 1}={'black' if b else 'white'}" for k, b in enumerate(before))
            black, seen = count(pictures, pixel, before)
            name = f"P(X{pixel}=black{' | ' + given if given else ''})"
            lines.append(f"{name:<44}" + (f"= {black} of {seen}" if seen else "= ?   no picture like this"))
    return lines


def how_far_counting_gets(digit: int, at: tuple[int, ...] = (1, 2, 3, 4, 8, 16, 32, 64)) -> list[str]:
    """For a few pixels: how many situations the table has a line for, and in
    how many of them our pictures give us anything to count."""
    pictures = black_and_white(digit)
    lines = [f"{'pixel':>6}{'situations it can be in':>32}{'seen in our pictures':>24}"]
    lines += [f"{pixel:>6}{situations(pixel):>32,}{situations_seen(pictures, pixel):>24,}" for pixel in at]
    return lines


def make_up(digit: int, look_back: int, seed: int = 0) -> tuple[np.ndarray, bool]:
    """Draw a new picture of the digit, pixel by pixel. Each pixel is drawn
    from the pictures that agree with the last `look_back` pixels drawn so
    far. If no picture agrees, look back less far, as Part B's machine did.
    Returns the picture and whether it is a copy of one we already had."""
    if look_back < 0:
        raise ValueError("look_back cannot be negative.")
    pictures = black_and_white(digit)
    rng = np.random.default_rng([seed, digit, look_back])
    drawn = np.zeros(PIXELS, bool)
    for pixel in range(1, PIXELS + 1):
        back = min(look_back, pixel - 1)
        black, seen = count(pictures, pixel, tuple(drawn[pixel - 1 - back:pixel - 1]))
        while seen == 0:
            back -= 1
            black, seen = count(pictures, pixel, tuple(drawn[pixel - 1 - back:pixel - 1]))
        drawn[pixel - 1] = rng.random() < black / seen
    return drawn.reshape(8, 8), bool(np.any(np.all(pictures == drawn, axis=1)))
