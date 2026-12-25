"""Obserwuj operacje z przykładów również przy uruchomieniu z -O."""

import contextlib
import io
from pathlib import Path
import runpy
import sys
import unittest


def listing(number, trace=None):
    folder = Path(__file__).resolve().parents[1] / number.split(".")[0]
    path, = folder.glob(number + "-*.py")
    previous = sys.getprofile()

    def profile(frame, event, result):
        if event == "return" and frame.f_code.co_filename == str(path):
            name = frame.f_code.co_name
            if name in ("ping", "observe", "samples", "changes"):
                trace.append((name, result))

    try:
        if trace is not None:
            sys.setprofile(profile)
        with contextlib.redirect_stdout(io.StringIO()):
            return runpy.run_path(str(path))
    finally:
        if trace is not None:
            sys.setprofile(previous)


class IntrospectionTests(unittest.TestCase):
    def test_computed_label(self):
        scope = listing("3.5")
        self.assertEqual(scope["label"], "stacja A")
        self.assertEqual(scope["trace"][:2], ["label", "code"])

    def test_enumeration(self):
        meter = listing("5.4")["meter"]
        self.assertEqual((meter.reads, meter.enumerations), (1, 2))

    def test_states(self):
        events = []
        listing("6.6", events)
        self.assertEqual([v for k, v in events if k == "observe"], [
            "GEN_CREATED", "GEN_SUSPENDED", "CORO_CREATED", "GEN_CLOSED",
            "CORO_CLOSED", "AGEN_CREATED", "AGEN_SUSPENDED", "AGEN_CLOSED",
        ])
        self.assertIn(("samples", 12), events)
        self.assertTrue(any(name == "changes" for name, result in events))

    def test_ping_once(self):
        events = []
        listing("7.1", events)
        self.assertEqual(events, [("ping", "gotowe")])

    def test_action_and_measurement(self):
        ns = listing("7.3")
        meter = ns["meter"]
        self.assertEqual((meter.entries, meter.reads), (2, 1))
        self.assertEqual(ns["result"], "12 V")
        registry = ns["registry"]
        registry.register("label", lambda name: name)
        self.assertEqual(registry.invoke("label", name="A"), "A")
        with self.assertRaises(ValueError):
            registry.register("label", lambda: None)
        self.assertEqual(registry.invoke("label", name="B"), "B")

    def test_failed_getters(self):
        self.assertEqual(listing("8.1")["gauge"].reads, 2)

    def test_shadow(self):
        ns = listing("9.2")
        describe = ns["describe_sensor"]
        for cls in (ns["Sensor"], ns["Relay"]):
            sensor = cls("A", 8)
            self.assertEqual(describe(sensor).methods, ("report",))
            for shadow in ("opis", lambda x: x, ns["Sensor"].report):
                sensor.report = shadow
                self.assertEqual(describe(sensor).methods, ())
            del sensor.report
            self.assertEqual(describe(sensor).methods, ("report",))
            self.assertEqual(sensor.reads, 0)
            sensor.code = None
            self.assertIn("code", describe(sensor).fields)
            del sensor.code
            self.assertNotIn("code", describe(sensor).fields)

    def test_contract(self):
        ns = listing("9.3")
        self.assertEqual(ns["effects"], [])
        self.assertEqual(ns["names"], ["code", "reading", "unit", "report"])
        self.assertEqual(ns["relay"].reads, 1)
        self.assertIsNone(ns["read"](ns["compact"]))


if __name__ == "__main__":
    unittest.main()
