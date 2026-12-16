# Transaction Reporter

A Python project for summarizing, filtering, and safely updating income and expense transactions using `Decimal` for exact money calculations.

## Setup & Running Tests

I set up this project with **`uv`** using the **`uv_build`** backend and installed it in **editable mode**. Doing an editable install means `pytest` can import `transaction_reporter` directly from my local source files as I edit them, without needing to reinstall the package or mess with `PYTHONPATH`.

```bash
# Install the project in editable mode and sync dependencies
uv sync

# Run the test suite
uv run pytest
```

## Expected Transaction Format

Every transaction passed into these functions is a dictionary with this structure:

```python
{
    "id": 1,
    "description": "Internet subscription",
    "amount": Decimal("15000.00"),
    "category": "Utilities",
    "type": "expense",  # either "income" or "expense"
    "date": "2026-11-05",
}
```

* **`amount`** must always be a `Decimal` (not a `float`) and greater than `0`.
* **`id`** is used to look up records and cannot be changed once created.

## Design Rules & Edge Cases

Here are the main rules I decided on while building and testing the functions:

### 1. Empty Input Policy (`ValueError`)
* Functions that total, count, or filter (`total_income_transaction_amount`, `total_expense_transaction_amount`, `transaction_categories_count`, `unique_categories`, `record_filter`) return an empty result (`Decimal("0")`, `{}`, `set()`, or `[]`) when given an empty list.
* `get_extreme_income_transactions` and `get_extreme_expense_transactions` need at least one matching transaction to compare. If the list is empty (or has no transactions of that type), they raise a `ValueError` instead of returning `None`.
* **Ties:** If two transactions have the exact same highest or lowest amount, the **first** one in the list is returned.

### 2. Updating Without Mutating (`update_transaction`)
* `update_transaction` never modifies the original list or the updated dictionary in place.
* It returns a **new list** where only the matching transaction is replaced with a merged dictionary (`transaction | data`).
* Any transaction that wasn't updated keeps its original dictionary reference in the new list (shallow copy behavior) rather than cloning every untouched item.
* **Validation checks:**
  * Trying to update `"id"` or any unknown field raises a `ValueError`.
  * Passing a `float` or `int` for `"amount"` instead of a `Decimal` raises a `TypeError`.
  * Passing `0` or a negative `"amount"` raises a `ValueError`.
  * Passing a `transaction_id` that doesn't exist raises a `ValueError`.

### 3. Case-Sensitive Categories
* Categories are compared as exact strings. `"Food"` and `"food"` are treated as two separate categories in `record_filter`, `transaction_categories_count`, and `unique_categories`.

### 4. Missing Fields (`KeyError`)
* Functions look up dictionary keys directly (like `transaction["category"]` and `transaction["type"]`) instead of using `.get()`. If a record is missing a required key, Python will immediately raise a `KeyError` so bad data doesn't fail silently.
