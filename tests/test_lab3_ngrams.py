import math

import pytest

from seminarlab.lab3 import texts
from seminarlab.lab3.game import play, sentence, with_gaps, without_vowels
from seminarlab.lab3.ngrams import LETTERS, WORDS, copied, plain, plain_prefix, questions_curve, read, shannon_wrote

TOY = "the cat sat on the mat and the cat ate the rat " * 20


def test_plain_keeps_letters_and_single_spaces():
    assert plain("‘Où est   ma chatte?’ said Alice—twice!") == "ou est ma chatte said alice twice"
    assert plain("Größe, Füße") == "größe füße"


def test_plain_prefix_keeps_a_trailing_space():
    assert plain_prefix("the ") == "the "
    assert plain_prefix("the   ") == "the "
    assert plain_prefix("the") == "the"
    assert plain_prefix(" ") == " "
    assert plain_prefix("") == ""


def test_the_book_has_shannons_27_symbols():
    assert len(set(plain(texts.alice()))) == 27


def test_machine_notes_what_follows_and_backs_off_when_it_has_not_seen_the_run():
    machine = read(TOY, 2)
    seen, follow = machine.what_follows(tuple("th"))
    assert seen == ("t", "h") and set(follow) == {"e"}
    seen, _ = machine.what_follows(tuple("xq"))            # never saw "xq", nor "q": falls back to nothing
    assert seen == ()
    assert machine.guess(tuple("th")) == "e"


def test_writing_is_repeatable_and_made_of_runs_from_the_text():
    machine = read(TOY, 3)
    written = machine.write(200, seed=4)
    assert written == machine.write(200, seed=4) and len(written) == 200
    assert all(written[i:i + 4] in plain(TOY) for i in range(len(written) - 4))


def test_chances_add_up_to_one_and_are_never_zero():
    machine = read(TOY, 3)
    symbols = machine.notes[0][()]
    for written in (tuple("the"), tuple("zzz"), ()):
        chances = [machine.chance(written, s) for s in symbols]
        assert abs(sum(chances) - 1) < 1e-9 and min(chances) > 0


def test_looking_back_makes_the_next_letter_less_surprising():
    blind, sighted = read(TOY, 0), read(TOY, 3)
    assert sighted.questions(TOY) < blind.questions(TOY) < math.log2(blind.symbols) + 0.01


def test_on_unseen_text_more_look_back_stops_helping():
    already_read, unseen = questions_curve(texts.alice(), deepest=8)
    assert all(a > b for a, b in zip(already_read, already_read[1:]))     # on read text it always helps
    best = unseen.index(min(unseen))
    assert 3 <= best <= 5 and unseen[8] > unseen[best] + 0.2              # on new text it turns and gets worse
    assert 3.9 < unseen[0] < 4.2 and unseen[best] < 2.1


def test_a_long_look_back_in_words_recites_the_book():
    book = texts.alice()
    assert copied(read(book, 1, WORDS).write(90, seed=1), book, run=40) < 0.1
    assert copied(read(book, 4, WORDS).write(90, seed=1), book, run=40) > 0.7


def test_shannons_samples_are_there_for_the_steps_he_made():
    assert shannon_wrote(LETTERS, 0).startswith("OCRO HLI") and shannon_wrote(WORDS, 1).startswith("THE HEAD AND")
    assert shannon_wrote(LETTERS, 5) is None


def test_the_game_counts_hits_for_both_players():
    answers = iter("h" + "e" * 4)
    said = []
    score = play(read(texts.alice(), 3), sentence(1), rounds=5, ask=lambda _: next(answers), say=said.append)
    assert (score.you, score.rounds) == (2, 5) and 0 <= score.machine <= 5       # "h" and "e" of "weather"
    assert "You got 2 of 5" in said[-1]


def test_the_game_says_so_when_nobody_is_at_the_keyboard():
    def nobody(_):
        raise EOFError

    said = []
    assert play(read(TOY, 1), sentence(1), ask=nobody, say=said.append) is None
    assert "keyboard" in said[0]


def test_taking_letters_out_keeps_spaces_and_length():
    text = sentence(2)
    gapped = with_gaps(text, 0.5, seed=1)
    assert len(gapped) == len(text) and gapped.count(" ") == text.count(" ")
    assert abs(gapped.count("·") - 0.5 * len(text.replace(" ", ""))) <= 1
    assert with_gaps(text, 0) == text
    assert without_vowels("the weather") == "th wthr"
    with pytest.raises(ValueError):
        with_gaps(text, 1.5)


def test_a_pasted_text_is_used_only_if_it_is_long_enough():
    book = "English: Alice in Wonderland"
    source, which = texts.choose(book, "too short")
    assert source == texts.alice() and "at least" in which
    long_text = "la " * 1000
    assert texts.choose(book, long_text)[0] == long_text.strip()
    assert texts.choose(book)[1] == book + "."
