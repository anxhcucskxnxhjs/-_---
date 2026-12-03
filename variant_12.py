class InvalidMeasurementError(ValueError):
    """Отрицательная длина или ширина."""

def calculate_bmi(weight, height):
    """Возвращает ИМТ в кг/м² либо None при ошибке проверки."""
    try:
        assert weight > 0, "Масса должна быть больше нуля"
        assert height > 0, "Рост должен быть больше нуля"
    except AssertionError as error:
        print("Ошибка:", error)
        return None
    return weight / height ** 2

def calculate_area(length, width):
    """Вычисляет площадь; допускает нулевую сторону."""
    if length < 0 or width < 0:
        raise InvalidMeasurementError("Сторона меньше нуля")
    return length * width

if __name__ == "__main__":
    for w, h in [(72, 1.8), (0, 1.8), (72, -1), (72, 0)]:
        print(w, h, "=>", calculate_bmi(w, h))
    for a, b in [(3, 4), (0, 4), (-1, 4), (3, -1)]:
        try:
            print(a, b, "=>", calculate_area(a, b))
        except InvalidMeasurementError as error:
            print(a, b, "=>", error)
