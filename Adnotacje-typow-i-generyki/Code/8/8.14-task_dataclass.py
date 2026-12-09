from dataclasses import dataclass

@dataclass
class Task:
    name: str
    minutes: int
    note: str | None = None

task_object = Task("Wydruk", 12)
print(task_object.minutes)
