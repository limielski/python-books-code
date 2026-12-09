class TrainingLink:
    def __init__(self, ready=False):
        self._ready = False
        self.ready = ready

    @property
    def ready(self):
        """Zwróć stan testowego łącza."""
        return self._ready

    @ready.setter
    def ready(self, value):
        if type(value) is not bool:
            raise TypeError("ready musi być wartością bool")
        self._ready = value

link = TrainingLink()
print(link.ready)
link.ready = True
print(link.ready)
