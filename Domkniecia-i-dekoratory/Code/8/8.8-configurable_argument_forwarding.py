from functools import wraps

def training_log(*, channel, repeat=1):
    if not isinstance(channel, str) or not channel.strip():
        raise ValueError("Niepoprawny kanał")
    if type(repeat) is not int or not 1 <= repeat <= 3:
        raise ValueError("Niepoprawna liczba zapowiedzi")

    def decorate(action):
        @wraps(action)
        def wrapper(*args, **kwargs):
            for number in range(1, repeat + 1):
                print(f"[{channel}] PRZED {number}/{repeat}")
            result = action(*args, **kwargs)
            print(f"[{channel}] PO")
            return result
        return wrapper

    return decorate
