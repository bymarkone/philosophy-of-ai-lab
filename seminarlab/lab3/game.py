"""Two games with a text. In the first you and the machine both guess the
next letter, as in Shannon's own experiments. In the second, letters are
taken out of a sentence and you try to read it anyway."""

from __future__ import annotations

import random
from collections.abc import Callable
from dataclasses import dataclass

from seminarlab.lab3.ngrams import Machine, plain

SENTENCES = (
    "the weather was fine and so they went for a long walk in the garden",
    "she opened the door very slowly and looked into the dark room",
    "there was nothing left to eat in the house except a piece of bread",
    "he said that he would come back in the morning with the money",
    "philosophers have argued about the meaning of words for centuries",
)
GAP = "·"


@dataclass(frozen=True)
class Score:
    you: int
    machine: int
    rounds: int


def sentence(number: int) -> str:
    if not 1 <= number <= len(SENTENCES):
        raise ValueError(f"there are {len(SENTENCES)} sentences, numbered from 1")
    return SENTENCES[number - 1]


def _name(letter: str) -> str:
    return "space" if letter == " " else letter


def play(machine: Machine, text: str, rounds: int = 20, shown: int = 8,
         ask: Callable[[str], str] | None = None, say: Callable[[str], None] = print) -> Score | None:
    """Guess the next letter, `rounds` times. The first `shown` letters are
    given. Type one letter and press Enter; for a space, just press Enter."""
    letters = plain(text)
    rounds = min(rounds, len(letters) - shown)
    if rounds < 1:
        raise ValueError("the sentence is too short for a game")
    ask = ask or input
    you = machine_hits = 0
    for turn in range(rounds):
        so_far, truth = letters[:shown + turn], letters[shown + turn]
        try:
            answer = ask(f'{turn + 1:>2}/{rounds}   "{so_far}_"   your guess: ')
        except (EOFError, RuntimeError):          # no keyboard: the notebook is being run by a script
            say("This game needs you at the keyboard. Run the cell on Colab and type your guesses.")
            return None
        mine = (answer.lower() or " ")[0]
        its = machine.guess(tuple(so_far))
        you += mine == truth
        machine_hits += its == truth
        say(f'        it was "{_name(truth)}".   you: "{_name(mine)}" {"yes" if mine == truth else "no "}   '
            f'machine: "{_name(its)}" {"yes" if its == truth else "no "}      you {you}, machine {machine_hits}')
    say("")
    say(f'The sentence: "{letters[:shown + rounds]}"')
    say(f"You got {you} of {rounds}. The machine, looking back {machine.look_back} letters, got {machine_hits}.")
    return Score(you, machine_hits, rounds)


def machine_alone(machine: Machine, text: str, shown: int = 8) -> tuple[int, int]:
    """How many letters of the text the machine guesses right by itself, and out of how many."""
    letters = plain(text)
    hits = sum(machine.guess(tuple(letters[:i])) == letters[i] for i in range(shown, len(letters)))
    return hits, len(letters) - shown


def with_gaps(text: str, share: float, seed: int = 0) -> str:
    """The text with this share of its letters taken out. Spaces stay."""
    if not 0 <= share <= 1:
        raise ValueError("share is between 0 and 1")
    letters = plain(text)
    places = [i for i, c in enumerate(letters) if c != " "]
    gone = set(random.Random(seed).sample(places, round(share * len(places))))
    return "".join(GAP if i in gone else c for i, c in enumerate(letters))


def without_vowels(text: str) -> str:
    """The text with every vowel taken out and nothing put in its place."""
    return "".join(c for c in plain(text) if c not in "aeiouäöü")
