class TypedField:
    def __init__(self, expected_type):
        self.expected_type = expected_type

    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if not isinstance(value, self.expected_type):
            raise TypeError(
                f"Field '{self.private_name[1:]}' expects "
                f"{self.expected_type.__name__}, got {type(value).__name__}!"
            )
        setattr(instance, self.private_name, value)
