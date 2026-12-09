def last_reading(values):
    return values[-1]

def warm_readings(values):
    return [value for value in values if value > 25]

def display_latest_warm(values):
    chosen = warm_readings(values)
    return last_reading(chosen)

print(display_latest_warm([18, 20, 19]))
