import random

def draw_level():
    return random.randint(1, 6)

def signal_status():
    level = draw_level()
    return "silny" if level >= 4 else "słaby"
