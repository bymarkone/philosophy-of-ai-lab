"""Handwritten digits: 1,797 small pictures, 8 by 8 pixels, written by 43
people. The set ships with scikit-learn, so nothing is downloaded."""

from __future__ import annotations

from functools import lru_cache

import numpy as np


@lru_cache(maxsize=None)
def load() -> tuple[np.ndarray, np.ndarray]:
    """The pictures, with every pixel between 0 (paper) and 1 (full ink), and
    the digit each picture shows."""
    from sklearn.datasets import load_digits

    data = load_digits()
    return data.images / 16.0, data.target


def of(digit: int) -> np.ndarray:
    """All the pictures of one digit."""
    images, labels = load()
    return images[labels == digit]
