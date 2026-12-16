"""Pictures for Part E. Patients as small figures, standing in two groups:
those who got the drug and those who did not. And the dial that shows how
far the records can drift from what the drug does."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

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
    inner = leans[1:-1]                                   # at the two ends there is no like-with-like to compare
    ax.plot(inner, [100 * causes.with_habit(causes.SOUTH, int(k)).adjusted().difference for k in inner],
            color=WELL, lw=2.4, ls=(0, (4, 4)))
    ax.text(97, does - 8, "the records, adjusted with the diagram", color=WELL, fontsize=9, ha="right")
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


# --- causal diagrams (Pearl) ---------------------------------------------------------------

def _node(ax: plt.Axes, x: float, y: float, label: str, sub: str = "",
          unobserved: bool = False, accent: str | None = None) -> None:
    """One variable in a causal diagram: a rounded box, dashed when not in the records."""
    w, h = 1.9, 0.72
    edge = accent or (GREY if unobserved else INK)
    face = "#f6f6f4" if unobserved else "white"
    box = FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.06,rounding_size=0.14",
                         fc=face, ec=edge, lw=1.4, ls="--" if unobserved else "-", zorder=3)
    ax.add_patch(box)
    ax.text(x, y + (0.11 if sub else 0.0), label, ha="center", va="center",
            fontsize=10.5, fontweight="bold", color=accent or INK, zorder=4)
    if sub:
        ax.text(x, y - 0.19, sub, ha="center", va="center", fontsize=7.8, color=GREY, style="italic", zorder=4)


def _arrow(ax: plt.Axes, start: tuple[float, float], end: tuple[float, float],
           colour: str = INK, label: str = "", offset: tuple[float, float] = (0.0, 0.0),
           ha: str = "center", cut: bool = False) -> None:
    """A causal arrow from one variable to another, optionally crossed out for an intervention."""
    arrow = FancyArrowPatch(start, end, arrowstyle="-|>,head_length=7,head_width=4.5",
                            color=colour, lw=1.6 if not cut else 1.2,
                            ls="--" if cut else "-", alpha=0.35 if cut else 0.95, zorder=2)
    ax.add_patch(arrow)
    mx, my = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
    if cut:
        d = 0.16
        ax.plot([mx - d, mx + d], [my - d, my + d], color=DONE, lw=2.4, zorder=5)
        ax.plot([mx - d, mx + d], [my + d, my - d], color=DONE, lw=2.4, zorder=5)
    if label:
        ax.text(mx + offset[0], my + offset[1], label, ha=ha, va="center",
                fontsize=8.5, color=DONE if cut else colour, linespacing=1.25, zorder=5)


def _causal_panel(ax: plt.Axes, title: str, *, doctor_arrow: bool, cut_doctor: bool,
                  drug_label: str, drug_colour: str, show_coin: bool = False, note: str = "") -> None:
    top, left, right = (0.0, 1.55), (-1.95, 0.0), (1.95, 0.0)
    _node(ax, *top, "how ill", "not in the records", unobserved=True)
    _node(ax, *left, "drug")
    _node(ax, *right, "recovery")

    # how ill -> recovery (always present)
    _arrow(ax, (0.62, 1.13), (1.42, 0.44), colour=GREY, label="harder to\nrecover", offset=(0.30, 0.16), ha="left")
    # drug -> recovery (what the drug itself does)
    _arrow(ax, (-0.92, 0.0), (0.92, 0.0), colour=drug_colour, label=drug_label, offset=(0.0, -0.32))
    # how ill -> drug (the doctors' habit — absent in North, present in South, cut by a coin)
    if doctor_arrow:
        _arrow(ax, (-0.62, 1.13), (-1.42, 0.44), colour=SEEN,
               label="cut by coin" if cut_doctor else "doctors' habit\n(confounder)",
               offset=(-0.26, 0.18), ha="right", cut=cut_doctor)
    if show_coin:
        coin = (-4.05, 0.0)
        _node(ax, *coin, "coin", "50 / 50", accent=DONE)
        _arrow(ax, (-3.02, 0.0), (-2.98, 0.0), colour=DONE)     # tiny gap handled below
    if note:
        ax.text(0.0, -0.92, note, ha="center", va="top", fontsize=8.5, color=GREY, style="italic")
    ax.set_xlim(-5.15 if show_coin else -3.35, 3.35)
    ax.set_ylim(-1.25, 2.25)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=10, color=INK, loc="left", pad=6)


def draw_causal_models() -> plt.Figure:
    """The causal diagrams of the North and South hospitals side by side.
    Arrows mean 'affects'. A dashed box is not in the hospital's records."""
    fig, (north, south) = plt.subplots(1, 2, figsize=(11.6, 3.8))
    _causal_panel(north, "The North hospital: no arrow from how ill to drug",
                  doctor_arrow=False, cut_doctor=False, drug_label="drug harms (−20 pts)", drug_colour=DONE,
                  note="Doctors treat mild and severe alike: only one path connects drug and recovery.")
    _causal_panel(south, "The South hospital: how ill affects both",
                  doctor_arrow=True, cut_doctor=False, drug_label="drug helps (+10 pts)", drug_colour=WELL,
                  note="Two paths connect drug and recovery, so the records mix them together.")
    fig.tight_layout()
    return fig


def draw_intervention() -> plt.Figure:
    """Seeing against doing, as causal diagrams of the South hospital.
    Intervening with a coin cuts the arrow from how ill into drug."""
    fig, (seeing, doing) = plt.subplots(1, 2, figsize=(12.2, 3.8), gridspec_kw={"width_ratios": (1.0, 1.28)})
    _causal_panel(seeing, "Seeing: the South hospital's records",
                  doctor_arrow=True, cut_doctor=False, drug_label="drug helps (+10 pts)", drug_colour=WELL,
                  note="Observing who got the drug follows both paths.")
    _causal_panel(doing, "Doing: a coin decides who gets the drug",
                  doctor_arrow=True, cut_doctor=True, drug_label="drug helps (+10 pts)", drug_colour=WELL,
                  show_coin=False, note="Cutting the arrow into drug leaves only what the drug does.")
    # Draw the coin cleanly to the left of `drug` in the Doing panel
    doing.set_xlim(-4.95, 3.35)
    _node(doing, -4.25, 0.0, "coin", "50 / 50", accent=DONE)
    _arrow(doing, (-3.22, 0.0), (-2.98, 0.0), colour=DONE)
    fig.tight_layout()
    return fig


# --- causal diagrams ---------------------------------------------------------------------------

SPOT = {causes.ILLNESS: (0.56, 0.82), causes.DRUG: (0.22, 0.22), causes.RECOVERY: (0.86, 0.22), causes.COIN: (0.10, 0.82)}
HALF_W, HALF_H = 0.135, 0.085                    # half the size of a box


def _edge(start: tuple[float, float], end: tuple[float, float]) -> tuple[tuple[float, float], tuple[float, float]]:
    """Where an arrow leaves the box at `start` and reaches the box at `end`."""
    (x0, y0), (x1, y1) = start, end
    dx, dy = x1 - x0, y1 - y0
    reach = min(HALF_W / abs(dx) if dx else np.inf, HALF_H / abs(dy) if dy else np.inf) * 1.12
    return (x0 + dx * reach, y0 + dy * reach), (x1 - dx * reach, y1 - dy * reach)


def _diagram(ax: plt.Axes, hospital: causes.Hospital, by_coin: bool, title: str) -> None:
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

    drawn = causes.arrows(hospital, by_coin)
    cut = [arrow for arrow in causes.arrows(hospital) if by_coin and arrow not in drawn]
    effect = hospital.experiment().difference
    for arrow, style in [(a, "solid") for a in drawn] + [(a, "cut") for a in cut]:
        start, end = _edge(SPOT[arrow[0]], SPOT[arrow[1]])
        colour = INK
        if arrow == (causes.DRUG, causes.RECOVERY):
            colour = WELL if effect > 0 else DONE
            ax.text(0.54, 0.13, "helps" if effect > 0 else "harms", ha="center", fontsize=10, color=colour, fontweight="bold")
        ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=18, lw=2.0 if style == "solid" else 1.4,
                                     color=colour if style == "solid" else "0.72", ls="-" if style == "solid" else (0, (4, 3))))
        if style == "cut":
            mx, my = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
            ax.plot([mx - 0.035, mx + 0.035], [my - 0.05, my + 0.05], color=DONE, lw=2.4)
            ax.plot([mx - 0.035, mx + 0.035], [my + 0.05, my - 0.05], color=DONE, lw=2.4)
            ax.text(mx + 0.06, my, "cut", fontsize=9, color=DONE, va="center")
    names = {name for arrow in drawn for name in arrow} | {causes.ILLNESS, causes.DRUG, causes.RECOVERY}
    for name in names:
        x, y = SPOT[name]
        hidden = name == causes.ILLNESS
        ax.add_patch(FancyBboxPatch((x - HALF_W, y - HALF_H), 2 * HALF_W, 2 * HALF_H, boxstyle="round,pad=0.012",
                                    facecolor="white", edgecolor=GREY if hidden else INK, lw=1.3,
                                    ls=(0, (3, 2)) if hidden else "-", zorder=3))
        ax.text(x, y, name, ha="center", va="center", fontsize=10, color=INK, zorder=4)
    ax.text(SPOT[causes.ILLNESS][0], SPOT[causes.ILLNESS][1] + HALF_H + 0.035, "not in the records", ha="center",
            fontsize=8, color=GREY)
    ax.set_xlim(-0.08, 1.04)
    ax.set_ylim(0.04, 1.0)
    ax.axis("off")
    ax.set_title(title, fontsize=10, color=INK, loc="left")


def draw_diagrams(by_coin: bool = False) -> plt.Figure:
    """The North and the South hospital as causal diagrams. A box is
    something that varies from patient to patient; an arrow from A to B says
    that changing A changes B. With `by_coin`, the coin decides who gets the
    drug, and the arrow from the illness to the drug is cut."""
    fig, axes = plt.subplots(1, 2, figsize=(11.6, 3.7))
    what = ", when a coin gives the drug" if by_coin else ""
    for ax, hospital in zip(axes, (causes.NORTH, causes.SOUTH)):
        _diagram(ax, hospital, by_coin, f"{hospital.name[0].upper()}{hospital.name[1:]}{what}")
    fig.tight_layout()
    return fig


def draw_first_diagram() -> plt.Figure:
    """The diagram the records suggest before anything else is known: two
    boxes, the two things written down, and one arrow between them."""
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

    fig, ax = plt.subplots(figsize=(5.8, 1.9))
    start, end = _edge(SPOT[causes.DRUG], SPOT[causes.RECOVERY])
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=18, lw=2.0, color=DONE))
    ax.text(0.54, 0.08, "harms?", ha="center", fontsize=10, color=DONE, fontweight="bold")
    for name in (causes.DRUG, causes.RECOVERY):
        x, y = SPOT[name]
        ax.add_patch(FancyBboxPatch((x - HALF_W, y - HALF_H), 2 * HALF_W, 2 * HALF_H, boxstyle="round,pad=0.012",
                                    facecolor="white", edgecolor=INK, lw=1.3, zorder=3))
        ax.text(x, y, name, ha="center", va="center", fontsize=10, color=INK, zorder=4)
    ax.set_xlim(-0.08, 1.04)
    ax.set_ylim(0.0, 0.42)
    ax.axis("off")
    ax.set_title("What the records seem to say", fontsize=10, color=INK, loc="left")
    fig.tight_layout()
    return fig


# --- the two futures of every patient -----------------------------------------------------------

FATES = (("either_way", "recovers either way"), ("saved", "saved by the drug"),
         ("harmed", "harmed by the drug"), ("neither", "does not recover either way"))
RECOVERS = {"either_way": (True, True), "saved": (True, False), "harmed": (False, True), "neither": (False, False)}


def draw_fates(harmed_in_100: int = 10) -> plt.Figure:
    """A hundred patients, each drawn twice: on the left as she fares with
    the drug, on the right as the same patient fares without it. She stands
    in the same place in both. The four kinds of patient stand in blocks."""
    world = causes.fates(harmed_in_100 / 100)
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 5.4), sharey=True)
    for side, (ax, title) in enumerate(zip(axes, ("If she gets the drug", "If the same patient gets no drug"))):
        top = 0.0
        for kind, label in FATES:
            people = round(FIGURES * getattr(world, kind))
            if people:
                _block(ax, 0.0, top, people, people if RECOVERS[kind][side] else 0)
                if side == 0:
                    ax.text(-0.9, top - (_rows(people) - 1) / 2, f"{label}: {people}", ha="right", va="center",
                            fontsize=9, color=INK, clip_on=False)
                top -= _rows(people) + 0.7
        table = world.experiment()
        ax.set_xlim(-0.8, ABREAST - 0.2)
        ax.set_ylim(-15.5, 1.0)
        ax.axis("off")
        ax.set_title(f"{title}\n{(table.with_drug, table.without)[side]:.0%} recover", fontsize=10, color=INK, loc="left")
    fig.subplots_adjust(left=0.27, right=0.98, top=0.9, bottom=0.02, wspace=0.12)
    return fig
