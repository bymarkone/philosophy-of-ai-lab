"""Part E: seeing against doing. A made-up hospital, a drug, and records of
who took it and who recovered. Some patients arrive severely ill, and the
records do not say which. Doctors may prefer to give the drug to the severe
cases, and then the records show something the drug does not do.

Nothing here is drawn at random. A hospital is a handful of shares, and its
records are worked out from them exactly, as for a hospital with very many
patients."""

from __future__ import annotations

from dataclasses import dataclass, replace

HELPS, HARMS, NOTHING = "the drug helps", "the drug harms", "the drug does nothing"
ANSWERS = (HELPS, HARMS, NOTHING)
SMALL = 0.005                # a difference smaller than this counts as nothing


@dataclass(frozen=True)
class Table:
    """What you can read off a set of patients: the share who got the drug,
    and the share who recovered with it and without it."""
    took: float
    with_drug: float
    without: float

    @property
    def difference(self) -> float:
        """Recovered with the drug, less recovered without. Above 0 looks good for the drug."""
        return self.with_drug - self.without


@dataclass(frozen=True)
class Row:
    """One line of the records once the illness is written in."""
    illness: str                 # "mild" or "severe"
    share: float                 # the share of all patients who are of this kind
    with_drug: float             # the share of them who recovered with the drug
    without: float               # and without it


@dataclass(frozen=True)
class Hospital:
    name: str
    severe: float                                    # the share of patients who arrive severely ill
    gives: tuple[float, float]                       # how often a doctor gives the drug: to a mild case, to a severe one
    recovers: tuple[tuple[float, float], tuple[float, float]]   # recovers[severe][drug]: the share who recover

    def __post_init__(self) -> None:
        shares = (self.severe, *self.gives, *self.recovers[0], *self.recovers[1])
        if not all(0.0 <= share <= 1.0 for share in shares):
            raise ValueError("Every share of a hospital lies between 0 and 1.")

    def groups(self, by_coin: bool = False) -> dict[tuple[bool, bool], tuple[float, float]]:
        """The four kinds of patient, (severe, drug): the share of all patients
        who are of that kind, and the share of that kind who recover. With
        `by_coin`, a coin gives the drug instead of the doctor."""
        gives = (0.5, 0.5) if by_coin else self.gives
        kinds = {}
        for severe in (False, True):
            ill = self.severe if severe else 1.0 - self.severe
            for drug in (False, True):
                given = gives[severe] if drug else 1.0 - gives[severe]
                kinds[(severe, drug)] = (ill * given, self.recovers[severe][drug])
        return kinds

    def _table(self, by_coin: bool) -> Table:
        kinds = self.groups(by_coin)
        took = sum(share for (_, drug), (share, _) in kinds.items() if drug)
        if not 0.0 < took < 1.0:
            raise ValueError("To compare, some patients must get the drug and some must not.")
        with_drug = sum(share * well for (_, drug), (share, well) in kinds.items() if drug) / took
        without = sum(share * well for (_, drug), (share, well) in kinds.items() if not drug) / (1.0 - took)
        return Table(took, with_drug, without)

    def records(self) -> Table:
        """Seeing: what the hospital's records show. Severity is not in them."""
        return self._table(by_coin=False)

    def experiment(self) -> Table:
        """Doing: a coin decides who gets the drug, whatever the doctor thinks."""
        return self._table(by_coin=True)

    def with_illness(self) -> tuple[Row, ...]:
        """The records again, with the illness written in: for the mild and
        for the severe cases, their share of all patients and the share who
        recovered with the drug and without it."""
        kinds = self.groups()
        rows = []
        for severe, label in ((False, "mild"), (True, "severe")):
            if min(kinds[(severe, True)][0], kinds[(severe, False)][0]) <= 0.0:
                raise ValueError(f"No like-with-like for the {label} cases: they all got the drug, or none of them did.")
            rows.append(Row(label, kinds[(severe, True)][0] + kinds[(severe, False)][0],
                            kinds[(severe, True)][1], kinds[(severe, False)][1]))
        return tuple(rows)

    def adjusted(self) -> Table:
        """Doing, worked out from seeing: compare like with like, then put the
        mild and the severe back together in the mix the whole hospital has.
        It needs the diagram (the illness is what to compare within) and it
        needs the illness written into the records."""
        rows = self.with_illness()
        return Table(self.records().took, sum(row.share * row.with_drug for row in rows),
                     sum(row.share * row.without for row in rows))

    def truth(self) -> str:
        """What the drug does in this hospital, in words."""
        return in_words(self.experiment().difference)


def in_words(difference: float) -> str:
    if abs(difference) < SMALL:
        return NOTHING
    return HELPS if difference > 0 else HARMS


def with_habit(hospital: Hospital, lean: float) -> Hospital:
    """The same hospital with other doctors. `lean` runs from -100 to 100.
    At 0 the doctors give the drug to half of everybody. Above 0 they lean
    towards the severe cases, and at 100 only severe cases get it. Below 0
    they lean towards the mild ones."""
    if not -100 <= lean <= 100:
        raise ValueError("The dial runs from -100 to 100.")
    to_severe = 0.5 + 0.5 * lean / 100
    return replace(hospital, gives=(1.0 - to_severe, to_severe))


# Two hospitals with the same records. In the North the doctors give the drug to half of everybody
# and the drug harms. In the South they give it mostly to the severe cases and the drug helps.
NORTH = Hospital("the North hospital", 0.5, (0.5, 0.5), ((0.88, 0.68), (0.52, 0.32)))
SOUTH = Hospital("the South hospital", 0.5, (0.2, 0.8), ((0.80, 0.90), (0.30, 0.40)))

# The game: five hospitals, each with its own doctors and its own drug.
MYSTERY = (
    Hospital("hospital 1", 0.5, (0.2, 0.8), ((0.85, 1.00), (0.35, 0.50))),      # helps, looks harmful
    Hospital("hospital 2", 0.5, (0.75, 0.25), ((0.80, 0.80), (0.40, 0.40))),    # does nothing, looks good
    Hospital("hospital 3", 0.5, (0.5, 0.5), ((0.85, 0.70), (0.45, 0.30))),      # harms, and the records say so
    Hospital("hospital 4", 0.5, (0.8, 0.2), ((0.90, 0.80), (0.40, 0.30))),      # harms, looks good
    Hospital("hospital 5", 0.5, (0.3, 0.7), ((0.75, 0.95), (0.25, 0.45))),      # helps, looks like nothing
)


def mystery(number: int) -> Hospital:
    if not 1 <= number <= len(MYSTERY):
        raise ValueError(f"There are hospitals 1 to {len(MYSTERY)}.")
    return MYSTERY[number - 1]


def read_out(table: Table) -> str:
    """A table in one line."""
    return (f"recovered with the drug: {table.with_drug:.0%}     without: {table.without:.0%}     "
            f"difference: {100 * table.difference:+.0f} points")


def verdict(number: int, guess: str) -> str:
    """How a guess about a mystery hospital went, once the experiment is run."""
    if guess not in ANSWERS:
        raise ValueError(f"You can guess: {', '.join(ANSWERS)}.")
    truth = mystery(number).truth()
    return f"You said {guess}. " + ("You were right." if guess == truth else f"The experiment says {truth}.")


# --- the causal diagram of a hospital ---------------------------------------------------------

ILLNESS, DRUG, RECOVERY, COIN = "how ill she is", "the drug", "she recovers", "a coin"


def arrows(hospital: Hospital, by_coin: bool = False) -> tuple[tuple[str, str], ...]:
    """What acts on what in this hospital, read off its shares. An arrow from
    A to B says: change A and B changes with it. With `by_coin`, the coin
    decides who gets the drug, and the illness no longer does."""
    drawn = []
    if any(abs(hospital.recovers[0][drug] - hospital.recovers[1][drug]) >= SMALL for drug in (0, 1)):
        drawn.append((ILLNESS, RECOVERY))
    if by_coin:
        drawn.append((COIN, DRUG))
    elif abs(hospital.gives[0] - hospital.gives[1]) >= SMALL:
        drawn.append((ILLNESS, DRUG))
    if any(abs(hospital.recovers[severe][1] - hospital.recovers[severe][0]) >= SMALL for severe in (0, 1)):
        drawn.append((DRUG, RECOVERY))
    return tuple(drawn)


# --- imagining: what would have happened to this one patient? --------------------------------

@dataclass(frozen=True)
class Fates:
    """The four kinds of patient there can be, as shares of everybody. Each
    kind is a pair of futures: what happens to her with the drug, and what
    happens without it. Nobody ever sees both futures of one patient."""
    either_way: float            # recovers with the drug and without it
    saved: float                 # recovers only with the drug
    harmed: float                # recovers only without the drug
    neither: float               # does not recover, drug or no drug

    def experiment(self) -> Table:
        """What a coin would show on these patients."""
        return Table(0.5, self.either_way + self.saved, self.either_way + self.harmed)

    def she_would_have_recovered(self) -> float:
        """She got the drug and did not recover. The chance that she would
        have recovered without it."""
        return self.harmed / (self.harmed + self.neither)

    def it_was_the_drug(self) -> float:
        """He got the drug and recovered. The chance that he would not have
        recovered without it."""
        return self.saved / (self.saved + self.either_way)


def most_harmed(table: Table) -> float:
    """The largest share of patients the drug can harm and still show this experiment."""
    return min(table.without, 1.0 - table.with_drug)


def fates(harmed: float, table: Table | None = None) -> Fates:
    """A world in which the drug harms this share of all patients and an
    experiment still comes out as `table` (the South's experiment if none is
    given). Many such worlds exist; `harmed` picks one."""
    table = table or SOUTH.experiment()
    if table.difference < 0:
        raise ValueError("This is written for a drug that helps on the whole.")
    if not 0.0 <= harmed <= most_harmed(table) + 1e-9:
        raise ValueError(f"With this experiment the drug can harm between 0% and {most_harmed(table):.0%} of the patients.")
    return Fates(table.without - harmed, table.difference + harmed, harmed, 1.0 - table.with_drug - harmed)
