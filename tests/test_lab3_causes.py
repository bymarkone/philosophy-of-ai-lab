import pytest

from seminarlab.lab3 import causes
from seminarlab.lab3.causes import NORTH, SOUTH


def test_two_hospitals_keep_the_same_records():
    north, south = NORTH.records(), SOUTH.records()
    for a, b in ((north.took, south.took), (north.with_drug, south.with_drug), (north.without, south.without)):
        assert a == pytest.approx(b)
    assert north.with_drug == pytest.approx(0.50) and north.without == pytest.approx(0.70)


def test_an_experiment_tells_them_apart():
    assert NORTH.experiment().difference == pytest.approx(-0.20)
    assert SOUTH.experiment().difference == pytest.approx(+0.10)
    assert NORTH.truth() == causes.HARMS and SOUTH.truth() == causes.HELPS


def test_where_a_coin_already_gives_the_drug_the_records_are_right():
    assert NORTH.records().difference == pytest.approx(NORTH.experiment().difference)
    level = causes.with_habit(SOUTH, 0)
    assert level.records().difference == pytest.approx(SOUTH.experiment().difference)


def test_the_dial_moves_the_records_and_never_the_drug():
    seen = [causes.with_habit(SOUTH, lean).records().difference for lean in (-60, 0, 20, 60)]
    assert seen == pytest.approx([0.40, 0.10, 0.00, -0.20])
    for lean in (-60, 0, 20, 60):
        assert causes.with_habit(SOUTH, lean).experiment().difference == pytest.approx(0.10)
    with pytest.raises(ValueError):
        causes.with_habit(SOUTH, 101)
    assert causes.with_habit(SOUTH, 100).records().difference == pytest.approx(-0.40)   # only the severe get it


def test_the_groups_of_a_hospital_add_up_to_everybody():
    for hospital in (NORTH, SOUTH) + causes.MYSTERY:
        for by_coin in (False, True):
            assert sum(share for share, _ in hospital.groups(by_coin).values()) == pytest.approx(1.0)


def test_the_game_has_every_kind_of_surprise():
    told = [(causes.in_words(h.records().difference), h.truth()) for h in causes.MYSTERY]
    assert told == [(causes.HARMS, causes.HELPS), (causes.HELPS, causes.NOTHING), (causes.HARMS, causes.HARMS),
                    (causes.HELPS, causes.HARMS), (causes.NOTHING, causes.HELPS)]
    assert "You were right" in causes.verdict(1, causes.HELPS)
    assert causes.HELPS in causes.verdict(1, causes.HARMS)
    with pytest.raises(ValueError):
        causes.mystery(6)
    with pytest.raises(ValueError):
        causes.verdict(1, "it depends")


def test_a_hospital_refuses_shares_that_make_no_sense():
    with pytest.raises(ValueError):
        causes.Hospital("nowhere", 1.5, (0.5, 0.5), ((0.5, 0.5), (0.5, 0.5)))


def test_the_two_hospitals_differ_by_one_arrow_and_the_coin_cuts_it():
    from seminarlab.lab3.causes import COIN, DRUG, ILLNESS, RECOVERY

    assert set(causes.arrows(NORTH)) == {(ILLNESS, RECOVERY), (DRUG, RECOVERY)}
    assert set(causes.arrows(SOUTH)) == {(ILLNESS, RECOVERY), (ILLNESS, DRUG), (DRUG, RECOVERY)}
    for hospital in (NORTH, SOUTH):
        assert set(causes.arrows(hospital, by_coin=True)) == {(ILLNESS, RECOVERY), (COIN, DRUG), (DRUG, RECOVERY)}
    assert (DRUG, RECOVERY) not in causes.arrows(causes.mystery(2))     # a drug that does nothing has no arrow
