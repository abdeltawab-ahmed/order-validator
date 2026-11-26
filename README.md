# Rule-Based Order Validator

A lightweight Python tool that validates daily order exports against business rules, handles missing and malformed data gracefully without crashing, and generates structured summary reports.

## Running the Application

To run the main order validation report:

```bash
python main.py
```

To run the self-checks against hand-calculated test cases:

```bash
python checks.py
```

## Expected Output

Running `python main.py` produces the following real output:

```text
========================================
      DAILY ORDER VALIDATION REPORT     
========================================
Orders checked: 10
Valid orders:   5
Rejected orders: 5
Paid revenue:   399.5

Valid orders per status:
  - paid: 2
  - shipped: 1
  - pending: 1
  - cancelled: 1

Valid orders per size:
  - medium: 1
  - small: 3
  - large: 1

Rejected orders:
  - B003: quantity must be greater than zero, got 0
  - B004: invalid literal for int() with base 10: 'three'
  - B006: missing field 'price'
  - B007: price must be greater than zero, got -10.0
  - B008: status must be one of {'cancelled', 'shipped', 'pending', 'paid'}, got 'refunded'
========================================
```

Running `python checks.py` produces:

```text
True
True
True
True
True
```

## Project Files

- **`validator.py`**: Defines `ALLOWED_STATUSES`, validation logic (`validate_order`), size categorization (`classify_order`), and aggregation statistics (`summarize`).
- **`main.py`**: Loads sample order records, executes validation inside `try/except` blocks handling `ValueError` and `KeyError`, aggregates counts and revenue, and prints the summary report.
- **`checks.py`**: Contains five automated known-case unit checks verified against manual hand calculations.
- **`README.md`**: Project overview, instructions, file descriptions, expected execution output, and debugging notes.
- **`.gitignore`**: Excludes cache directories (`__pycache__/`), virtual environments (`.venv/`), and environment files (`.env`).

## Debugging Note

During initial development of `validator.py`, order `B002` with status `'Paid '` was unexpectedly raising a `ValueError` indicating an unpermitted status. Reading the exception traceback and examining the runtime variable in the Debug Console revealed that the raw string had trailing whitespace and uppercase lettering which failed direct membership in `ALLOWED_STATUSES`. The issue was fixed by chaining `.strip().lower()` onto the raw status value prior to checking set inclusion.

## AI Assistant Disclosure

Google Gemini was used as an AI assistant to verify docstring styling and review edge cases for clean error messages.
