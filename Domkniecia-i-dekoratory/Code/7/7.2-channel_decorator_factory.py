from functools import wraps

def channel_log(channel):
    def decorate(action):
        @wraps(action)
        def wrapper():
            print(f"[{channel}] PRZED")
            result = action()
            print(f"[{channel}] PO")
            return result
        return wrapper
    return decorate

@channel_log("MIERNIK")
def sensor_status():
    """Zwróć status miernika."""
    return "Miernik gotowy"

print(sensor_status())
