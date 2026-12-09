class ScoreMultiplier:
    def __init__(self, factor):
        self.factor = factor
        self.calls = 0

    def __call__(self, score):
        self.calls += 1
        return score * self.factor

bonus = ScoreMultiplier(1.5)
print(bonus(10))    # 15.0
print(bonus(20))    # 30.0
print(bonus.calls)  # 2
