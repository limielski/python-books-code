from functools import total_ordering

@total_ordering
class Source:
    def __init__(self, name, quality):
        self.name = name
        self.quality = quality

    def __eq__(self, other):
        if not isinstance(other, Source):
            return NotImplemented
        return (self.quality, self.name) == (other.quality, other.name)

    def __lt__(self, other):
        if not isinstance(other, Source):
            return NotImplemented
        return (self.quality, self.name) < (other.quality, other.name)

sources = [Source("B", 3), Source("A", 3), Source("C", 5)]
print(sources[1] == Source("A", 3))  # True
print(sources[0] == sources[1])      # False
print([(f.name, f.quality) for f in sorted(sources)])
# [('A', 3), ('B', 3), ('C', 5)]
