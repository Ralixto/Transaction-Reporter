from transaction_reporter.guards import reject_empty
import pytest

@reject_empty
def calculate_total(amount):
    """Return the sum of the amounts."""
    return sum(amount)

def test_reject_empty():
    assert calculate_total([10, 20, 30]) == 60

@pytest.mark.parametrize("amounts", [[], ()])
def test_reject_empty_amounts(amounts):
    with pytest.raises(ValueError, match="Amount is empty"):
        calculate_total(amounts)

def test_function_name_is_preserved():
    assert calculate_total.__name__ == "calculate_total"

def test_function_docstring_is_preserved():
    assert calculate_total.__doc__ == "Return the sum of the amounts."