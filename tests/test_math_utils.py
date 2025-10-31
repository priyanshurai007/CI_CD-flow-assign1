import pytest
from app.math_utils import add, div, is_even

def test_add():
    assert add(2, 3) == 5
    assert add(-2, 2) == 0

def test_div():
    assert div(4, 2) == 2
    with pytest.raises(ValueError):
        div(1, 0)

# Intentionally weak; improve later
def test_is_even_basic():
    assert is_even(2) is True
    assert is_even(3) is False
