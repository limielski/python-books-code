from dataclasses import dataclass, replace
from copy import replace as copy_replace

@dataclass
class Record:
    code: str
    parts: list[str]

a = Record("old", ["A"])
b = replace(a, code="new")
c = copy_replace(a, code="other")
print(a.code, b.code, c.code)
print(a.parts is b.parts, a.parts is c.parts)
