from pathlib import Path
from runpy import run_path


model = run_path(str(Path(__file__).with_name("9.3-meter_registry.py")))
ChargePack = model["ChargePack"]
make_registry = model["make_registry"]


def run(read, write, registry_factory=make_registry):
    registry = registry_factory()
    pack = ChargePack(15)
    checked = False
    selected = None
    approved = False

    while True:
        try:
            command = read().strip().casefold()
        except EOFError:
            break

        if command == "koniec":
            break
        if command == "raport":
            for line in registry.reports():
                write(line)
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
                selected = registry.lowest_charge()
                if selected is None:
                    write("Brak mierników")
                else:
                    write(f"Wybrano {selected.label}")
        elif command == "uzupelnij":
            if selected is None:
                write("Najpierw wybierz miernik")
            elif pack.is_used():
                write("Wkład już zużyty")
            elif pack.use_on(selected):
                write("Uzupełniono baterię")
            else:
                write("Wkład przekroczyłby pojemność")
        elif command == "zatwierdz":
            if pack.is_used():
                approved = True
                write("Zatwierdzono")
            else:
                write("Najpierw uzupełnij baterię")
        else:
            write("Nieznane polecenie")
    return registry, approved


if __name__ == "__main__":
    run(lambda: input("> "), print)
