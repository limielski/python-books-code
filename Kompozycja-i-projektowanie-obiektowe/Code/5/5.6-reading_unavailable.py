class ReadingUnavailable(Exception):
    pass


class OfflineMeter:
    def sample(self):
        raise TimeoutError("no response")
