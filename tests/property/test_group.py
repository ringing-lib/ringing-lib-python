from hypothesis import given

from ringing import Group, Row
from tests.property.strategies import stages, working_bell_counts


@given(stages)
def test_trivial(stage: int) -> None:
    g = Group.trivial(stage)
    assert g.bells == stage
    assert len(g) == 1
    assert Row.rounds(stage) in g


@given(working_bell_counts())
def test_cyclic_c(bell_counts: tuple[int, int, int]) -> None:
    working_bells, hunt_bells, total_bells = bell_counts
    g = Group.cyclic_c(working_bells, hunt_bells, total_bells)
    assert g.bells == total_bells
    assert len(g) == working_bells if working_bells else 1
    assert Row.rounds(total_bells) in g


@given(working_bell_counts())
def test_cyclic_r(bell_counts: tuple[int, int, int]) -> None:
    working_bells, hunt_bells, _ = bell_counts
    total_bells = hunt_bells + working_bells
    g = Group.cyclic_r(working_bells, hunt_bells, total_bells)
    assert g.bells == total_bells
    assert len(g) == working_bells if working_bells else 1
    assert Row.rounds(total_bells) in g
    for row in g:
        assert row.is_pblh(hunt_bells) is not False
