from typing import TypedDict

class TaskData(TypedDict):
    name: str
    minutes: int

task: TaskData = {"name": "Wydruk", "minutes": 12}
