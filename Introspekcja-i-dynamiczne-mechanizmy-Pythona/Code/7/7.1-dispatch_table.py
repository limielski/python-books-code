class Station:
    def ping(self):
        return "gotowe"

    def reset(self):
        raise AssertionError("Reset jest operacją administracyjną")


station = Station()
actions = {"ping": station.ping}
assert actions["ping"]() == "gotowe"
get = actions.get("reset")
assert get is None
print("Dostępne polecenia:", tuple(actions))
print("Odpowiedź:", actions["ping"]())
