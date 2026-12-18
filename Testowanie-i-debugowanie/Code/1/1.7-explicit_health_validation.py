def validate_level(level):
    if not 0 <= level <= 100:
        raise ValueError("Poziom poza zakresem")
    return level


print(validate_level(-5))
