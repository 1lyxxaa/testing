def calculate_commission(amount: int) -> float:
    """
    Рассчитывает комиссию для денежного перевода.

    Args:
        amount (int): Сумма перевода (от 100 до 50 000 руб.)

    Returns:
        float: Размер комиссии

    Raises:
        ValueError: Если сумма не входит в допустимый диапазон
        TypeError: Если передано нечисловое значение
    """
    # Проверка типа
    if not isinstance(amount, (int, float)):
        raise TypeError("Сумма перевода должна быть числом")

    # Приведение к float для единообразия вычислений
    amount_float = float(amount)

    # Проверка диапазона
    if amount_float < 100 or amount_float > 50000:
        raise ValueError("Сумма перевода должна быть от 100 до 50 000 руб.")

    # Расчет комиссии
    if amount_float <= 1000:
        commission = 50.0
    elif amount_float <= 20000:
        commission = 100.0
    elif amount_float <= 40000:
        commission = 200.0 + (amount_float * 0.01)
    else:
        commission = 500.0

    # Округление до 2 знаков после запятой для денежных значений
    return round(commission, 2)