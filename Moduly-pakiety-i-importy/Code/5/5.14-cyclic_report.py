from .koordynacja import make_group

def report():
    return ", ".join(make_group())
