def measure(meter, raw_values):
    lines = []
    for raw in raw_values:
        value = meter.record(raw)
        lines.append(f"{meter.station}: {value}")
    return lines
