from typing import Literal

Decision = Literal["drukuj", "wstrzymaj", "anuluj"]

def describe_decision(decision: Decision) -> str:
    return f"Decyzja: {decision}"
