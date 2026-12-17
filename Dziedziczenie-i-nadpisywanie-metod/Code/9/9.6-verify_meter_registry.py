from pathlib import Path
from runpy import run_path
import unittest


controller = run_path(str(Path(__file__).with_name("9.5-run_inspection.py")))
model = controller["model"]
Meter = model["Meter"]
TemperatureMeter = model["TemperatureMeter"]
PressureMeter = model["PressureMeter"]
ChargePack = model["ChargePack"]
MeterRegistry = model["MeterRegistry"]
make_registry = model["make_registry"]
run = controller["run"]


class ModelTests(unittest.TestCase):
    def test_specializations_and_report(self):
        for kind in (TemperatureMeter, PressureMeter):
            if hasattr(self, "assertIsSubclass"):
                self.assertIsSubclass(kind, Meter)
            else:
                self.assertTrue(issubclass(kind, Meter))
        first = TemperatureMeter("T-01", 60, calibration_points=[0, 100])
        second = PressureMeter("P-01", 40, inspection_notes=["Kontrola"])
        self.assertIsInstance(first, Meter)
        self.assertIsInstance(second, Meter)
        self.assertEqual(Meter("M-01", 60).report(), "M-01: bateria 60%")
        self.assertEqual(first.report(), "T-01: bateria 60% | kalibracja: 2")
        self.assertEqual(second.report(), "P-01: bateria 40% | uwagi: 1")

    def test_base_validation_and_withdrawal(self):
        for kind in (Meter, TemperatureMeter, PressureMeter):
            with self.assertRaises(ValueError):
                kind(" ", 40)
            with self.assertRaises(ValueError):
                kind("X", 101)
            with self.assertRaises(TypeError):
                kind("X", True)
            meter = kind("X", 30)
            self.assertEqual(meter.drain(50), 30)
            self.assertEqual(meter.charge(), 0)
            with self.assertRaises(ValueError):
                meter.drain(-1)
            self.assertEqual(meter.charge(), 0)

    def test_negative_drain_preserves_charge(self):
        for kind in (Meter, TemperatureMeter, PressureMeter):
            meter = kind("X", 50)
            for request in (-1, -2, -100):
                with self.assertRaises(ValueError):
                    meter.drain(request)
                self.assertEqual(meter.charge(), 50)

    def test_independent_base_lists(self):
        first = TemperatureMeter("T-01")
        second = PressureMeter("P-01")
        first.events.append("Kontrola")
        self.assertEqual(second.events, [])
        self.assertIsNot(first.events, second.events)

    def test_specialization_lists_are_copied(self):
        for kind, field, entry in (
            (TemperatureMeter, "calibration_points", 0),
            (PressureMeter, "inspection_notes", "Przyłącze"),
        ):
            source = [entry]
            first = kind("A", **{field: source})
            second = kind("B", **{field: source})
            empty = kind("C")
            source.clear()
            getattr(first, field).append(entry)
            self.assertEqual(getattr(second, field), [entry])
            self.assertEqual(getattr(empty, field), [])
            self.assertIsNot(getattr(first, field), getattr(second, field))

    def test_registry_rejects_bad_type_without_change(self):
        registry = make_registry()
        before = registry.members()
        with self.assertRaises(TypeError):
            registry.add("T-99")
        self.assertEqual(registry.members(), before)

    def test_duplicate_means_the_same_instance(self):
        registry = MeterRegistry()
        first = Meter("M-01", 40)
        twin = Meter("M-01", 40)
        self.assertTrue(registry.add(first))
        self.assertFalse(registry.add(first))
        self.assertTrue(registry.add(twin))
        self.assertEqual(registry.members(), (first, twin))

    def test_pack_refusal_then_single_use(self):
        first = TemperatureMeter("T-01", 90)
        second = PressureMeter("P-01", 40)
        pack = ChargePack(15)
        self.assertFalse(pack.use_on(first))
        self.assertFalse(pack.is_used())
        self.assertEqual(first.charge(), 90)
        self.assertTrue(pack.use_on(second))
        self.assertTrue(pack.is_used())
        self.assertEqual(second.charge(), 55)
        self.assertFalse(pack.use_on(second))
        self.assertEqual(second.charge(), 55)
        self.assertFalse(pack.use_on(first))

    def test_exact_capacity_and_overflow(self):
        for kind in (Meter, TemperatureMeter, PressureMeter):
            too_full = kind("A", 86)
            exact = kind("B", 85)
            pack = ChargePack(15)

            self.assertFalse(pack.use_on(too_full))
            self.assertEqual(too_full.charge(), 86)
            self.assertFalse(pack.is_used())

            self.assertTrue(pack.use_on(exact))
            self.assertEqual(exact.charge(), 100)
            self.assertTrue(pack.is_used())

    def test_reports_and_minimum(self):
        registry = MeterRegistry()
        self.assertEqual(registry.reports(), [])
        self.assertIsNone(registry.lowest_charge())
        first = TemperatureMeter("T-01", 40)
        second = PressureMeter("P-01", 40)
        registry.add(first)
        registry.add(second)
        self.assertIs(registry.lowest_charge(), first)
        before = (first.charge(), second.charge())
        self.assertEqual(registry.reports(), [first.report(), second.report()])
        self.assertEqual((first.charge(), second.charge()), before)
        second.drain(1)
        self.assertIs(registry.lowest_charge(), second)


def run_commands(commands, registry_factory=make_registry):
    source = iter(commands)
    lines = []

    def read():
        try:
            return next(source)
        except StopIteration:
            raise EOFError from None

    registry, approved = run(read, lines.append, registry_factory)
    return registry, approved, lines


def make_generic_registry():
    registry = MeterRegistry()
    registry.add(Meter("T-01", 60))
    registry.add(Meter("P-01", 40))
    return registry


class InspectionTests(unittest.TestCase):
    def test_closed_gate_preserves_initial_state(self):
        registry, approved, lines = run_commands(
            ("wybierz", "zatwierdz", "koniec")
        )
        self.assertFalse(approved)
        self.assertEqual(registry.lowest_charge().charge(), 40)
        self.assertEqual(lines, [
            "Najpierw sprawdź specyfikację",
            "Najpierw uzupełnij baterię",
        ])

    def test_end_of_input_before_approval(self):
        registry, approved, lines = run_commands(("sprawdz", "wybierz"))
        self.assertFalse(approved)
        self.assertEqual(registry.lowest_charge().charge(), 40)
        self.assertEqual(lines, ["Specyfikacja sprawdzona", "Wybrano P-01"])

    def test_replacing_classes_preserves_workflow(self):
        commands = (
            "sprawdz", "wybierz", "uzupelnij", "raport", "zatwierdz", "koniec",
        )
        generic, generic_approved, generic_log = run_commands(
            commands, make_generic_registry
        )
        special, special_approved, special_log = run_commands(commands)
        prefix = [
            "Specyfikacja sprawdzona", "Wybrano P-01", "Uzupełniono baterię",
        ]
        self.assertEqual(generic_log, [
            *prefix, "T-01: bateria 60%", "P-01: bateria 55%", "Zatwierdzono",
        ])
        self.assertEqual(special_log, [
            *prefix, "T-01: bateria 60% | kalibracja: 2",
            "P-01: bateria 55% | uwagi: 1", "Zatwierdzono",
        ])
        self.assertTrue(generic_approved)
        self.assertTrue(special_approved)
        self.assertEqual(
            generic.lowest_charge().charge(), special.lowest_charge().charge()
        )
        self.assertIsInstance(special.lowest_charge(), PressureMeter)

    def test_reports_after_approval_and_fresh_runs(self):
        first, approved, lines = run_commands((
            "sprawdz", "wybierz", "uzupelnij", "uzupelnij",
            "zatwierdz", "uzupelnij", "raport", "raport", "koniec",
        ))
        self.assertTrue(approved)
        self.assertEqual(first.lowest_charge().charge(), 55)
        messages = [
            "Specyfikacja sprawdzona",
            "Wybrano P-01",
            "Uzupełniono baterię",
            "Wkład już zużyty",
            "Zatwierdzono",
            "Zlecenie jest już zatwierdzone",
        ]
        reports = first.reports()
        self.assertEqual(lines, messages + reports + reports)

        fresh, approved, _ = run_commands(("koniec",))
        self.assertFalse(approved)
        self.assertEqual(fresh.lowest_charge().charge(), 40)
        self.assertIsNot(first.lowest_charge(), fresh.lowest_charge())


if __name__ == "__main__":
    unittest.main()
