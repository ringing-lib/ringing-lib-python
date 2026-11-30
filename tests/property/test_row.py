import math

from hypothesis import given

from ringing import Bell, Row, position_in_extent
from tests.property.strategies import rows, stages, stages_and_rows, working_bell_counts


@given(rows())
def test_inverse(row: Row) -> None:
    assert row.inverse().inverse() == row


@given(stages_and_rows())
def test_bells(stage_and_row: tuple[int, Row]) -> None:
    bells, row = stage_and_row
    assert row.bells == bells


@given(rows(), rows())
def test_conjugate(row1: Row, row2: Row) -> None:
    assert row1.conjugate(row2) == ~row2 * row1 * row2


@given(stages)
def test_rounds(stage: int) -> None:
    rounds = Row.rounds(stage)
    assert len(rounds) == stage
    assert rounds.is_rounds()
    assert position_in_extent(rounds) == 0


@given(stages)
def test_named_rows(stage: int) -> None:
    assert len(Row.queens(stage)) == stage
    assert len(Row.kings(stage)) == stage
    assert len(Row.tittums(stage)) == stage
    assert len(Row.reverse_rounds(stage)) == stage

    assert position_in_extent(Row.reverse_rounds(stage)) == math.factorial(stage) - 1


@given(working_bell_counts())
def test_pblh(bell_counts: tuple[int, int, int]) -> None:
    _, hunt_bells, total_bells = bell_counts
    row = Row.pblh(total_bells, hunt_bells)
    assert row.is_pblh(hunt_bells) is not False


@given(stages_and_rows())
def test_cycles_contains_all_bells(stage_and_row: tuple[int, Row]) -> None:
    stage, row = stage_and_row
    cycle_bells = set(row.cycles()) - {','}
    rounds_bells = set(str(Row.rounds(stage)))
    assert cycle_bells == rounds_bells


@given(rows())
def test_cycles_matches_num_cycles(row: Row) -> None:
    cycles = row.cycles().split(',')
    assert len(cycles) == row.num_cycles()


@given(rows())
def test_order(row: Row) -> None:
    assert (row ** row.order()).is_rounds()


@given(stages_and_rows())
def test_can_find_all_bells(stage_and_row: tuple[int, Row]) -> None:
    stage, row = stage_and_row
    for b in range(stage):
        assert row[row.find(b)] == Bell(b)


@given(rows(), rows())
def test_are_conjugate(x: Row, r: Row) -> None:
    y = ~r * x * r
    assert Row.are_conjugate(x, y)


@given(rows(), rows())
def test_maths(r1: Row, r2: Row) -> None:
    r3 = r1 * r2
    assert r3 / r2 == r1
    assert r3 * ~r2 == r1
    assert ~r1 * r3 == r2


@given(rows())
def test_inverse_2(row: Row) -> None:
    assert ~~row == row
    assert (row * ~row).is_rounds()
    assert (~row * row).is_rounds()
