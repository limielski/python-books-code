from functools import total_ordering

@total_ordering
class Score:
    def __init__(self, points):
        self.points = points

    def __eq__(self, other):
        if not isinstance(other, Score):
            return NotImplemented
        return self.points == other.points

    def __lt__(self, other):
        if not isinstance(other, Score):
            return NotImplemented
        return self.points < other.points

print(Score(10) < Score(20))   # True
print(Score(20) >= Score(10))  # True
