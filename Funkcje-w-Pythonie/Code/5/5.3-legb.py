station = "globalna"


def outer():
    station = "otaczająca"

    def inner():
        local = "lokalna"
        print(local, station, len("TEST"))

    inner()


outer()
print(station)
