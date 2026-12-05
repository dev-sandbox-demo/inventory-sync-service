import pytest
from app.calculator import (
    apply_bulk_discount,
    calculate_reorder_qty,
    calculate_stock_value,
)


def test_calculate_stock_value():
    assert calculate_stock_value(10, 25.50) == 255.00


def test_calculate_stock_value_rejects_negative():
    with pytest.raises(ValueError):
        calculate_stock_value(-1, 10.0)


def test_calculate_reorder_qty_below_threshold():
    assert calculate_reorder_qty(15, 20, 100) == 85


def test_calculate_reorder_qty_above_threshold():
    assert calculate_reorder_qty(25, 20, 100) == 0


def test_apply_bulk_discount_tiers():
    assert apply_bulk_discount(1000.0, 120) == 850.00
    assert apply_bulk_discount(1000.0, 60) == 900.00
    assert apply_bulk_discount(1000.0, 10) == 1000.00
