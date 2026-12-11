def calculate_average(numbers):
    """
    Вычисляет среднее арифметическое списка чисел.
    
    Args:
        numbers: список (или любая итерируемая коллекция) чисел
    
    Returns:
        float: среднее арифметическое
    
    Raises:
        ValueError: если список пуст
        TypeError: если элементы не являются числами
    """
    if not numbers:
        raise ValueError("Список не может быть пустым")
    
    # Проверка, что все элементы — числа
    for n in numbers:
        if not isinstance(n, (int, float)):
            raise TypeError(f"Элемент {n!r} не является числом")
    
    return sum(numbers) / len(numbers)