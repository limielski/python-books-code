class SharedCalibration:
    def __init__(self, points=[]):
        self.points = points


class PrivateList:
    def __init__(self, points=None):
        self.points = [] if points is None else list(points)


first = SharedCalibration()
second = SharedCalibration()
first.points.append(0)
print("Wspólny argument domyślny:", second.points)

supplied = [{"target": 0, "observed": 1}]
meter = PrivateList(supplied)
print("Ta sama lista:", meter.points is supplied)
print("Ten sam rekord:", meter.points[0] is supplied[0])
meter.points[0]["observed"] = 2
print("Wspólny rekord:", supplied[0]["observed"])
