from typing import Annotated

Level = Annotated[int, "0–100; bez bool"]

def show_level(value: Level) -> str:
    return f"Poziom: {value}"
