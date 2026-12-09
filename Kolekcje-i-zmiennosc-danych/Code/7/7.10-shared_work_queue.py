def append_job(queue, job):
    queue.append(job)


def reset_locally(queue):
    queue = []
    queue.append({"id": "Z3", "ready": False})
    return queue


shared = [{"id": "Z1", "ready": False}]
station_a = shared
station_b = shared
append_job(station_a, {"id": "Z2", "ready": False})
station_b[0]["ready"] = True

print(station_a is station_b)
print(station_a)
trial = reset_locally(station_a)
print(trial, station_a)
del station_a
print("Dostęp przez drugą nazwę:", station_b[0])
