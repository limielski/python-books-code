from functools import wraps

def log_call(action):
    @wraps(action)
    def wrapper(*args, **kwargs):
        print("PRZED")
        result = action(*args, **kwargs)
        print("PO")
        return result
    return wrapper

@log_call
def check_radio(device, *, verbose=False):
    if verbose:
        return f"{device}: odczyt szczegółowy"
    return f"{device}: gotowe"

print(check_radio("ANTENA", verbose=True))
