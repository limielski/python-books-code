"""Próby graniczne. Uruchom z katalogu Code przez python3 -m unittest discover -s tests."""

import contextlib
import io
from pathlib import Path
import runpy
import unittest


def listing(number):
    directory = Path(__file__).resolve().parents[1] / number.split(".")[0]
    path, = directory.glob(number + "-*.py")
    with contextlib.redirect_stdout(io.StringIO()):
        return runpy.run_path(str(path))


class RecordTests(unittest.TestCase):
    def test_factory_with_and_without_argument(self):
        ns = listing("3.4")
        self.assertEqual(len(ns["calls"]), 3)
        self.assertIsNot(ns["first"].errors, ns["second"].errors)
        self.assertEqual(ns["second"].errors, [])

    def test_weak_reference(self):
        self.assertIsNone(listing("6.5")["reference"]())

    def test_replace(self):
        ns = listing("7.4")
        original = ns["record"]
        self.assertEqual((original.remaining, ns["full"].remaining), (2, 0))
        for changes in ({"used": 2}, {"limit": 4, "remaining": 1}):
            with self.assertRaises((ValueError, TypeError)):
                ns["replace"](original, **changes)

    def test_direct_and_parsed(self):
        ns = listing("9.5")
        for code, count, error in (("A", True, TypeError), ("A", 2.0, TypeError),
                                   (1, 0, TypeError), (" ", 0, ValueError), ("A", -1, ValueError)):
            with self.subTest(code=code, count=count):
                with self.assertRaises(error):
                    ns["Part"](code, count)
                with self.assertRaises(error):
                    ns["parse_part"]({"code": code, "count": count})

    def test_store(self):
        ns = listing("9.7")
        store = ns["store"]
        self.assertEqual((store.view().count, ns["before"].count), (3, 4))
        self.assertFalse(store.take(4))
        with self.assertRaises(ValueError):
            store.take(True)
        self.assertTrue(store.take(3))
        self.assertEqual((store.view().count, ns["before"].count), (0, 4))

    def test_duplicate_fields(self):
        decode = listing("10.3")["decode"]
        with self.assertRaisesRegex(ValueError, "Powtórzone pole"):
            decode('{"lab":"A","schema":1,"parts":[{"code":"A","count":1,"count":9}]}')

    def test_snapshot_and_replay(self):
        model = listing("10.3")
        history = listing("10.4")
        part = model["Part"]
        original = model["Snapshot"]("Łódź", (part("B", 1), part("Z", 0), part("A", 1)))
        snapshot = model["decode"](model["encode"](original))
        stock = history["stock_from_parts"](snapshot.parts)
        self.assertEqual(stock, (("A", 1), ("B", 1)))
        ledger = history["Ledger"](stock, history["after"].events)
        self.assertEqual(history["validate_replay"](ledger), history["after"])
        with self.assertRaises(ValueError):
            history["validate_replay"](history["Ledger"](stock, ()))
        with self.assertRaises(ValueError):
            model["Snapshot"]("Łódź", (part("B", 1), part("B", 0)))

    def test_stock_after_last_issue(self):
        model = listing("10.3")
        history = listing("10.4")
        change = history["Change"]
        ledger = history["Ledger"]().apply(change("B", 2)).apply(change("B", -2))
        snapshot = model["Snapshot"]("Łódź", (model["Part"]("B", 0),))
        self.assertEqual(ledger.stock, ())
        for state in (snapshot, model["decode"](model["encode"](snapshot))):
            self.assertEqual(history["stock_from_parts"](state.parts), ledger.stock)

    def test_interruption(self):
        import tempfile
        ns = listing("10.5")
        with tempfile.TemporaryDirectory() as work:
            target = Path(work) / "zapas.json"
            target.write_bytes(b"{}")
            with self.assertRaises(RuntimeError):
                ns["write_inventory"](target, "[]", before_commit=ns["interrupt"])
            self.assertEqual(target.read_bytes(), b"{}")
            self.assertEqual(list(target.parent.iterdir()), [target])


if __name__ == "__main__":
    unittest.main()
