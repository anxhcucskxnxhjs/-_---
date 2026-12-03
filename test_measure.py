import pytest
from variant_12 import (calculate_area, calculate_bmi,
                        InvalidMeasurementError)

@pytest.mark.parametrize("w,h", [(0, 1.8), (-1, 1), (72, 0),
                                  (72, -1)])
def test_bad_bmi(w, h):
    """Неположительное измерение отклоняется."""
    assert calculate_bmi(w, h) is None

def test_valid():
    """Проверяет числовой результат и нулевую границу."""
    assert calculate_bmi(72, 1.8) == pytest.approx(22.222222)
    assert calculate_area(3, 4) == 12
    assert calculate_area(0, 4) == 0

@pytest.mark.parametrize("a,b", [(-1, 4), (3, -1)])
def test_negative_area(a, b):
    """Отрицательная сторона вызывает исключение."""
    with pytest.raises(InvalidMeasurementError):
        calculate_area(a, b)
