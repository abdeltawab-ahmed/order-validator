"""Known-case verification script for order validator functions."""

import validator


def run_checks():
    """Run all 5 known-case verification checks."""
    # Check (a): validate_order returns total of 300.0
    # Hand calculation: quantity 2 * price 150.0 = 300.0
    sample_order = {
        "order_id": "T001",
        "quantity": "2",
        "price": "150.0",
        "status": "paid",
    }
    cleaned = validator.validate_order(sample_order)
    expected_total = 300.0
    print(cleaned["total"] == expected_total)

    # Check (b): classify_order(500) == 'large'
    # Hand calculation: total >= 500 boundary returns 'large'
    print(validator.classify_order(500) == "large")

    # Check (c): classify_order(499.99) == 'medium'
    # Hand calculation: 200 <= 499.99 < 500 returns 'medium'
    print(validator.classify_order(499.99) == "medium")

    # Check (d): validate_order raises ValueError for quantity '0'
    # Hand calculation: quantity 0 is not positive (<= 0), rule must raise ValueError
    invalid_qty_order = {
        "order_id": "T002",
        "quantity": "0",
        "price": "50.0",
        "status": "paid",
    }
    try:
        validator.validate_order(invalid_qty_order)
        print(False)
    except ValueError:
        print(True)

    # Check (e): summarize([]) == (0.0, {})
    # Hand calculation: empty list yields 0.0 paid revenue and empty dictionary {}
    print(validator.summarize([]) == (0.0, {}))


if __name__ == "__main__":
    run_checks()
