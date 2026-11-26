"""Main script to validate raw orders and display summary report."""

import validator

# Sample orders from Nile Gadgets daily export
orders = [
    {"order_id": "B001", "quantity": "2", "price": "150.0", "status": "paid"},
    {"order_id": "B002", "quantity": "1", "price": "99.5", "status": "Paid "},
    {"order_id": "B003", "quantity": "0", "price": "40", "status": "pending"},
    {"order_id": "B004", "quantity": "three", "price": "20", "status": "paid"},
    {"order_id": "B005", "quantity": "4", "price": "25", "status": "shipped"},
    {"order_id": "B006", "quantity": "2", "status": "paid"},
    {"order_id": "B007", "quantity": "5", "price": "-10", "status": "pending"},
    {"order_id": "B008", "quantity": "3", "price": "80", "status": "refunded"},
    {"order_id": "B009", "quantity": "1", "price": "500", "status": "PENDING"},
    {"order_id": "B010", "quantity": "10", "price": "12.5", "status": "cancelled"},
]


def main():
    """Process all orders, validate each, handle errors, and print report."""
    valid_orders = []
    rejected = []

    for order in orders:
        order_id = order.get("order_id", "UNKNOWN")
        try:
            cleaned_order = validator.validate_order(order)
        except ValueError as error:
            rejected.append((order_id, str(error)))
        except KeyError as error:
            rejected.append((order_id, f"missing field {error}"))
        else:
            valid_orders.append(cleaned_order)

    # Summarize valid orders
    paid_revenue, status_counts = validator.summarize(valid_orders)

    # Count sizes using classify_order
    size_counts = {}
    for order in valid_orders:
        size = validator.classify_order(order["total"])
        size_counts[size] = size_counts.get(size, 0) + 1

    # Print summary report
    print("========================================")
    print("      DAILY ORDER VALIDATION REPORT     ")
    print("========================================")
    print(f"Orders checked: {len(orders)}")
    print(f"Valid orders:   {len(valid_orders)}")
    print(f"Rejected orders: {len(rejected)}")
    print(f"Paid revenue:   {paid_revenue}")
    print("\nValid orders per status:")
    for status, count in status_counts.items():
        print(f"  - {status}: {count}")
    print("\nValid orders per size:")
    for size, count in size_counts.items():
        print(f"  - {size}: {count}")
    print("\nRejected orders:")
    for order_id, reason in rejected:
        print(f"  - {order_id}: {reason}")
    print("========================================")


if __name__ == "__main__":
    main()
