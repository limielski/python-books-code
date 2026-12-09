from functools import wraps

def trace_calls(label, *, output_fn=print):
    if not isinstance(label, str) or not label.strip():
        raise ValueError("label musi być niepustym napisem")
    if not callable(output_fn):
        raise TypeError("output_fn musi być wywoływalny")

    def decorate(action):
        @wraps(action)
        def wrapper(*args, **kwargs):
            output_fn(f"START {label}")
            result = action(*args, **kwargs)
            output_fn(f"KONIEC {label}")
            return result
        return wrapper

    return decorate
