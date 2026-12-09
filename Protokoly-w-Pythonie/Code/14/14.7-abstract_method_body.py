from abc import ABC, abstractmethod

class Report(ABC):
    @abstractmethod
    def render(self):
        return "Raport: "

class ScoreReport(Report):
    def render(self):
        return super().render() + "wynik 100"

print(ScoreReport().render())  # Raport: wynik 100
