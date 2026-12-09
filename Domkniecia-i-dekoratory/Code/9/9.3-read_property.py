class TrainingLink:
    def __init__(self, ready=False):
        self._ready = ready

    @property
    def ready(self):
        return self._ready

link = TrainingLink(True)
print(link.ready)
