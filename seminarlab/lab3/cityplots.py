"""The city as a picture. Every person is a small figure. On top they stand in
columns by commute time, so the outline of the crowd is the distribution.
Below is a map drawn in minutes from work, with each person at home."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.path import Path

from seminarlab.lab2.perceptronplots import CLASS, GREY, INK
from seminarlab.lab3.worlds import World

SHAPE, MODEL = CLASS                                             # the world is blue, a model is red
GROUPS = ("#1f618d", "#b9770e", "#1e8449", "#6c3483", "#117a65")  # one colour per group of people
FIELDS, QUARTER, WATER, FOG = "#e6efdc", "#f6ecd6", "#b7d6ea", "0.93"
CROWD_PT, WIDTH_PT = 150.0, 440.0                                # rough size of the crowd panel, in points


def _person() -> Path:
    """A small figure: a head, a body and two legs."""
    head = Path.circle((0.0, 0.34), 0.15)
    body = [(-0.2, 0.15), (0.2, 0.15), (0.2, -0.12), (0.16, -0.12), (0.16, -0.5), (0.03, -0.5), (0.03, -0.15),
            (-0.03, -0.15), (-0.03, -0.5), (-0.16, -0.5), (-0.16, -0.12), (-0.2, -0.12), (-0.2, 0.15)]
    codes = [Path.MOVETO] + [Path.LINETO] * (len(body) - 2) + [Path.CLOSEPOLY]
    return Path.make_compound_path(head, Path(body, codes))


def _house() -> Path:
    points = [(-0.4, -0.5), (0.4, -0.5), (0.4, 0.05), (0.0, 0.5), (-0.4, 0.05), (-0.4, -0.5)]
    return Path(points, [Path.MOVETO] + [Path.LINETO] * 4 + [Path.CLOSEPOLY])


PERSON, HOUSE = _person(), _house()


def likely_group(world: World, values: np.ndarray) -> np.ndarray:
    """For each value, the group of the world it most likely belongs to."""
    values = np.asarray(values, float)
    scores = [s * np.exp(-0.5 * ((values - h.centre) / h.spread) ** 2) / h.spread
              for s, h in zip(world.shares, world.humps)]
    return np.argmax(np.array(scores), axis=0)


def stack(values: np.ndarray, edges: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Stand each person in the column for their value. Returns the number of
    the column and how many people were already standing in it."""
    values = np.asarray(values, float)
    column = np.clip(np.searchsorted(edges, values, side="right") - 1, 0, len(edges) - 2)
    order = np.zeros(len(values), int)
    seen: dict[int, int] = {}
    for i, c in enumerate(column):
        order[i] = seen.get(int(c), 0)
        seen[int(c)] = order[i] + 1
    return column, order


def _columns(people_count: int) -> int:
    return 34 if people_count <= 100 else 50 if people_count <= 600 else 70


def _abreast(fullest: float, column_pt: float) -> tuple[int, float, float]:
    """How many people stand side by side in one column, how many rows the
    panel then needs, and how tall a figure is in points. More abreast means
    fewer rows and bigger figures, as long as they still fit the column."""
    best = (1, 0.0, 0.0)
    for side_by_side in range(1, 13):
        rows = max(6.0, fullest / side_by_side) * 1.12
        tall = float(np.clip(CROWD_PT / rows, 3.0, 26.0))
        if side_by_side == 1 or side_by_side * 0.45 * tall <= column_pt:
            best = (side_by_side, rows, tall)
    return best


def _crowd(ax: plt.Axes, span: tuple[float, float], world: World | None, people: np.ndarray | None,
           model: World | None, invented: np.ndarray | None, colour_groups: bool) -> None:
    crowd = invented if invented is not None else people
    count = len(crowd) if crowd is not None and len(crowd) else 300
    edges = np.linspace(span[0], span[1], _columns(count) + 1)
    step = edges[1] - edges[0]
    xs = np.linspace(span[0], span[1], 600)
    fullest = float(world.height(xs).max() * count * step) if world is not None else 0.0
    if crowd is not None and len(crowd):
        column, order = stack(crowd, edges)
        fullest = max(fullest, order.max() + 1.0)
    abreast, top, tall = _abreast(fullest, WIDTH_PT / (len(edges) - 1))
    scale = count * step / abreast                       # from "how common" to rows of people
    if world is not None:
        ax.fill_between(xs, world.height(xs) * scale, color=SHAPE, alpha=0.16, lw=0)
        ax.plot(xs, world.height(xs) * scale, color=SHAPE, lw=1.2, label="the city as it really is")
    if crowd is not None and len(crowd):
        x = edges[column] + step * ((order % abreast) + 0.5) / abreast
        if invented is not None:
            colours, label = MODEL, "people the model made up"
        elif colour_groups and world is not None:
            colours, label = [GROUPS[g % len(GROUPS)] for g in likely_group(world, crowd)], None
        else:
            colours, label = INK, "the people we asked"
        ax.scatter(x, order // abreast + 0.5, marker=PERSON, s=tall * tall, color=colours, lw=0, label=label, zorder=3)
    if model is not None:
        ax.plot(xs, np.minimum(model.height(xs) * scale, top * 2), color=MODEL, lw=2.2,
                label="the model's guess", zorder=4)
        if len(model.humps) > 1:
            for k, (share, h) in enumerate(zip(model.shares, model.humps)):
                alone = World((h,)).height(xs) * share * scale
                ax.plot(xs, np.minimum(alone, top * 2), color=MODEL, lw=0.8, alpha=0.7, zorder=3.5,
                        label="each of its humps" if k == 0 else None)
        ax.scatter([h.centre for h in model.humps], np.full(len(model.humps), top * 0.03), marker="^", s=90,
                   color=MODEL, edgecolor="white", lw=0.8, zorder=5, clip_on=False, label="the middle of a hump")
    ax.set_ylim(0, top)
    ax.set_yticks([])
    ax.set_ylabel("how many", color=GREY, fontsize=9)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("0.8")
    if ax.get_legend_handles_labels()[0]:
        ax.legend(loc="upper right", fontsize=8, frameon=False, markerscale=min(1.0, 11 / tall))


def _place(count: int, seed: int) -> np.ndarray:
    """Where on the map, north to south, each person's home is. Person number
    k always gets the same place, so asking more people moves nobody."""
    return np.random.default_rng([seed, 7]).uniform(0.12, 0.84, count)


def _map(ax: plt.Axes, span: tuple[float, float], world: World | None, people: np.ndarray | None,
         invented: np.ndarray | None, river: tuple[float, float] | None, railway: float | None,
         fog: bool, colour_groups: bool) -> None:
    ax.set_facecolor(FOG if fog else FIELDS)
    if fog:
        pass
    elif world is not None:
        if river is not None:
            ax.axvspan(*river, color=WATER, lw=0, zorder=0.5)
            ax.text(sum(river) / 2, 0.5, "river", rotation=90, ha="center", va="center", fontsize=8,
                    color="#3b6f8f", style="italic", zorder=0.6)
        rng = np.random.default_rng(5)
        for i, h in enumerate(world.humps):
            left, wide = h.centre - 2.3 * h.spread, 4.6 * h.spread
            ax.add_patch(FancyBboxPatch((left, 0.07), wide, 0.86, boxstyle="round,pad=0,rounding_size=0.8",
                                        mutation_aspect=0.02, fc=QUARTER, ec="#d9c9a3", lw=0.8, zorder=1))
            ax.text(h.centre, 0.975, h.name, ha="center", va="top", fontsize=8,
                    color=GROUPS[i % len(GROUPS)], zorder=5)
            ax.scatter(rng.uniform(left + 0.6, left + wide - 0.6, 9), rng.uniform(0.14, 0.8, 9), marker=HOUSE,
                       s=70, color="#d8c7a2", lw=0, zorder=1.5)
        if railway is not None:
            ax.plot([0, railway], [0.5, 0.5], color="0.35", lw=2.6, zorder=2)
            ax.plot([0, railway], [0.5, 0.5], color="white", lw=1.4, ls=(0, (3, 3)), zorder=2.1)
            ax.text(railway, 0.56, "station", ha="center", fontsize=7, color="0.3", zorder=5)
    if span[0] < 0 and invented is not None:
        ax.axvspan(span[0], 0, color="0.8", alpha=0.6, lw=0, zorder=0.4)
        ax.text(span[0] / 2, 0.06, "arrives before\nleaving home", ha="center", va="bottom",
                fontsize=7, color="0.35", zorder=5)
    ax.add_patch(Rectangle((-0.9, 0.3), 1.8, 0.4, fc="0.25", ec="none", zorder=4))
    ax.text(0, 0.24, "work", ha="center", va="top", fontsize=8, color=INK, zorder=5)
    for crowd, colour, seed in ((people, INK, 1), (invented, MODEL, 2)):
        if crowd is None or not len(crowd):
            continue
        if crowd is people and colour_groups and world is not None:
            colour = [GROUPS[g % len(GROUPS)] for g in likely_group(world, crowd)]
        tall = 15.0 if len(crowd) <= 60 else 11.0 if len(crowd) <= 300 else 7.0
        ax.scatter(crowd, _place(len(crowd), seed), marker=PERSON, s=tall * tall, color=colour, lw=0,
                   alpha=1.0 if len(crowd) <= 300 else 0.75, zorder=3)
    ax.set_ylim(0, 1)
    ax.set_yticks([])
    ax.set_ylabel("the map, in fog" if fog else "the map", color=GREY, fontsize=9)
    for s in ax.spines.values():
        s.set_color("0.8")


def draw_city(world: World | None = None, people: np.ndarray | None = None, model: World | None = None,
              invented: np.ndarray | None = None, city_map: str | None = "city",
              river: tuple[float, float] | None = None, railway: float | None = None,
              span: tuple[float, float] | None = None, colour_groups: bool = False,
              title: str | None = None) -> plt.Figure:
    """The crowd, and under it the map.

    world      draw the city as it really is: its outline on top, its quarters on the map
    people     the people we asked, as dark figures
    model      a model's guess, as a red line
    invented   people a model made up, as red figures (they replace `people` in the crowd)
    city_map   "city" for the map, "fog" for a map nobody can see, None for no map
    """
    if city_map not in ("city", "fog", None):
        raise ValueError('city_map is "city", "fog" or None')
    if span is None:
        spans = [w.span() for w in (world, model) if w is not None]
        spans += [(float(np.min(c)) - 2, float(np.max(c)) + 2) for c in (people, invented) if c is not None and len(c)]
        if not spans:
            raise ValueError("nothing to draw: give a world, people, or a model")
        span = (min(s[0] for s in spans), max(s[1] for s in spans))
    if city_map is None:
        fig, top = plt.subplots(figsize=(7.4, 2.9))
        bottom = top
    else:
        fig, (top, bottom) = plt.subplots(2, 1, figsize=(7.4, 4.6), sharex=True,
                                          gridspec_kw={"height_ratios": [2, 1.25], "hspace": 0.06})
        _map(bottom, span, world, people, invented, river, railway, city_map == "fog", colour_groups)
    _crowd(top, span, world, people, model, invented, colour_groups)
    top.set_xlim(*span)
    bottom.tick_params(colors=GREY, labelsize=8)
    unit = next((w.unit for w in (world, model) if w is not None), "minutes" if city_map else "")
    if unit:
        bottom.set_xlabel(f"{unit} from home to work" if unit == "minutes" else unit, color=GREY, fontsize=9)
    if title:
        top.set_title(title, fontsize=10, color=INK, loc="left")
    return fig
