from functools import wraps

def measurement_log(*, channel, repeat=1):
    if not isinstance(channel, str) or not channel.strip():
        raise ValueError("channel musi być niepustym napisem")
    if type(repeat) is not int or not 1 <= repeat <= 3:
        raise ValueError("repeat musi być od 1 do 3")

    def decorate(action):
        @wraps(action)
        def wrapper():
            for number in range(1, repeat + 1):
                print(f"[{channel}] PRZED {number}/{repeat}")
            result = action()
            print(f"[{channel}] PO")
            return result
        return wrapper

    return decorate
