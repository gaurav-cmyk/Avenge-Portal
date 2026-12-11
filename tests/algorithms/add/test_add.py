import pytest
from algorithms.implementations.add import add

def test_add_positive():
    assert add(2, 3) == 5

def test_add_negative():
    assert add(-1, -1) == -2

def test_add_invalid_types():
    with pytest.raises(TypeError):
        add("1", 2)
