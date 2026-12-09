from functools import wraps

def log_call(action):
    @wraps(action)
    def wrapper(*args, **kwargs):
        print("PRZED")
        result = action(*args, **kwargs)
        print("PO")
        return result
    return wrapper
