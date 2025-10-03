import pytest
from calculator import calculate_commission

class TestCalculateCommission:
    @pytest.mark.parametrize("amount, expected", [
        (100, 50.0),
        (500, 50.0),
        (1000, 50.0),

        (1001, 100.0),
        (15000, 100.0),
        (20000, 100.0),

        (20001, 400.01),
        (40000, 600.0),

        (40001, 500.0),
        (45000, 500.0),
        (50000, 500.0),

    ])
    def test_commission_calculation(self, amount, expected):
        result = calculate_commission(amount)
        assert result == expected
        assert isinstance(result, float)


    @pytest.mark.parametrize("invalid_amount", [
        99,
        0,
        -100,
        50001,
        100000,
    ])
    def test_invalid_amount_raises_value_error(self, invalid_amount):
        with pytest.raises(ValueError, match="Сумма перевода должна быть от 100 до 50 000 руб."):
            calculate_commission(invalid_amount)

    @pytest.mark.parametrize("invalid_type", [
        "abc",
        "100",
        [100],
        None,
        {"amount": 100},
    ])
    def test_invalid_type_raises_type_error(self, invalid_type):
        """Тестирование вызова TypeError для нечисловых значений"""
        with pytest.raises(TypeError, match="Сумма перевода должна быть числом"):
            calculate_commission(invalid_type)