"""A machine that writes by looking back. It reads a text once and notes, for
every short run of letters (or words), what came next and how often. To write,
it looks at the last few pieces it wrote and draws the next one from its notes.
This is Shannon's series of approximations to English, from 1948."""

from __future__ import annotations

import math
import random
import textwrap
import unicodedata
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache

LETTERS, WORDS = "letters", "words"


GERMAN = "äöüß"


def plain(text: str) -> str:
    """Small letters and single spaces, nothing else. Shannon's 27 symbols for
    English; a German text keeps its umlauts and ß. Other accents are dropped (é becomes e)."""
    kept = []
    for c in text.lower():
        if not c.isalpha():
            kept.append(" ")
        elif c in GERMAN or c.isascii():
            kept.append(c)
        else:
            base = unicodedata.normalize("NFKD", c)[0]
            kept.append(base if base.isascii() and base.isalpha() else " ")
    return " ".join("".join(kept).split())


def plain_prefix(text: str) -> str:
    """Like `plain`, but keeps one trailing space when `text` ends with a space,
    so asking what comes after 'the ' looks for what starts a word after 'the'."""
    cleaned = plain(text)
    if text.endswith(" "):
        return (cleaned + " ") if cleaned else " "
    return cleaned


def pieces_of(text: str, unit: str = LETTERS) -> tuple[str, ...]:
    """The text as a row of pieces: its letters (with spaces), or its words."""
    if unit not in (LETTERS, WORDS):
        raise ValueError('unit is "letters" or "words"')
    clean = plain(text)
    return tuple(clean) if unit == LETTERS else tuple(clean.split())


@dataclass(frozen=True)
class Machine:
    pieces: tuple[str, ...]                                   # the text it read
    look_back: int                                            # how many pieces back it may look
    unit: str
    notes: tuple[dict[tuple[str, ...], Counter[str]], ...]    # notes[k]: after these k pieces, what came next

    @property
    def symbols(self) -> int:
        """How many different pieces there are: 27 for English letters."""
        return len(self.notes[0][()])

    def join(self, pieces: tuple[str, ...] | list[str]) -> str:
        return ("" if self.unit == LETTERS else " ").join(pieces)

    def split(self, text: str) -> tuple[str, ...]:
        return pieces_of(text, self.unit)

    def what_follows(self, written: tuple[str, ...] | list[str]) -> tuple[tuple[str, ...], Counter[str]]:
        """The last pieces written that the machine has seen before (as many
        as it may look back), and its notes on what came after them."""
        for k in range(min(self.look_back, len(written)), -1, -1):
            seen = tuple(written[len(written) - k:])
            if seen in self.notes[k]:
                return seen, self.notes[k][seen]
        raise AssertionError("the empty run is always in the notes")

    def guess(self, written: tuple[str, ...] | list[str]) -> str:
        """The piece the machine thinks is most likely to come next."""
        return self.what_follows(written)[1].most_common(1)[0][0]

    def write(self, length: int, seed: int = 0, start: str | None = None) -> str:
        """Write this many pieces. It starts the way the text starts, unless told otherwise."""
        rng = random.Random(seed)
        out = list(self.split(start) if start is not None else self.pieces[:self.look_back])
        while len(out) < length:
            follow = self.what_follows(out)[1]
            out.append(rng.choices(list(follow), weights=list(follow.values()))[0])
        return self.join(out)

    def chance(self, written: tuple[str, ...], piece: str) -> float:
        """How likely the machine thinks `piece` is next. Never quite zero:
        what it has not seen after a long run, it judges from a shorter one."""
        chance = 1.0 / self.symbols
        for k in range(0, min(self.look_back, len(written)) + 1):
            follow = self.notes[k].get(tuple(written[len(written) - k:]))
            if follow is None:
                break
            total, kinds = sum(follow.values()), len(follow)
            chance = (follow.get(piece, 0) + kinds * chance) / (total + kinds)
        return chance

    def questions(self, text: str) -> float:
        """How surprised the machine is by a text, per piece, counted in
        yes/no questions: the number it would need on average to find the next piece."""
        seq = self.split(text)
        if not seq:
            raise ValueError("there is nothing to read")
        return sum(-math.log2(self.chance(seq[max(0, i - self.look_back):i], piece))
                   for i, piece in enumerate(seq)) / len(seq)


@lru_cache(maxsize=24)
def read(text: str, look_back: int, unit: str = LETTERS) -> Machine:
    """Let a machine read the text and take its notes."""
    if look_back < 0:
        raise ValueError("look_back cannot be less than zero")
    seq = pieces_of(text, unit)
    if len(seq) <= look_back:
        raise ValueError("the text is shorter than the machine's memory")
    notes: list[dict[tuple[str, ...], Counter[str]]] = []
    for k in range(look_back + 1):
        table: dict[tuple[str, ...], Counter[str]] = {}
        for i in range(k, len(seq)):
            table.setdefault(seq[i - k:i], Counter())[seq[i]] += 1
        notes.append(table)
    return Machine(seq, look_back, unit, tuple(notes))


def copied(written: str, source: str, run: int = 20) -> float:
    """The share of what was written that is copied from the source: of all
    runs of `run` characters in the writing, how many stand in the source word for word."""
    written, source = plain(written), plain(source)
    if len(written) < run:
        raise ValueError(f"need at least {run} characters to look for copies")
    runs = [written[i:i + run] for i in range(len(written) - run + 1)]
    return sum(r in source for r in runs) / len(runs)


def questions_curve(text: str, deepest: int = 8, unseen_share: float = 0.1) -> tuple[list[float], list[float]]:
    """Let machines with look-back 0, 1, ... read the front of a text. Then
    measure their surprise twice: on a stretch they read, and on the end of the
    text, which they did not. Returns the two rows of numbers."""
    clean = plain(text)
    cut = int(len(clean) * (1 - unseen_share))
    front, unseen = clean[:cut], clean[cut:]
    already_read = front[:len(unseen)]
    machines = [read(front, k) for k in range(deepest + 1)]
    return [m.questions(already_read) for m in machines], [m.questions(unseen) for m in machines]


def wrap(text: str, width: int = 92) -> str:
    """The text broken into lines, so that it can be printed and read."""
    return textwrap.fill(text, width)


# Shannon's own samples from section 3 of the 1948 paper, by unit and by how
# far back the process looks. He made the later ones by hand, with a book.
SHANNON_1948 = {
    (LETTERS, 0): "OCRO HLI RGWR NMIELWIS EU LL NBNESEBYA TH EEI ALHENHTTPA OOBTTVA NAH BRL.",
    (LETTERS, 1): "ON IE ANTSOUTINYS ARE T INCTORE ST BE S DEAMY ACHIN D ILONASIVE TUCOOWE AT "
                  "TEASONARE FUSO TIZIN ANDY TOBE SEACE CTISBE.",
    (LETTERS, 2): "IN NO IST LAT WHEY CRATICT FROURE BIRS GROCID PONDENOME OF DEMONSTURES OF THE "
                  "REPTAGIN IS REGOACTIONA OF CRE.",
    (WORDS, 0): "REPRESENTING AND SPEEDILY IS AN GOOD APT OR COME CAN DIFFERENT NATURAL HERE HE THE A IN "
                "CAME THE TO OF TO EXPERT GRAY COME TO FURNISHES THE LINE MESSAGE HAD BE THESE.",
    (WORDS, 1): "THE HEAD AND IN FRONTAL ATTACK ON AN ENGLISH WRITER THAT THE CHARACTER OF THIS POINT IS "
                "THEREFORE ANOTHER METHOD FOR THE LETTERS THAT THE TIME OF WHO EVER TOLD THE PROBLEM FOR AN UNEXPECTED.",
}
NO_BOOK_AT_ALL = "XFOML RXKHRJFFJUJ ZLPWCFWKCYJ FFJEYVKCQSGHYD QPAAMKBZAACIBZLHJQD."


def shannon_wrote(unit: str, look_back: int) -> str | None:
    """Shannon's 1948 sample for this unit and look-back, if he made one."""
    return SHANNON_1948.get((unit, look_back))
