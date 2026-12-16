import numpy as np
import pytest

from seminarlab.lab3 import cultures, measures

RING = np.zeros((8, 8))
RING[2:6, 2:6] = 1
RING[3:5, 3:5] = 0
BAR = np.zeros((8, 8))
BAR[:, 3:5] = 1


def test_closed_in_counts_only_paper_that_ink_surrounds():
    assert measures.closed_in(RING) == 4
    assert measures.closed_in(BAR) == 0
    open_ring = RING.copy()
    open_ring[2, 3] = 0                      # break the ring: the paper inside is reachable again
    assert measures.closed_in(open_ring) == 0


def test_strokes_counts_separate_runs_of_ink():
    assert measures.strokes(np.array([0, 1, 1, 0, 0, 1, 0, 1])) == 3
    assert measures.strokes(np.array([1, 1, 1, 1])) == 1
    assert measures.strokes(np.zeros(8)) == 0


def test_chosen_drops_empty_choices_and_doubles():
    assert measures.chosen("ink in total", measures.NONE, "ink in total") == ("ink in total",)


def test_chosen_says_when_a_measurement_does_not_exist():
    with pytest.raises(ValueError, match="no measurement called"):
        measures.chosen("the mood of the writer")


def test_add_refuses_a_measurement_that_is_not_one_number():
    with pytest.raises(ValueError, match="one number"):
        measures.add("broken", lambda picture: picture)


def test_added_measurement_can_be_used_and_old_results_are_forgotten():
    try:
        measures.add("test only", lambda picture: picture[:4].sum())
        assert cultures.by_hand(("test only",)).on_new == pytest.approx(cultures.by_hand(("ink in the top half",)).on_new)
        measures.add("test only", lambda picture: 0.0)
        assert cultures.by_hand(("test only",)).on_new < 0.15      # a measurement that says nothing is a blind guess
    finally:
        measures.MEASURES.pop("test only", None)
        cultures.forget()


def test_split_keeps_new_pictures_apart():
    seen, new = cultures.split()
    assert len(seen) == cultures.LEARN_FROM and len(new) == 597
    assert not set(seen) & set(new)


def test_the_hole_tells_zero_from_one():
    rule = cultures.two_digit_rule("paper closed in by ink", 0, 1)
    assert (rule.low, rule.high) == (1, 0)
    assert rule.on_new > 0.97
    assert cultures.two_digit_rule("ink in total", 0, 1).on_new < 0.7


def test_two_digit_rule_needs_two_digits():
    with pytest.raises(ValueError):
        cultures.two_digit_rule("ink in total", 3, 3)


def test_more_measurements_read_more_digits():
    one = cultures.by_hand(("paper closed in by ink",)).on_new
    three = cultures.by_hand(("ink in the top half", "ink in the middle", "paper closed in by ink")).on_new
    assert cultures.CHANCE < one < three < 0.7


def test_best_sets_are_sorted_and_close_together():
    best = cultures.best_sets(2, keep=5)
    scores = [score for score, _ in best]
    assert scores == sorted(scores, reverse=True)
    assert scores[0] - scores[-1] < 0.1                              # Rashomon: several stories, about one score


def test_network_reads_digits_and_describes_them_with_its_hidden_units():
    fit = cultures.by_network(8)
    pictures, labels = cultures.new_pictures()
    assert fit.on_new > 0.9
    assert np.mean(fit.say(pictures) == labels) == pytest.approx(fit.on_new)
    described = fit.describe(pictures[:5])
    assert described.shape == (5, 8) and described.min() >= 0 and described.max() <= 1


def test_another_start_gives_other_weights_and_about_the_same_score():
    first, second = cultures.by_network(8, 1), cultures.by_network(8, 2)
    assert not np.allclose(first.net.W1, second.net.W1, atol=0.1)
    assert abs(first.on_new - second.on_new) < 0.04


def test_pixel_table_counts_what_follows_what():
    from seminarlab.lab3 import pixelchain

    pictures = np.array([[0, 0, 1], [0, 1, 1], [0, 1, 0], [1, 1, 0]], bool)
    pictures = np.hstack([pictures, np.zeros((4, 61), bool)])
    assert pixelchain.count(pictures, 1, ()) == (1, 4)
    assert pixelchain.count(pictures, 2, (False,)) == (2, 3)
    assert pixelchain.count(pictures, 3, (True, True)) == (0, 1)
    assert pixelchain.count(pictures, 3, (True, False)) == (0, 0)       # never seen: nothing to count
    assert pixelchain.situations_seen(pictures, 3) == 3


def test_full_table_needs_one_number_per_pixel_and_situation():
    from seminarlab.lab3 import pixelchain

    assert pixelchain.numbers_needed(pixels=3) == 1 + 2 + 4
    assert pixelchain.numbers_needed() == 2 ** 64 - 1
    assert sum(pixelchain.situations(k) for k in range(1, 65)) == pixelchain.numbers_needed()


def test_full_chain_only_hands_back_pictures_it_was_given():
    from seminarlab.lab3 import pixelchain

    assert all(pixelchain.make_up(3, 63, seed)[1] for seed in range(5))
    assert not any(pixelchain.make_up(3, 0, seed)[1] for seed in range(5))


def test_small_pictures_fill_a_table_we_can_see_whole():
    from seminarlab.lab3 import pixelchain

    every = pixelchain.every_small_picture()
    assert every.shape == (512, 3, 3)
    assert len({picture.tobytes() for picture in every}) == 512         # each possible picture once
    assert not every[0].any() and every[511].all()
    assert every[1].tolist() == [[False] * 3, [False] * 3, [False, False, True]]   # read like a page: X9 is last

    table = pixelchain.whole_table(3)
    assert table.shape == (512,)
    assert table.sum() == len(pixelchain.black_and_white(3))            # every picture lands on one line
    assert 0 < np.count_nonzero(table) < 100                            # and most lines stay empty
    assert pixelchain.numbers_needed(pixels=9) == 511


def test_shrinking_keeps_the_middle_of_the_picture():
    from seminarlab.lab3 import pixelchain

    picture = np.zeros((1, 8, 8))
    picture[0, 1:3, 1:3] = 1.0                  # ink in the top left block of the middle
    picture[0, 0, :] = 1.0                      # ink on the edge is cut away
    assert pixelchain.shrink(picture)[0].tolist() == [[True, False, False], [False] * 3, [False] * 3]


def test_one_line_of_the_chain_is_counted_from_the_pictures_that_agree():
    from seminarlab.lab3 import pixelchain

    line = pixelchain.line_for(3, pixel=1, which=1)
    assert (line.black, line.seen) == pixelchain.count(pixelchain.black_and_white(3), 1, ())
    late = pixelchain.line_for(3, pixel=64, which=1)
    assert late.seen >= 1                       # the picture we look at always agrees with itself
    assert late.black <= late.seen
    assert late.picture.shape == (8, 8)
    with pytest.raises(ValueError):
        pixelchain.line_for(3, pixel=65, which=1)
    with pytest.raises(ValueError):
        pixelchain.line_for(3, pixel=1, which=0)


def test_numbers_for_other_pictures_are_counted_not_guessed():
    from seminarlab.lab3 import pixelchain

    assert pixelchain.digits_in(999) == 3 and pixelchain.digits_in(1000) == 4
    assert pixelchain.digits_in(10 ** 4999) == 5000                     # too long for Python to write out
    assert pixelchain.in_words(511) == "511"
    assert pixelchain.in_words(2 ** 64 - 1) == "18,446,744,073,709,551,615"
    assert pixelchain.in_words(pixelchain.numbers_needed(9, pixelchain.FULL_COLOUR)) == "a number with 66 digits"
    rows = pixelchain.numbers_for_other_pictures()
    assert len(rows) == len(pixelchain.OTHER_PICTURES) + 1              # a heading, then one row each
    assert "511" in rows[1] and "29,593 digits" in rows[-1]
