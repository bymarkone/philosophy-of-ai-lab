import numpy as np
import pytest

from seminarlab.lab3 import limits, trust


def test_the_average_player_gains_while_the_player_in_the_middle_loses():
    one, two = limits.after(1), limits.after(2)
    assert one.average == pytest.approx(105.0) and two.average == pytest.approx(110.25)   # 5% up a round
    assert two.typical == pytest.approx(90.0)                                             # one win, one loss: 10% down
    assert two.behind == pytest.approx(0.75)
    long_run = limits.after(100)
    assert long_run.average > 10_000 and long_run.typical < 1.0 and long_run.behind > 0.85
    with pytest.raises(ValueError):
        limits.after(-1)


def test_players_who_play_agree_with_the_exact_count():
    money = limits.players(20_000, 20, seed=5)
    assert money.shape == (20_000, 21) and np.all(money[:, 0] == limits.STAKE)
    assert np.mean(money[:, -1] < limits.STAKE) == pytest.approx(limits.after(20).behind, abs=0.01)
    assert np.median(money[:, -1]) == pytest.approx(limits.after(20).typical)


def test_a_wood_that_has_not_moved_is_part_d_and_one_that_has_fools_every_machine():
    same = limits.later_mushrooms(0.0)
    assert np.array_equal(same.poisonous, trust.new_mushrooms().poisonous)
    before, after = limits.scores_later(0.0), limits.scores_later(4.0)
    assert all(after[name] < before[name] - 0.1 for name in trust.MACHINES)
    assert limits.winner(before) == trust.BENT and limits.winner(after) != trust.BENT    # the best machine is not the best any more
    odd = np.mean(limits.later_mushrooms(4.0).poisonous != limits.rule_after(limits.later_mushrooms(4.0).where, 4.0))
    assert odd == pytest.approx(trust.ODD_ONES, abs=0.02)                                # the new rule is as learnable as the old
    with pytest.raises(ValueError):
        limits.later_mushrooms(7.0)


def test_a_leaked_test_ends_up_picking_the_memoriser():
    clean, leaky = limits.scores_on_test(0), limits.scores_on_test(60)
    assert limits.winner(clean) == trust.BENT and limits.winner(leaky) == trust.BY_HEART
    assert leaky[trust.BY_HEART] - clean[trust.BY_HEART] > 0.1                           # its score climbs most
    assert leaky[trust.BENT] - clean[trust.BENT] < 0.05
    with pytest.raises(ValueError):
        limits.scores_on_test(61)
