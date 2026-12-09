from typing import Literal

Decision = Literal["czekaj", "obserwuj", "przejdź"]

def describe_decision(decision: Decision) -> str:
    return f"Decyzja: {decision}"
