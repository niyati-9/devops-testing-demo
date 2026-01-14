import pytest
from app.calculator import apply_discount

def test_apply_discount_normal():
    assert apply_discount(100, 10) == 90.0

def test_zero_discount():
    assert apply_discount(50, 0) == 50.0

def test_max_discount():
    assert apply_discount(200, 80) == 40.0

def test_zero_amount_is_allowed():
    # amount == 0 is valid according to implementation
    assert apply_discount(0, 10) == 0.0

def test_negative_amount_raises():
    with pytest.raises(ValueError):
        apply_discount(-1, 10)

def test_invalid_discount_low_raises():
    with pytest.raises(ValueError):
        apply_discount(100, -1)

def test_invalid_discount_high_raises():
    with pytest.raises(ValueError):
        apply_discount(100, 81)

def test_precision_rounding():
    # 99.99 * (1 - 0.125) = 87.49125 -> rounded to 2 decimals = 87.49
    assert apply_discount(99.99, 12.5) == 87.49

@pytest.mark.parametrize("amount, discount, expected", [
    (100, 10, 90.0),
    (50, 0, 50.0),
    (200, 80, 40.0),
    (100, 80, 20.0),
    (1_000_000, 50, 500_000.0),
])
def test_various_cases(amount, discount, expected):
    assert apply_discount(amount, discount) == expected

def test_fractional_discount_behavior():
    amount = 120.0
    discount = 33.333
    expected = round(amount * (1 - discount / 100), 2)
    assert apply_discount(amount, discount) == expected