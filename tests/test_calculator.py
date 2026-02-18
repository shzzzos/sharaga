
import pytest
from calculator import calculate_simple_interest, calculate_compound_interest, calculate_tax

def test_calculate_simple_interest():
    # Правильные расчёты
    assert calculate_simple_interest(1000, 5, 2) == 100.0
    assert calculate_simple_interest(0, 5, 2) == 0.0

    # НУЛЕВЫЕ значения
    assert calculate_simple_interest(1000, 0, 2) == 0.0
    assert calculate_simple_interest(1000, 5, 0) == 0.0

    # Ошибки при отрицательных входных параметрах
    with pytest.raises(ValueError):
        calculate_simple_interest(-1000, 5, 2)
    with pytest.raises(ValueError):
        calculate_simple_interest(1000, -5, 2)
    with pytest.raises(ValueError):
        calculate_simple_interest(1000, 5, -2)

def test_calculate_compound_interest():
    # Правильные расчёты
    assert round(calculate_compound_interest(1000, 5, 2), 2) == 1104.08  # n=1
    assert round(calculate_compound_interest(1000, 5, 2, n=4), 2) == 1104.94

    # НУЛЕВЫЕ значения
    assert calculate_compound_interest(0, 5, 2) == 0.0
    assert calculate_compound_interest(1000, 0, 2) == 1000.0
    assert calculate_compound_interest(1000, 5, 0) == 1000.0

    # Ошибки при некорректных значениях
    with pytest.raises(ValueError):
        calculate_compound_interest(-1000, 5, 2)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, -5, 2)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, -2)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, n=0)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, n=1.5)
    

def test_calculate_tax():
    # Правильные расчёты
    assert calculate_tax(1000, 10) == 100.0
    assert calculate_tax(1000, 0) == 0.0

    # Ошибки при некорректном tax_rate
    with pytest.raises(ValueError):
        calculate_tax(1000, -1)
    with pytest.raises(ValueError):
        calculate_tax(1000, 101)
