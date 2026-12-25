"""Próby umów z tomu XVI. Testy korzystają bezpośrednio z plików listingów."""
import asyncio
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import runpy
import sys
import tempfile
import unittest
from unittest.mock import patch


CODE = Path(__file__).resolve().parents[1]


def listing(number):
    directory = CODE / number.split(".")[0]
    path, = directory.glob(f"{number}-*.py")
    with redirect_stdout(io.StringIO()):
        return runpy.run_path(str(path))


class ProtocolTests(unittest.TestCase):
    def test_station_order(self):
        module = listing("1.10")
        a, b = map(module["Station"], ("S1", "S2"))
        registry = module["Registry"]([b, a])
        self.assertEqual(len(registry), 2)
        self.assertEqual(module["summaries"](registry), [
            "S2: kalibracja zakończona", "S1: kalibracja zakończona",
        ])

    def test_device_format(self):
        device = listing("2.4")["RemoteDevice"]("Stanowisko B", 85)
        self.assertEqual(format(device), str(device))
        self.assertEqual(format(device, "short"), "Stanowisko B")
        with self.assertRaises(ValueError):
            format(device, "shrot")

    def test_alignment(self):
        device = listing("2.7")["device"]
        self.assertEqual(format(device, "short|>18"), "      Stanowisko A")
        self.assertEqual(format(device, "short|<18"), "Stanowisko A      ")

    def test_iterators(self):
        registry = listing("3.2")["Batch"]("Pomiary")
        registry.add("A")
        left, right = iter(registry), iter(registry)
        self.assertIs(iter(left), left)
        self.assertEqual(next(left), "A")
        registry.add("B")
        self.assertEqual(list(left), ["B"])
        self.assertEqual(list(right), ["A", "B"])
        registry.add("D")
        for iterator in (left, right, left):
            with self.assertRaises(StopIteration):
                next(iterator)
        self.assertEqual(list(registry), ["A", "B", "D"])

    def test_iterator_empty_at_start(self):
        registry = listing("3.2")["Batch"]("Pomiary")
        iterator = iter(registry)
        self.assertEqual(list(iterator), [])
        registry.add("A")
        self.assertEqual(list(iterator), [])
        self.assertEqual(list(registry), ["A"])

    def test_generator_filter(self):
        registry = listing("3.7")["Batch"]()
        registry.add("A")
        registry.add("X", active=False)
        registry.add("B")
        iterator = iter(registry)
        self.assertEqual(next(iterator), "A")
        self.assertEqual(list(registry), ["A", "B"])
        self.assertEqual(list(iterator), ["B"])

    def test_unpacking(self):
        archive = listing("3.8")["SampleArchive"]
        with self.assertRaises(ValueError):
            first, *rest = archive([])
        for values in (["A"], ["A", "B"], ["A", "B", "C"]):
            first, *rest = archive(values)
            self.assertEqual((first, rest), ("A", values[1:]))

    def test_slice_changes(self):
        registry = listing("4.2")["registry"]
        self.assertEqual(registry[:2], ["Stanowisko A", "Stanowisko D"])
        registry[1] = "X"
        self.assertEqual(registry[:2], ["Stanowisko A", "X"])

    def test_failed_add_preserves_table(self):
        table = listing("4.7")["ReadingTable"]([3, 5, 1])
        with self.assertRaises(TypeError):
            table.add_reading("tekst")
        self.assertEqual(len(table), 3)
        self.assertEqual(list(table), [5, 3, 1])
        table.add_reading(3)
        self.assertEqual(list(table), [5, 3, 3, 1])

    def test_source_and_readiness(self):
        module = listing("6.8")
        self.assertEqual(module["describe"](None), "brak źródła")
        for samples in ([], [0]):
            for calibrated in (False, True):
                buffer = module["SampleBuffer"](samples, calibrated=calibrated)
                self.assertEqual(bool(buffer), bool(samples))
                self.assertEqual(buffer.ready(), bool(samples) and calibrated)
                expected = "gotowy" if samples and calibrated else "oczekuje"
                self.assertEqual(module["describe"](buffer), expected)

    def test_charge_counts(self):
        batch = listing("6.7")["Batch"]([0, 0, 0])
        self.assertFalse(batch)
        batch.charge_units[1] = 25
        self.assertTrue(batch)
        self.assertEqual(len(batch), 3)

    def test_order_and_equality(self):
        module = listing("7.6")
        source = module["Source"]
        self.assertEqual(source("A", 3), source("A", 3))
        self.assertNotEqual(source("A", 3), source("B", 3))
        self.assertEqual([s.name for s in sorted(module["sources"])], ["A", "B", "C"])

    def test_identity_registry(self):
        module = listing("7.8")
        self.assertEqual(module["first"], module["restored"])
        self.assertIsNot(module["first"], module["restored"])
        self.assertEqual(module["accepted"], [True, False, True])
        self.assertEqual(len(module["registry"]._items), 2)

    def test_sample_numbers(self):
        module = listing("8.8")
        key = module["ArtifactKey"]
        self.assertEqual(module["catalog"][key("kwarc", 1)], "Próbka kwarcu")
        self.assertNotIn(key("kwarc", 2), module["catalog"])
        self.assertEqual(len(module["samples"]), 1)

    def test_configuration_keys(self):
        key = listing("8.9")["configuration_key"]
        self.assertEqual({key({"a": 1, "b": 2}): 0}[key({"b": 2, "a": 1})], 0)
        with self.assertRaises(TypeError):
            hash(key({"a": []}))

    def test_operator_dispatch(self):
        m = listing("9.7")
        self.assertIs(type(m["reading"]), m["MeterInput"])
        self.assertEqual((m["old"].value, m["first"].value), (2, 3))
        with self.assertRaises(TypeError):
            m["old"] + 1

    def test_transform_counts(self):
        m = listing("10.8")
        self.assertEqual((m["pair"], m["single"], m["updated"]), ([5, 9], [1], [7]))
        self.assertEqual((m["initial_calls"], m["first"].calls, m["second"].calls), (2, 3, 1))

    def test_charge_validation(self):
        device = listing("11.4")["Charge"](0)
        device.charge = 100
        for invalid in (-1, 150):
            with self.assertRaises(ValueError):
                device.charge = invalid
            self.assertEqual(device.charge, 100)
        with self.assertRaises(AttributeError):
            del device.charge

    def test_price(self):
        item = listing("11.5")["Item"](101)
        self.assertEqual(item.sell_price, 50.5)
        item.price = 80
        self.assertEqual(item.sell_price, 40)
        with self.assertRaises(AttributeError):
            getattr(item, "weight")

    def test_numeric_conversions(self):
        with self.assertRaises(TypeError):
            int(listing("12.1")["CycleCount"](3))
        cycles = listing("12.2")["CycleCount"](3)
        self.assertEqual((int(cycles), float(cycles)), (3, 3.0))

    def test_hook_does_not_make_save_callable(self):
        m = listing("14.16")
        self.assertTrue(issubclass(m["Fake"], m["Storage"]))
        self.assertFalse(callable(m["Fake"]().save))

    def test_snapshot(self):
        m = listing("A.2")
        self.assertIs(m["old"].inputs, m["new"].inputs)
        self.assertNotEqual(m["old"], m["new"])


class MergeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.a, self.b, self.target = (self.root / n for n in ("a", "b", "wynik"))
        self.a.write_text("A\n", encoding="utf-8")
        self.b.write_text("Błąd pomiaru\n", encoding="utf-8")
        self.target.write_bytes(b"poprzedni raport")
        self.merge = listing("5.7")["merge_logs"]

    def files(self):
        return {p.name: p.read_bytes() for p in self.root.iterdir()}

    def reject(self, error, inputs, target):
        before = self.files()
        with self.assertRaises(error):
            self.merge(inputs, target)
        self.assertEqual(self.files(), before)

    def test_success_and_cleanup(self):
        before = self.files()
        self.merge((p for p in (self.b, self.a)), self.target)
        before["wynik"] = before["b"] + before["a"]
        self.assertEqual(self.files(), before)

    def test_first_report(self):
        self.target.unlink()
        self.merge([self.a], self.target)
        self.assertEqual(self.target.read_bytes(), self.a.read_bytes())

    def test_empty(self):
        self.reject(ValueError, [], self.target)

    def test_missing_input(self):
        self.reject(FileNotFoundError, [self.a, self.root / "brak"], self.target)

    def test_decoding_after_first_input(self):
        self.b.write_bytes(b"\xff")
        self.reject(UnicodeDecodeError, [self.a, self.b], self.target)

    def test_same_file(self):
        self.reject(ValueError, [self.a, self.b], self.b)

    def test_alias(self):
        alias = self.root / "alias"
        alias.hardlink_to(self.a)
        self.reject(ValueError, [alias], self.a)

    def test_commit_failure(self):
        with patch("os.replace", side_effect=OSError("błąd podmiany")):
            self.reject(OSError, [self.a, self.b], self.target)


class ChannelTests(unittest.TestCase):
    def test_channel(self):
        # Listing sam uruchamia pętlę, więc wczytujemy go przed własną próbą.
        module = listing("13.8")

        async def experiment():
            async def collect(channel):
                return await asyncio.wait_for(module["collect"](channel), 2)

            async def closed(channel):
                self.assertTrue(channel.closed)
                self.assertTrue(channel.released.is_set())
                with self.assertRaises(StopAsyncIteration):
                    await asyncio.wait_for(anext(channel), 2)
                with self.assertRaises(RuntimeError):
                    async with channel:
                        self.fail("Ponowne wejście do zamkniętego kanału")

            for values in ([42, None, 99], [42, None]):
                channel = module["AsyncChannel"]()
                for value in values:
                    channel.queue.put_nowait(value)
                self.assertEqual(await collect(channel), [42])
                await closed(channel)

            broken = module["AsyncChannel"]()
            broken.queue.put_nowait(ValueError("odczyt"))
            with self.assertRaises(ValueError):
                await collect(broken)
            await closed(broken)

            waiting = module["AsyncChannel"]()
            task = asyncio.create_task(module["collect"](waiting))
            await asyncio.wait_for(waiting.started.wait(), 2)
            task.cancel()
            with self.assertRaises(asyncio.CancelledError):
                await asyncio.wait_for(task, 2)
            await closed(waiting)

        asyncio.run(experiment())


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.module = listing("14.26")
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "report.json"
        self.store = self.module["JsonStorage"](self.path)

    def test_initial_state(self):
        for store in (self.module["MemoryStorage"](), self.store):
            self.module["check_storage"](store)
            self.assertEqual(store.load(), "")
            with self.assertRaises(AssertionError):
                self.module["check_storage"](store)

    def test_invalid_json(self):
        self.path.write_bytes(b"{")
        with self.assertRaises(json.JSONDecodeError):
            self.store.load()

    def test_wrong_json_type(self):
        self.path.write_bytes(b"7")
        with self.assertRaisesRegex(ValueError, "napisem"):
            self.store.load()

    def test_broken_storage(self):
        class EmptyAfterWrite(self.module["MemoryStorage"]):
            def save(self, value):
                super().save("")

        with self.assertRaises(AssertionError):
            self.module["check_storage"](EmptyAfterWrite())

    def test_d01(self):
        m = listing("15.1")
        results = [m["round_trip"](m[name]()) for name in ("MemoryStorage", "ForeignStorage")]
        self.assertEqual(results, ["Raport: gotowość", "Raport: gotowość"])

    def test_signature_is_checked_on_call(self):
        m = listing("15.1")

        class WrongSignature:
            def save(self, data):
                pass

            def load(self, key):
                return b"binary"

        candidate = WrongSignature()
        self.assertTrue(m["has_storage_methods"](candidate))
        with self.assertRaises(TypeError):
            m["round_trip"](candidate)

    def check_copy(self, number, name):
        m = listing(number)
        self.assertEqual(m["target"].getvalue(), "S1,22.0\n")
        copy = m[name]
        for data in ("", "X", "12345678", "123456789"):
            target = io.StringIO()
            self.assertEqual(copy(io.StringIO(data), target), min(len(data), 8))
            self.assertEqual(target.getvalue(), data[:8])
        with self.assertRaises(TypeError):
            copy(io.BytesIO(b"X"), io.StringIO())
        with self.assertRaises(OSError):
            copy(io.StringIO("X"), listing("15.2")["IncompleteWriter"]())

    def test_text_copy(self):
        self.check_copy("15.2", "copy_header")

    @unittest.skipUnless(sys.version_info >= (3, 14), "io.Reader od Pythona 3.14")
    def test_typed_copy(self):
        self.check_copy("15.3", "transfer")
