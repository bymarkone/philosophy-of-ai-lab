"""A book as data: its letters, its words, and what follows what."""

from __future__ import annotations

import re
from collections import Counter
from functools import lru_cache
from pathlib import Path

TEXTS = Path(__file__).parent / "texts"
ALPHABET = "abcdefghijklmnopqrstuvwxyz"


@lru_cache(maxsize=None)
def alice() -> str:
    """Alice's Adventures in Wonderland, the whole book. The first line of the
    file says where the text comes from and is left out."""
    return (TEXTS / "alice.txt").read_text(encoding="utf-8").split("\n", 1)[1].strip()


def letters(text: str) -> Counter[str]:
    """How often each letter a to z occurs, capitals counted as small letters."""
    return Counter(c for c in text.lower() if c in ALPHABET)


def words(text: str) -> list[str]:
    """The words in order, in small letters. An apostrophe inside a word stays: don't."""
    plain = text.lower().replace("’", "'")
    return [w.strip("'") for w in re.findall(r"[a-z']+", plain) if w.strip("'")]


def word_lengths(text: str) -> Counter[int]:
    """How many words have 1 letter, 2 letters, 3 letters, ..."""
    return Counter(len(w.replace("'", "")) for w in words(text))


def word_counts(text: str) -> Counter[str]:
    """How often each word is used."""
    return Counter(words(text))


def after(text: str, word: str) -> Counter[str]:
    """Every word that comes right after `word` in the text, with how often."""
    seq = words(text)
    target = word.lower().strip()
    return Counter(b for a, b in zip(seq, seq[1:]) if a == target)
