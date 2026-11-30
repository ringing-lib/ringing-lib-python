import math

from hypothesis import strategies as st

from ringing import Bell, Row, nth_row_of_extent


bell_numbers = st.integers(0, Bell.MAX_BELLS)


bell_symbols = st.integers(0, 32).map(lambda b: str(Bell(b)))


@st.composite
def rows(draw: st.DrawFn, stage: int = 8) -> Row:
    index = draw(st.integers(0, math.factorial(stage) - 1))
    return nth_row_of_extent(index, stage)


# Some functions can only return values up to 2^32, so limit tests to 12 bells.
stages = st.integers(1, 12)


@st.composite
def stages_and_rows(draw: st.DrawFn) -> tuple[int, Row]:
    stage = draw(stages)
    row = draw(rows(stage))
    return stage, row


@st.composite
def working_bell_counts(draw: st.DrawFn) -> tuple[int, int, int]:
    total_bells = draw(stages)
    hunt_bells = draw(st.integers(0, total_bells))
    working_bells = draw(st.integers(0, total_bells - hunt_bells))
    return working_bells, hunt_bells, total_bells
