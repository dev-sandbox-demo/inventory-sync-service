def calculate_stock_value(quantity: int, unit_price: float) -> float:
    if quantity < 0 or unit_price < 0:
        raise ValueError("Quantity and unit price must be non-negative")
    return round(quantity * unit_price, 2)


def calculate_reorder_qty(
    current_stock: int, min_threshold: int, target_stock: int
) -> int:
    if current_stock >= min_threshold:
        return 0
    return max(0, target_stock - current_stock)


def apply_bulk_discount(total_value: float, item_count: int) -> float:
    if item_count >= 100:
        return round(total_value * 0.85, 2)
    if item_count >= 50:
        return round(total_value * 0.90, 2)
    return round(total_value, 2)
