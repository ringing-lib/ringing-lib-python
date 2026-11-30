from hypothesis import given

from ringing import Bell
from tests.property.strategies import bell_numbers, bell_symbols


@given(bell_symbols)
def test_character_conversion(bell_symbol: str) -> None:
    assert Bell.is_symbol(bell_symbol)
    assert str(Bell(bell_symbol)) == bell_symbol


@given(bell_numbers, bell_numbers)
def test_comparisons(b1: int, b2: int) -> None:
    assert (b1 == b2) == (Bell(b1) == Bell(b2))
    assert (b1 != b2) == (Bell(b1) != Bell(b2))
    assert (b1 < b2) == (Bell(b1) < Bell(b2))
    assert (b1 <= b2) == (Bell(b1) <= Bell(b2))
    assert (b1 > b2) == (Bell(b1) > Bell(b2))
    assert (b1 >= b2) == (Bell(b1) >= Bell(b2))
