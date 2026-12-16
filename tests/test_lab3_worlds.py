import numpy as np
import pytest

from seminarlab.lab3.humps import fit_humps
from seminarlab.lab3.worlds import COMMUTE, Hump, World, mystery, mystery_count


def test_asking_people_gives_the_shares_the_world_has():
    times = COMMUTE.ask(20_000, seed=1)
    assert abs(np.mean(times < 30) - 0.4) < 0.02          # 4 in 10 walk
    assert abs(COMMUTE.share_between(-100, 30) - 0.4) < 0.001


def test_almost_nobody_lives_between_the_two_humps():
    assert COMMUTE.share_between(25, 35) < 0.01
    assert COMMUTE.height(31) < 0.05 * COMMUTE.height(50)


def test_shares_are_scaled_to_one():
    world = World((Hump("a", 3, 0, 1), Hump("b", 1, 10, 1)))
    assert np.allclose(world.shares, [0.75, 0.25])
    assert abs(world.share_between(-50, 50) - 1) < 1e-9


def test_a_world_refuses_humps_that_make_no_sense():
    with pytest.raises(ValueError):
        World(())
    with pytest.raises(ValueError):
        World((Hump("a", 1, 0, 0),))


def test_one_hump_puts_its_peak_where_nobody_is():
    model = fit_humps(COMMUTE.ask(500, seed=2), humps=1)
    (hump,) = model.humps
    assert 28 < hump.centre < 40                          # the average commuter
    assert model.share_between(25, 35) > 0.15             # the model believes in them
    assert model.share_between(-100, 0) > 0.02            # and in people who arrive before they leave


def test_two_humps_find_the_walkers_and_the_train():
    model = fit_humps(COMMUTE.ask(500, seed=2), humps=2)
    walk, train = model.humps
    assert abs(walk.centre - 12) < 1.5 and abs(train.centre - 50) < 1.5
    assert abs(model.shares[0] - 0.4) < 0.06
    assert model.share_between(25, 35) < 0.02


def test_many_humps_on_few_people_chase_the_people():
    people = COMMUTE.ask(20, seed=3)
    model = fit_humps(people, humps=10)
    assert model.height(people).mean() > 2 * COMMUTE.height(people).mean()


def test_fit_needs_at_least_one_dot_per_hump():
    with pytest.raises(ValueError):
        fit_humps(np.array([1.0, 2.0]), humps=3)
    with pytest.raises(ValueError):
        fit_humps(np.array([1.0, 2.0]), humps=0)


def test_mystery_worlds_are_numbered_from_one():
    for number in range(1, mystery_count() + 1):
        line, world = mystery(number)
        assert line and len(world.ask(10, seed=0)) == 10
    with pytest.raises(ValueError):
        mystery(0)


def test_people_with_the_same_commute_stand_on_each_other():
    from seminarlab.lab3.cityplots import likely_group, stack

    column, order = stack(np.array([1.0, 11.0, 1.5, 1.9, 99.0]), edges=np.array([0.0, 10.0, 20.0]))
    assert list(column) == [0, 1, 0, 0, 1]                # the last one is off the map and joins the last column
    assert list(order) == [0, 0, 1, 2, 1]
    assert list(likely_group(COMMUTE, np.array([10.0, 55.0, 20.0]))) == [0, 1, 0]
