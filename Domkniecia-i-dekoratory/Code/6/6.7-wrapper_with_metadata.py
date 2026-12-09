from functools import wraps

def log_with_wraps(action):
    @wraps(action)
    def wrapper():
        print("START")
        result = action()
        print("KONIEC")
        return result

    return wrapper
