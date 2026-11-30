import pytest

from ringing import (
    Row,
    nth_row_of_extent,
    position_in_extent,
    sign_of_nth_row_of_extent,
)


POSITION_IN_EXTENT_TESTS: tuple[tuple[str, int, int, int | None, int], ...] = (
    # row, working_bells, hunt_bells, total_bells, index
    ('1234', 4, 0, 4, 0),
    ('1234', 3, 1, 4, 0),
    ('1234', 2, 2, 4, 0),
    ('1234', 1, 3, 4, 0),
    ('1234', 4, 0, None, 0),
    ('1234', 3, 1, None, 0),
    ('1234', 2, 2, None, 0),
    ('1234', 1, 3, None, 0),
    ('4321', 4, 0, 4, 23),
    ('4321', 4, 0, None, 23),
    ('1432', 3, 1, 4, 5),  # one hunt bell
    ('1432', 3, 1, None, 5),
    ('1243', 2, 2, 4, 1),  # two hunt bells
    ('1243', 2, 2, None, 1),
    ('3214', 3, 0, 4, 5),  # one fixed bell
    ('2134', 2, 0, 4, 1),  # two fixed bells
)


@pytest.mark.parametrize(
    'row, working_bells, hunt_bells, total_bells, index',
    POSITION_IN_EXTENT_TESTS,
)
def test_position_in_extent(
    row: str,
    working_bells: int,
    hunt_bells: int,
    total_bells: int | None,
    index: int,
) -> None:
    assert position_in_extent(row, working_bells, hunt_bells, total_bells) == index


@pytest.mark.parametrize(
    'row, working_bells, hunt_bells, total_bells, index',
    POSITION_IN_EXTENT_TESTS,
)
def test_nth_row_of_extent(
    row: str,
    working_bells: int,
    hunt_bells: int,
    total_bells: int | None,
    index: int,
) -> None:
    assert nth_row_of_extent(index, working_bells, hunt_bells, total_bells) == Row(row)


@pytest.mark.parametrize('n, expected', (
    (0, 1),
    (1, -1),
    (5, -1),
    (23, 1),
    (119, 1),
    (719, -1),
    (5039, -1),
))
def test_sign_of_nth_row_of_extent(n: int, expected: int) -> None:
    assert sign_of_nth_row_of_extent(n) == expected
