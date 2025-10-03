from functools import wraps

def log_method_call(func):
    """A simple decorator to log method calls (example)."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling method: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper
