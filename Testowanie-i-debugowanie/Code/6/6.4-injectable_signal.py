import random

def draw_level():
    return random.randint(1, 6)

def signal_status(draw_fn=None):
    if draw_fn is None:
        draw_fn = draw_level
    level = draw_fn()
    return "silny" if level >= 4 else "słaby"
