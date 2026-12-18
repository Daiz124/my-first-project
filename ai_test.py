from collections.abc import Iterable
from numbers import Real


def calculate_average(numbers: Iterable[Real]) -> float:
    """Вычисляет среднее арифметическое коллекции чисел.

    Args:
        numbers: итерируемая коллекция чисел (int/float, кроме bool).

    Returns:
        float: среднее арифметическое.

    Raises:
        ValueError: если коллекция пуста.
        TypeError: если элементы не являются числами.
    """
    numbers = list(numbers)  # материализуем: безопасно для генераторов

    if not numbers:
        raise ValueError("Коллекция не может быть пустой")

    for n in numbers:
        if isinstance(n, bool) or not isinstance(n, Real):
            raise TypeError(f"Элемент {n!r} не является числом")

    return sum(numbers) / len(numbers)
