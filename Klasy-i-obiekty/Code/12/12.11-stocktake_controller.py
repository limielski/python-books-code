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


model = load_sibling("stocktake_model", "12.9-stocktake_model.py")


def make_registry():
    registry = model.Registry()
    first = model.Reservoir("A1", 80)
    second = model.Reservoir("B1", 40)
    second.add_cartridge(model.Cartridge("W-01", 20))
    registry.add(first)
    registry.add(second)
    return registry


def run(read, write):
    registry = make_registry()
    checked = False
    selected = None
    replenished = False
    approved = False

    while True:
        try:
            command = read().strip().lower()
        except EOFError:
            break

        if command == "koniec":
            break
        if command == "raport":
            parts = [f"{r.label}={r.get_stock()}" for r in registry.reservoirs]
            write(", ".join(parts))
        elif approved:
            write("Zlecenie jest już zatwierdzone")
        elif command == "sprawdz":
            checked = True
            write("Specyfikacja sprawdzona")
        elif command == "wybierz":
            if not checked:
                write("Najpierw sprawdź specyfikację")
            elif selected is not None:
                write("Wybór jest już zapisany")
            else:
                selected = registry.lowest()
                if selected is None:
                    write("Brak zasobników")
                else:
                    write(f"Wybrano {selected.label}")
        elif command == "uzupelnij":
            if selected is None:
                write("Najpierw wybierz zasobnik")
            else:
                pending = selected.pending_cartridges()
                if not pending:
                    write("Brak wkładu")
                elif selected.use(pending[0]):
                    replenished = True
                    write("Uzupełniono zapas")
                else:
                    write("Wkład nie mieści się w zasobniku")
        elif command == "zatwierdz":
            if not replenished:
                write("Najpierw uzupełnij zapas")
            else:
                approved = True
                write("Zatwierdzono")
        else:
            write("Nieznane polecenie")
    return registry, approved


if __name__ == "__main__":
    run(lambda: input("> "), print)
