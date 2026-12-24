class NumberRange:
    def __init__(self, min_value, max_value):
        self.min_value = min_value
        self.max_value = max_value

    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if not (self.min_value <= value <= self.max_value):
            raise ValueError(
                f"Value must be between {self.min_value} and {self.max_value}!"
            )
        setattr(instance, self.private_name, value)


class DeviceSettings:
    # Dwa obiekty tej samej klasy pilnują różnych przedziałów.
    volume = NumberRange(0, 10)
    brightness = NumberRange(1, 100)

    def __init__(self, volume, brightness):
        self.volume = volume
        self.brightness = brightness


# Testowanie:
settings = DeviceSettings(volume=5, brightness=80)
print(settings.volume)      # 5
print(settings.brightness)  # 80

settings.volume = 10
print(settings.volume)      # 10
