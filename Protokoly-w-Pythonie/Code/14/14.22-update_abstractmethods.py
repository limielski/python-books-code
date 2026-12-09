from abc import ABC, abstractmethod, update_abstractmethods

class Action(ABC):
    @abstractmethod
    def run(self):
        pass

class LateAction(Action):
    pass

def run_impl(self):
    return "Gotowe"

LateAction.run = run_impl
update_abstractmethods(LateAction)
print(LateAction().run())  # Gotowe
