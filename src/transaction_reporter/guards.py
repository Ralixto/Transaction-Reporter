from functools import wraps

def reject_empty(func):

    @wraps(func)
    def wrapper(amount, *args, **kwargs):
        if len(amount) == 0:
            raise ValueError("Amount is empty")

        return func(amount, *args, **kwargs)
    return wrapper