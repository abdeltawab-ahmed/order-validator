"""Order validator module providing rules, calculations, and summaries."""

ALLOWED_STATUSES = {"paid", "pending", "shipped", "cancelled"}


def validate_order(order):
    """Validate a raw order record and return a cleaned order dictionary.

    Converts quantity to int and price to float, normalises status to lowercase,
    and validates that numeric fields are strictly positive and the status is permitted.

    Raises:
        KeyError: If a required field is missing.
        ValueError: If quantity/price cannot be parsed or are <= 0,
                    or if the status is not in ALLOWED_STATUSES.
    """
    quantity = int(order["quantity"])
    price = float(order["price"])
    status = order["status"].strip().lower()

    if quantity <= 0:
        raise ValueError(f"quantity must be greater than zero, got {quantity}")

    if price <= 0:
        raise ValueError(f"price must be greater than zero, got {price}")

    if status not in ALLOWED_STATUSES:
        raise ValueError(f"status must be one of {ALLOWED_STATUSES}, got '{status}'")

    total = round(quantity * price, 2)

    return {
        "order_id": order["order_id"],
        "quantity": quantity,
        "price": price,
        "status": status,
        "total": total,
    }
