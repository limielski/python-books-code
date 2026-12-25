import pickle


def make_local_class():
    class Local:
        pass
    return Local


Published = type("Published", (), {"__module__": __name__})
unbound = type("Unbound", (), {"__module__": __name__})
data = pickle.dumps(Published)
restored = pickle.loads(data)
if restored is not Published:
    raise AssertionError("Oczekiwano tej samej klasy")

for cls in (make_local_class(), unbound):
    try:
        pickle.dumps(cls)
    except (pickle.PicklingError, AttributeError):
        pass
    else:
        raise AssertionError("Klasy nie można odnaleźć pod jej nazwą")
print("Ścieżka identyfikuje klasę związaną z nazwą w module")
