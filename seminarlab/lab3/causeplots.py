"""Pictures for Part E. Patients as small figures, standing in two groups:
those who got the drug and those who did not. And the dial that shows how
far the records can drift from what the drug does."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from seminarlab.lab2.perceptronplots import GREY, INK
from seminarlab.lab3 import causes
from seminarlab.lab3.cityplots import PERSON

WELL, ILL = "#1e8449", "0.74"                    # a patient who recovered is green, one who did not is grey
SEEN, DONE = "#1f618d", "#b03a2e"                # what the records show is blue, what an experiment shows is red
ABREAST = 10                                     # figures in a row
FIGURES = 100                                    # every picture shows a hundred figures for all the patients


def _block(ax: plt.Axes, left: float, top: float, people: int, well: int) -> None:
    """Stand `people` figures in rows of ten from `top` down, the recovered ones first."""
    spots = np.array([(left + k % ABREAST, top - k // ABREAST) for k in range(people)], float).reshape(-1, 2)
    for which, colour in ((slice(0, well), WELL), (slice(well, people), ILL)):
        if len(spots[which]):
            ax.scatter(*spots[which].T, marker=PERSON, s=95, color=colour, lw=0, zorder=3)


def _rows(people: int) -> int:
    return int(np.ceil(people / ABREAST))


def _hospital(ax: plt.Axes, hospital: causes.Hospital, by_coin: bool, severity: bool, title: str) -> None:
    kinds = hospital.groups(by_coin)
    table = hospital.experiment() if by_coin else hospital.records()
    people = {kind: round(FIGURES * share) for kind, (share, _) in kinds.items()}
    well = {kind: round(FIGURES * share * rate) for kind, (share, rate) in kinds.items()}
    mild_rows = max(_rows(people[(False, drug)]) for drug in (True, False))      # so that both groups line up
    for arm, (drug, name, rate) in enumerate(((True, "got the drug", table.with_drug), (False, "no drug", table.without))):
        left = arm * (ABREAST + 5.5)
        ax.text(left + (ABREAST - 1) / 2, 2.6, name, ha="center", fontsize=10, color=INK, fontweight="bold")
        ax.text(left + (ABREAST - 1) / 2, 1.4, f"{rate:.0%} recovered", ha="center", fontsize=10, color=WELL)
        if severity:
            for ill, top, label in ((False, 0.0, "mild"), (True, -mild_rows - 0.9, "severe")):
                _block(ax, left, top, people[(ill, drug)], well[(ill, drug)])
                if arm == 0:
                    ax.text(left - 0.8, top, label, ha="right", va="center", fontsize=9, color=GREY)
        else:
            _block(ax, left, 0.0, people[(False, drug)] + people[(True, drug)], well[(False, drug)] + well[(True, drug)])
    if severity:
        ax.axhline(-mild_rows + 0.05, xmin=0.12, xmax=0.98, color="0.88", lw=0.8)
    ax.set_xlim(-4.5, 2 * ABREAST + 6)
    ax.set_ylim(-9.6, 3.6)
    ax.axis("off")
    ax.set_title(title, fontsize=10, color=INK, loc="left")


def draw_hospital() -> plt.Figure:
    """The records of one hospital, as they are written down: who got the
    drug and who recovered. (The North and the South keep the same records.)"""
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    _hospital(ax, causes.SOUTH, by_coin=False, severity=False, title="The hospital's records")
    ax.set_ylim(-5.6, 3.6)
    fig.tight_layout()
    return fig


def draw_records(severity: bool = False, by_coin: bool = False) -> plt.Figure:
    """The North and the South hospital side by side. Every figure stands
    for one patient in a hundred; green means recovered. With `severity`,
    the mild and the severe cases stand apart. With `by_coin`, a coin gave
    the drug instead of the doctors."""
    fig, axes = plt.subplots(1, 2, figsize=(12.4, 4.6))
    what = "an experiment: a coin gives the drug" if by_coin else "the records"
    for ax, hospital in zip(axes, (causes.NORTH, causes.SOUTH)):
        _hospital(ax, hospital, by_coin, severity, f"{hospital.name[0].upper()}{hospital.name[1:]}, {what}")
    fig.tight_layout()
    return fig


def draw_dial(lean: int = 60) -> plt.Figure:
    """The South hospital with other doctors. The blue curve is what the
    records show, for every setting of the dial. The red line is what the
    drug does. The dot is where the dial stands."""
    leans = np.arange(-100, 101, 2)
    seen = [100 * causes.with_habit(causes.SOUTH, int(k)).records().difference for k in leans]
    here = causes.with_habit(causes.SOUTH, lean)
    does = 100 * causes.SOUTH.experiment().difference
    fig, ax = plt.subplots(figsize=(8.6, 3.9))
    ax.axhline(0, color=GREY, lw=0.8)
    ax.axhline(does, color=DONE, lw=2)
    ax.plot(leans, seen, color=SEEN, lw=2)
    ax.scatter([lean], [100 * here.records().difference], s=110, color=SEEN, edgecolor="white", lw=1.5, zorder=4)
    ax.text(-97, does + 3, f"what the drug does: {does:+.0f} points", color=DONE, fontsize=9)
    ax.text(-78, 57, "what the records show", color=SEEN, fontsize=9)
    ax.set_xlim(-100, 100)
    ax.set_ylim(-48, 68)
    ax.set_xticks([-100, -50, 0, 50, 100], ["only the mild\nget the drug", "", "half of everybody", "", "only the severe\nget the drug"])
    ax.set_ylabel("recovered with the drug,\nless recovered without (points)", fontsize=9, color=INK)
    ax.tick_params(colors=GREY, labelsize=8)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.set_title(f"The records show {100 * here.records().difference:+.0f} points. "
                 f"The drug does {does:+.0f}.", fontsize=10, color=INK, loc="left")
    fig.tight_layout()
    return fig


def draw_mystery(number: int, experiment: bool = False) -> plt.Figure:
    """One hospital of the game as bars: the share who recovered with the
    drug and without it, in the records and, if asked for, in an experiment."""
    hospital = causes.mystery(number)
    shown = [("the records", hospital.records(), SEEN)] + ([("an experiment", hospital.experiment(), DONE)] if experiment else [])
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.2), sharey=True)
    for ax, (name, table, colour) in zip(axes, shown):
        ax.bar(["got the drug", "no drug"], [table.with_drug, table.without], color=[colour, "0.72"], width=0.55)
        for x, share in enumerate((table.with_drug, table.without)):
            ax.text(x, share + 0.02, f"{share:.0%}", ha="center", fontsize=10, color=INK)
        ax.set_ylim(0, 1.12)
        ax.set_yticks([])
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.tick_params(colors=GREY, labelsize=9)
        ax.set_title(f"{hospital.name}, {name}: {100 * table.difference:+.0f} points", fontsize=10, color=INK, loc="left")
    for ax in axes[len(shown):]:
        ax.axis("off")
    fig.tight_layout()
    return fig
