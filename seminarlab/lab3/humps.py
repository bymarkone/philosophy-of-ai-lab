"""Guess a world from data: fit a given number of humps to the dots.

The method is the usual one for this job. Start with humps spread evenly over
the data. Then repeat two steps: let every dot say which hump it most likely
belongs to, and move each hump to the middle of the dots that chose it."""

from __future__ import annotations

import math

import numpy as np

from seminarlab.lab3.worlds import Hump, World

NARROWEST = 0.5      # a hump may not get thinner than this, or it would sit on one dot and grow without limit


def fit_humps(data: np.ndarray, humps: int, rounds: int = 200, unit: str = "minutes") -> World:
    """The world with this many humps that best explains the data."""
    x = np.asarray(data, float)
    if humps < 1:
        raise ValueError("a model needs at least one hump")
    if len(x) < humps:
        raise ValueError(f"{humps} humps need at least {humps} dots, and there are {len(x)}")
    centres = np.quantile(x, (np.arange(humps) + 0.5) / humps)
    spreads = np.full(humps, max(x.std() / humps, NARROWEST))
    shares = np.full(humps, 1.0 / humps)
    for _ in range(rounds):
        z = (x[:, None] - centres[None, :]) / spreads[None, :]
        likely = shares * np.exp(-0.5 * z * z) / (spreads * math.sqrt(2 * math.pi)) + 1e-300
        belongs = likely / likely.sum(axis=1, keepdims=True)          # each dot's vote, one row per dot
        weight = belongs.sum(axis=0) + 1e-12
        new_centres = (belongs * x[:, None]).sum(axis=0) / weight
        new_spreads = np.sqrt((belongs * (x[:, None] - new_centres) ** 2).sum(axis=0) / weight)
        new_spreads = np.maximum(new_spreads, NARROWEST)
        new_shares = np.maximum(weight / len(x), 1e-6)
        moved = np.abs(new_centres - centres).max()
        centres, spreads, shares = new_centres, new_spreads, new_shares
        if moved < 1e-6:
            break
    order = np.argsort(centres)
    return World(tuple(Hump(f"hump {i + 1}", float(shares[k]), float(centres[k]), float(spreads[k]))
                       for i, k in enumerate(order)), unit=unit)
