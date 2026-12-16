import numpy as np
import pytest

from seminarlab.lab3 import trust


def test_the_world_breaks_its_own_rule_about_one_time_in_eight():
    mushrooms = trust.pick(20_000, seed=3)
    broken = np.mean(mushrooms.poisonous != trust.rule_of_the_world(mushrooms.where))
    assert abs(broken - trust.ODD_ONES) < 0.01
    assert trust.best_possible() == pytest.approx(0.88)


def test_the_same_walk_gives_the_same_mushrooms():
    first, again = trust.pick(50, seed=7), trust.pick(50, seed=7)
    assert np.array_equal(first.where, again.where) and np.array_equal(first.poisonous, again.poisonous)
    with pytest.raises(ValueError):
        trust.pick(0)


def test_the_memoriser_is_perfect_on_what_it_saw_and_the_worst_on_new_ones():
    straight, bent, by_heart = trust.the_three()
    new = trust.new_mushrooms()
    assert by_heart.on_seen == 1.0
    assert straight.on_seen < bent.on_seen < by_heart.on_seen          # the order a score on seen mushrooms suggests
    assert by_heart.right(new) < straight.right(new) < bent.right(new)  # and the order on new ones
    assert bent.right(new) < trust.best_possible()


def test_with_a_coin_there_is_nothing_to_learn_and_the_memoriser_still_scores_full():
    new = trust.new_mushrooms(by_coin=True)
    for machine in trust.the_three(by_coin=True):
        assert abs(machine.right(new) - 0.5) < 0.05
    assert trust.the_three(by_coin=True)[2].on_seen == 1.0


def test_only_the_memoriser_keeps_its_gap_when_the_mushrooms_grow():
    scores = trust.as_mushrooms_grow((40, 640), walks=4)
    gap = {name: [seen - new for seen, new in pairs] for name, pairs in scores.items()}
    assert gap[trust.STRAIGHT][-1] < 0.03 and gap[trust.BENT][-1] < 0.03
    assert gap[trust.BY_HEART][-1] > 0.2


def test_a_straight_line_does_every_colouring_of_three_dots_but_not_of_four():
    assert trust.colourings_it_can_do(trust.dots(3)) == (8, 8)
    assert trust.colourings_it_can_do(trust.dots(4)) == (14, 16)
    assert trust.split(trust.dots(4), (0, 1, 1, 0)) is None             # Lab 2's XOR
    line = trust.split(trust.dots(4), (0, 0, 1, 1))
    assert [line.predict(dot) for dot in trust.dots(4)] == [0, 0, 1, 1]
    with pytest.raises(ValueError):
        trust.dots(5)


def test_a_bet_is_told_how_it_went():
    assert "best of the three" in trust.verdict(trust.BENT)
    assert trust.BENT in trust.verdict(trust.BY_HEART)
    with pytest.raises(ValueError):
        trust.verdict("the oracle")
    with pytest.raises(ValueError):
        trust.teach("the oracle", trust.pick(10))
