from dataclasses import dataclass


@dataclass(frozen=True)
class Plan:
    steps: list[str]


@dataclass(frozen=True)
class PlanValue:
    steps: tuple[str, ...]


source = ["kontrola"]
plan = Plan(source)
stable = PlanValue(tuple(source))
source.append("przyjęcie")
assert plan.steps == ["kontrola", "przyjęcie"]
assert stable in {PlanValue(("kontrola",))}
try:
    hash(plan)
except TypeError:
    print("Zamrożona klasa może mieć niehashowalne pole")
else:
    raise AssertionError("Hash listy nie powinien się powieść")

# Odizolowana próba mechanizmu, bez klucza użytego w słowniku.
probe = PlanValue(("test",))
object.__setattr__(probe, "steps", ("po zmianie",))
assert probe.steps == ("po zmianie",)
print("Ochrona frozen dotyczy standardowego przypisania")
