import math

from hypothesis import given, strategies as st

from ringing import (
    Row,
    nth_row_of_extent,
    position_in_extent,
    sign_of_nth_row_of_extent,
)
from tests.property.strategies import stages, stages_and_rows, working_bell_counts


@st.composite
def simple_extent_indices(draw: st.DrawFn) -> tuple[int, int]:
    working_bells = draw(stages)
    index = draw(st.integers(0, math.factorial(working_bells) - 1))
    return working_bells, index


@given(simple_extent_indices())
def test_simple_extent_indices(indices: tuple[int, int]) -> None:
    working_bells, index = indices
    row = nth_row_of_extent(index, working_bells)
    assert position_in_extent(row, working_bells) == index


@st.composite
def complex_extent_indices(draw: st.DrawFn) -> tuple[int, int, int, int]:
    working_bells, hunt_bells, total_bells = draw(working_bell_counts())
    index = draw(st.integers(0, math.factorial(working_bells) - 1))
    return working_bells, hunt_bells, total_bells, index


@given(complex_extent_indices())
def test_complex_extent_indices(indices: tuple[int, int, int, int]) -> None:
    working_bells, hunt_bells, total_bells, index = indices
    row = nth_row_of_extent(index, working_bells, hunt_bells, total_bells)
    assert position_in_extent(row, working_bells, hunt_bells, total_bells) == index


@given(st.integers(0, 2**31 - 1))
def test_sign_of_nth_row_of_extent_bounds(n: int) -> None:
    assert sign_of_nth_row_of_extent(n) in (-1, 1)


@given(stages_and_rows())
def test_sign_of_nth_row_of_extent_values(stage_and_row: tuple[int, Row]) -> None:
    stage, row = stage_and_row
    index = position_in_extent(row, stage)
    assert sign_of_nth_row_of_extent(index) == row.sign()
