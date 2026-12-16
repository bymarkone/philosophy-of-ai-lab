"""Draw the small sample pictures for the table of sizes in Part C and save
them under labs/lab3/img. Run from the repo root: .venv/bin/python -m tools.lab3.samples

The digit rows show one of our 3s. The other rows show the flower photograph
that ships with scikit-learn, made as small as the row says."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

from seminarlab.lab3 import digits, pixelchain

OUT = Path(__file__).resolve().parents[2] / "labs" / "lab3" / "img"
SHOWN_AT = 192               # every sample is blown up to this many screen pixels, with hard edges


def _flower(side: int) -> np.ndarray:
    """The flower photograph cut square and made `side` by `side`, in full colour."""
    from sklearn.datasets import load_sample_image

    photo = load_sample_image("flower.jpg")
    high, wide = photo.shape[:2]
    left = (wide - high) // 2
    square = Image.fromarray(photo[:, left:left + high])
    return np.asarray(square.resize((side, side), Image.Resampling.BOX))


def _black_or_white(colour: np.ndarray) -> np.ndarray:
    """A colour picture with every pixel made black or white: white where it is
    lighter than the picture is on average."""
    light = colour.mean(axis=2)
    return np.where(light >= light.mean(), 255, 0).astype(np.uint8)


def _ink(picture: np.ndarray) -> np.ndarray:
    """A digit (0 paper, 1 full ink) as grey values: ink is dark."""
    return (255 * (1 - np.asarray(picture, float))).round().astype(np.uint8)


def samples() -> dict[str, np.ndarray]:
    """One small picture for every row of the table, by the name of its file."""
    three = digits.of(3)[0]
    small_three = pixelchain.every_small_picture()[int(np.argmax(pixelchain.whole_table(3)))]
    return {
        "3x3-bw": _ink(small_three),
        "8x8-bw": _ink(three >= pixelchain.BLACK_FROM),
        "8x8-grey": _ink(three),
        "9x9-bw": _black_or_white(_flower(9)),
        "64x64-bw": _black_or_white(_flower(64)),
        "3x3-colour": _flower(3),
        "9x9-colour": _flower(9),
        "64x64-colour": _flower(64),
    }


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, picture in samples().items():
        path = OUT / f"{name}.png"
        Image.fromarray(picture).resize((SHOWN_AT, SHOWN_AT), Image.Resampling.NEAREST).save(path)
        print(f"wrote {path}")
