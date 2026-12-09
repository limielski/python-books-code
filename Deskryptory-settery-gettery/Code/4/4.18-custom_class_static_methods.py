from functools import wraps


class MyClassMethod:
    def __init__(self, func):
        self.func = func

    def __get__(self, instance, owner):
        @wraps(self.func)
        def bound(*args, **kwargs):
            return self.func(owner, *args, **kwargs)
        return bound


class MyStaticMethod:
    def __init__(self, func):
        self.func = func

    def __get__(self, instance, owner):
        return self.func


class Panel:
    @MyClassMethod
    def describe(cls):
        return cls.__name__

    @MyStaticMethod
    def add(a, b):
        return a + b


print(Panel.describe()) # Panel
print(Panel.add(2, 3)) # 5
