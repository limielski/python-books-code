from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


def load_sibling(name, filename):
    target = Path(__file__).with_name(filename)
    spec = spec_from_file_location(name, target)
    if spec is None or spec.loader is None:
        raise ImportError(f"Nie można wczytać pliku {target.name}")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


app = load_sibling("stocktake_controller", "12.11-stocktake_controller.py")


def verify_model():
    first = app.model.Reservoir("A1", 85)
    other = app.model.Reservoir("A1", 85)
    cartridge = app.model.Cartridge("W-01", 20)
    twin = app.model.Cartridge("W-01", 20)
    added_original = first.add_cartridge(cartridge)
    added_twin = first.add_cartridge(twin)
    added_to_other = other.add_cartridge(cartridge)
    used_over_limit = first.use(twin)
    assert added_original and added_twin
    assert not added_to_other and not used_over_limit
    assert first.get_stock() == 85
    assert first.pending_cartridges() == (cartridge, twin)
    first.withdraw(5)
    used_twin = first.use(twin)
    assert used_twin and first.get_stock() == 100
    assert len(first.pending_cartridges()) == 1
    assert first.pending_cartridges()[0] is cartridge
    used_again = first.use(twin)
    added_after_use = other.add_cartridge(twin)
    assert not used_again and not added_after_use

    registry = app.model.Registry()
    assert registry.lowest() is None
    added_first = registry.add(first)
    added_duplicate = registry.add(first)
    added_other = registry.add(other)
    assert added_first and not added_duplicate
    assert added_other and registry.lowest() is other
    equal_stock = app.model.Reservoir("B1", 85)
    added_equal_stock = registry.add(equal_stock)
    assert added_equal_stock and registry.lowest() is other


def verify_changed_units():
    reservoir = app.model.Reservoir("A1", 10)
    cartridge = app.model.Cartridge("W-02", 20)
    added = reservoir.add_cartridge(cartridge)
    assert added
    alias = reservoir.pending_cartridges()[0]
    for invalid in (-20, 0, True, 1.2, "10"):
        alias.units = invalid
        used = reservoir.use(cartridge)
        assert not used and reservoir.get_stock() == 10
        assert reservoir.pending_cartridges() == (cartridge,)
        assert cartridge._owner is reservoir and not cartridge._used
    alias.units = 20
    used = reservoir.use(cartridge)
    assert used and reservoir.get_stock() == 30


def run_commands(commands):
    answers = iter(commands)
    lines = []
    registry, approved = app.run(lambda: next(answers), lines.append)
    return registry, approved, lines


def verify_controller():
    commands = ("wybierz", "zatwierdz", "raport", "koniec")
    blocked, approved, log = run_commands(commands)
    assert not approved
    assert log == [
        "Najpierw sprawdź specyfikację",
        "Najpierw uzupełnij zapas",
        "A1=80, B1=40",
    ]
    assert len(blocked.reservoirs[1].pending_cartridges()) == 1

    accepted, approved, log = run_commands((
        "sprawdz", "wybierz", "raport", "raport", "uzupelnij", "uzupelnij",
        "zatwierdz", "raport", "wybierz", "raport", "koniec",
    ))
    assert approved
    assert log == [
        "Specyfikacja sprawdzona", "Wybrano B1", "A1=80, B1=40", "A1=80, B1=40",
        "Uzupełniono zapas", "Brak wkładu", "Zatwierdzono", "A1=80, B1=60",
        "Zlecenie jest już zatwierdzone", "A1=80, B1=60",
    ]
    assert accepted.reservoirs[1].get_stock() == 60
    assert not accepted.reservoirs[1].pending_cartridges()
    assert blocked.reservoirs[1].get_stock() == 40
    assert blocked.reservoirs[1] is not accepted.reservoirs[1]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Włącz asercje. Uruchom testy bez -O i -OO.")
    verify_model()
    verify_changed_units()
    verify_controller()
    print("Sprawdzono kontrakty modelu i dwa niezależne przebiegi")
