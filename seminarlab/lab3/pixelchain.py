"""A digit as a distribution, built the brute-force way: one pixel at a time,
each pixel given all the pixels before it. This is Part B's machine with
pixels in place of letters. Pixels are read like a page, left to right and
top to bottom, and each one is either black or white."""

from __future__ import annotations

import math
from dataclasses import dataclass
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


# --- one line of the table, for one picture -------------------------------------------------

@dataclass(frozen=True)
class Line:
    """One line of the table, read off one picture: the pixel asked about, the
    picture it sits in, and the count among the pictures that agree with every
    pixel before it."""
    pixel: int
    picture: np.ndarray          # 8 by 8, True where it is black
    black: int                   # in how many of the agreeing pictures the pixel is black
    seen: int                    # how many pictures agree


def line_for(digit: int, pixel: int, which: int = 1) -> Line:
    """The line of the table that picture number `which` of the digit needs for
    this pixel. Pixels and pictures both count from 1."""
    pictures = black_and_white(digit)
    if not 1 <= which <= len(pictures):
        raise ValueError(f"There are {len(pictures)} pictures of a {digit}; picture {which} is not one of them.")
    if not 1 <= pixel <= PIXELS:
        raise ValueError(f"A picture has pixels 1 to {PIXELS}; pixel {pixel} is not one of them.")
    picture = pictures[which - 1]
    black, seen = count(pictures, pixel, tuple(picture[:pixel - 1]))
    return Line(pixel, picture.reshape(8, 8), black, seen)


# --- a picture small enough for the whole table: 3 by 3, black or white ---------------------

SMALL = 3                    # the small picture is 3 by 3
SMALL_BLACK_FROM = 0.3       # a block of four pixels is greyer than one pixel, so less ink counts as black


def shrink(pictures: np.ndarray) -> np.ndarray:
    """Pictures of 8 by 8 made 3 by 3, black or white. The outer ring of pixels
    is cut away and every 2 by 2 block of the middle becomes one pixel, black
    if the block holds enough ink."""
    middle = np.asarray(pictures, float)[:, 1:7, 1:7]
    blocks = middle.reshape(-1, SMALL, 2, SMALL, 2).mean(axis=(2, 4))
    return blocks >= SMALL_BLACK_FROM


def every_small_picture() -> np.ndarray:
    """All 512 pictures that nine black-or-white pixels can make, in the order
    of the table: read like a page, white before black, the last pixel changing fastest."""
    cells = SMALL * SMALL
    codes = np.arange(2 ** cells)[:, None] >> np.arange(cells - 1, -1, -1) & 1
    return codes.astype(bool).reshape(-1, SMALL, SMALL)


@lru_cache(maxsize=None)
def whole_table(digit: int) -> np.ndarray:
    """The full table for the small pictures of one digit: for each of the 512
    possible pictures, how many of ours look exactly like it."""
    cells = SMALL * SMALL
    small = shrink(digits.of(digit)).reshape(-1, cells)
    codes = small @ (1 << np.arange(cells - 1, -1, -1))
    return np.bincount(codes, minlength=2 ** cells)


# --- how many numbers the full table holds, for other kinds of picture ----------------------

FULL_COLOUR = 256 ** 3       # red, green and blue, 256 strengths each: what a screen shows
WRITTEN_OUT_UP_TO = 27       # a number with more digits than this is described, not written out

# what the picture is, what a pixel can be, how many pixels, how many values a pixel can take
OTHER_PICTURES = (
    ("3 by 3", "black or white", 9, 2),
    ("8 by 8, our digits", "black or white", 64, 2),
    ("8 by 8, our digits", "17 shades of grey", 64, SHADES_OF_GREY),
    ("9 by 9", "black or white", 81, 2),
    ("64 by 64", "black or white", 64 * 64, 2),
    ("3 by 3", "full colour", 9, FULL_COLOUR),
    ("9 by 9", "full colour", 81, FULL_COLOUR),
    ("64 by 64", "full colour", 64 * 64, FULL_COLOUR),
)


def digits_in(number: int) -> int:
    """How many digits it takes to write the number down."""
    if number < 1:
        raise ValueError("Only numbers from 1 up.")
    guess = int(number.bit_length() * math.log10(2))        # one too few, or right
    return guess + 1 if number >= 10 ** guess else guess


def in_words(number: int) -> str:
    """The number written out, or how long it is if it is too long to read."""
    long = digits_in(number)
    return f"{number:,}" if long <= WRITTEN_OUT_UP_TO else f"a number with {long:,} digits"


def numbers_for_other_pictures() -> list[str]:
    """The size of the full table for a few kinds of picture, as lines to print."""
    lines = [f"{'picture':<22}{'each pixel is':<22}numbers in the full table"]
    lines += [f"{picture:<22}{pixel_is:<22}{in_words(numbers_needed(pixels, shades))}"
              for picture, pixel_is, pixels, shades in OTHER_PICTURES]
    return lines
