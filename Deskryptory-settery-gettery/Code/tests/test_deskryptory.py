from contextlib import redirect_stdout
import gc
import importlib.util
from io import StringIO
from pathlib import Path
import subprocess
import sys
import unittest
from weakref import ref


CODE = Path(__file__).resolve().parents[1]


def lesson(chapter, name):
    file = next((CODE / str(chapter)).glob(f"*-{name}.py"))
    spec = importlib.util.spec_from_file_location(name, file)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    with redirect_stdout(StringIO()):
        spec.loader.exec_module(module)
    return module


access = lesson(4, "read_only_data_descriptor")
ranges = lesson(3, "number_range")
rotors = lesson(4, "weak_key_storage")
accounts = lesson(4, "immutable_id")
project = lesson(7, "attribute_inspector_project")
binding = lesson(1, "panel_control")
property_lesson = lesson(2, "power_panel")
fields = lesson(3, "independent_fields")
lookup = lesson(4, "lookup_and_lifecycle")
cache = lesson(5, "cache_and_collection")
choice = lesson(6, "access_choice")
inspection = lesson(7, "static_field_plan")
inheritance = lesson(7, "inherited_optional_fields_project")
serialization = lesson(7, "product_serialization_project")


class BindingTests(unittest.TestCase):
    def test_explicit_and_bound_use_same_receiver(self):
        a, b = binding.Panel("A", 40), binding.Panel("B", 70)
        captured = a.recharge
        self.assertIs(captured.__self__, a)
        self.assertIs(captured.__func__, binding.Panel.recharge)
        self.assertEqual(captured(5), 45)
        self.assertEqual(binding.Panel.recharge(a, 5), 50)
        self.assertEqual(b.charge, 70)

    def test_factory_chooses_subclass(self):
        panel = binding.RemotePanel.from_text("B:70")
        self.assertIs(type(panel), binding.RemotePanel)
        self.assertEqual(panel.report(3), ("B", 3))

    def test_service_changes_only_requested_panel(self):
        a, b = binding.Panel("A", 40), binding.Panel("B", 70)
        self.assertEqual(binding.service(a, "doładuj", 5), 45)
        self.assertEqual(binding.service(b, "odczyt", 5), 70)
        with self.assertRaises(ValueError):
            binding.service(a, "nieznane", 5)
        self.assertEqual(a.charge, 45)

    def test_partial_modes(self):
        panel = binding.Panel("A", 40)
        self.assertEqual(panel.alarm(), ("A", 2))
        self.assertEqual(panel.explicit_report(panel), ("A", 2))
        self.assertEqual(binding.versioned_result(panel), ("A", 2))
        with self.assertRaises(TypeError):
            panel.explicit_report()

    def test_partialmethod_retains_the_original_function(self):
        class Remote(binding.Panel):
            def report(self, level):
                return "zdalny", level

            def dynamic_alarm(self):
                return self.report(2)

        panel = Remote("A", 40)
        self.assertEqual(panel.alarm(), ("A", 2))
        self.assertEqual(panel.dynamic_alarm(), ("zdalny", 2))

    def test_bad_charge_and_shift_do_not_enter_service(self):
        with self.assertRaises(ValueError):
            binding.Panel("A", True)
        panel = binding.Panel("A", 40)
        with self.assertRaises(ValueError):
            binding.service(panel, "doładuj", -5)
        self.assertEqual(panel.charge, 40)


class PropertyTests(unittest.TestCase):
    def test_valid_boundaries_and_ready_threshold(self):
        for value, expected in [(0, False), (29, False), (30, True), (100, True)]:
            with self.subTest(value=value):
                panel = property_lesson.PowerPanel(value)
                self.assertEqual(panel.charge, value)
                self.assertEqual(panel.ready, expected)

    def test_invalid_type_and_range_in_init_and_write(self):
        panel = property_lesson.PowerPanel(40)
        for value, error in [(-1, ValueError), (101, ValueError), (120, ValueError),
                             (True, TypeError), (40.0, TypeError), ("40", TypeError)]:
            with self.subTest(value=value):
                with self.assertRaises(error):
                    property_lesson.PowerPanel(value)
                with self.assertRaises(error):
                    panel.charge = value
                self.assertEqual(panel.charge, 40)

    def test_ready_read_only_even_with_instance_entry(self):
        panel = property_lesson.PowerPanel(29)
        panel.__dict__["ready"] = True
        self.assertFalse(panel.ready)
        with self.assertRaises(AttributeError):
            panel.ready = True
        self.assertFalse(panel.ready)

    def test_subclass_preserves_getter_and_records_valid_writes(self):
        a, b = property_lesson.RecordingPanel(29), property_lesson.PowerPanel(100)
        self.assertIs(property_lesson.RecordingPanel.charge.fget, property_lesson.PowerPanel.charge.fget)
        self.assertIsNot(property_lesson.RecordingPanel.charge, property_lesson.PowerPanel.charge)
        a.charge = 30
        with self.assertRaises(ValueError):
            a.charge = -10
        self.assertEqual(a.history, [29, 30])
        self.assertEqual(b.charge, 100)

    def test_property_name_metadata_is_not_class_key(self):
        class Device:
            @property
            def ready(self):
                return True

        prop = vars(Device)["ready"]
        self.assertEqual(prop.__name__, "ready")
        prop.__name__ = "etykieta"
        self.assertIs(vars(Device)["ready"], prop)
        self.assertTrue(Device().ready)
        self.assertNotIn("etykieta", vars(Device))


class DescriptorTests(unittest.TestCase):
    def test_class_and_each_instance_have_distinct_roles(self):
        a, b = fields.Panel(10, 20), fields.Panel(30, 40)
        self.assertIs(fields.Panel.charge, vars(fields.Panel)["charge"])
        self.assertIsNot(fields.Panel.charge, fields.Panel.reserve)
        self.assertEqual(fields.Panel.charge.binding, (fields.Panel, "charge"))
        self.assertEqual(fields.Panel.reserve.storage_name, "_reserve")
        a.charge = 60
        self.assertEqual((a.charge, a.reserve, b.charge, b.reserve), (60, 20, 30, 40))

    def test_both_fields_enforce_range_and_exact_type(self):
        panel = fields.Panel(0, 100)
        for name, old in [("charge", 0), ("reserve", 100)]:
            for value, error in [(-1, ValueError), (101, ValueError), (True, TypeError), (1.0, TypeError)]:
                with self.subTest(name=name, value=value):
                    with self.assertRaises(error):
                        setattr(panel, name, value)
                    self.assertEqual(getattr(panel, name), old)

    def test_bad_initial_values_and_read_only_derived_result(self):
        with self.assertRaises(ValueError):
            fields.Panel(0, 101)
        with self.assertRaises(TypeError):
            fields.Panel(False, 10)
        panel = fields.Panel(30, 0)
        self.assertTrue(panel.ready)
        with self.assertRaises(AttributeError):
            panel.ready = False

    def test_aliasing_descriptor_is_refused_during_class_creation(self):
        field = fields.Percent()
        with self.assertRaises((RuntimeError, TypeError)) as caught:
            type("Wrong", (), {"first": field, "second": field})
        self.assertIsInstance(caught.exception.__cause__ or caught.exception, TypeError)

    def test_inheritance_does_not_rename_descriptor(self):
        class Extension(fields.Panel):
            pass

        self.assertIs(Extension.charge, fields.Panel.charge)
        self.assertEqual(Extension.charge.binding, (fields.Panel, "charge"))
        self.assertEqual(Extension(0, 7).reserve, 7)

    def test_late_attachment_requires_configuration(self):
        class Dynamic:
            pass

        loose = fields.Percent()
        Dynamic.unconfigured = loose
        self.assertIsNone(loose.binding)
        field = fields.attach_percent(Dynamic, "charge")
        self.assertIs(Dynamic.charge, field)
        instance = Dynamic()
        with self.assertRaises(AttributeError):
            _ = instance.charge
        instance.charge = 20
        self.assertEqual(instance.charge, 20)


class LookupTests(unittest.TestCase):
    def test_public_method_alone_does_not_handle_public_assignment(self):
        device = lookup.PublicRegulator(40)
        with self.assertRaises(ValueError):
            device.set_level(-1)
        device.level = -1
        self.assertEqual(device.level, -1)

    def test_fixed_rule_covers_constructor_method_and_assignment(self):
        with self.assertRaises(ValueError):
            lookup.Regulator(-1)
        device = lookup.Regulator(40)
        device.set_level(45)
        for update in (device.set_level, lambda value: setattr(device, "level", value)):
            with self.assertRaises(ValueError):
                update(-1)
            self.assertEqual(device.level, 45)

    def test_data_descriptor_takes_precedence_over_same_name(self):
        device = lookup.Regulator(40)
        vars(device)["level"] = -1
        self.assertEqual(device.level, 40)
        self.assertEqual(vars(device)["level"], -1)

    def test_class_hook_order(self):
        self.assertEqual(lookup.class_events(), [
            ("nazwa", "Device", "reading"), ("rejestr", "laboratorium", ["reading"]),
        ])

    def test_closing_order_and_body_failure(self):
        kinds = [lookup.PortableChannel]
        if sys.version_info >= (3, 15):
            kinds.append(lookup.DescriptorChannel)
        for kind in kinds:
            for names in [[], ["A"], ["A", "B"]]:
                expected = ([("otwórz", name) for name in names] +
                            [("zamknij", name) for name in reversed(names)])
                with self.subTest(kind=kind, names=names):
                    trace = []
                    self.assertEqual(lookup.diagnose(names, trace, kind), names)
                    self.assertEqual(trace, expected)
                    trace.clear()
                    with self.assertRaisesRegex(ValueError, "błąd odczytu"):
                        lookup.diagnose(names, trace, kind, fail=True)
                    self.assertEqual(trace, expected)

    def test_dynamic_context_methods_work_with_with(self):
        trace = []
        with lookup.DescriptorChannel("A", trace) as channel:
            self.assertEqual(channel.name, "A")
        self.assertEqual(trace, [("otwórz", "A"), ("zamknij", "A")])

    def test_weak_dictionary_keeps_first_equal_key(self):
        values, first, second = lookup.equal_keys()
        self.assertEqual(len(values), 1)
        self.assertEqual(values[second], 20)
        self.assertIs(next(iter(values)), first)
        tracker = ref(first)
        del first
        gc.collect()
        self.assertIsNone(tracker())
        self.assertNotIn(second, values)


class DesignTests(unittest.TestCase):
    def test_cache_shadow_reset_and_invalidate(self):
        data = cache.Readings("A", [2, 3])
        self.assertEqual((data.total, data.total, data.computations), (5, 5, 1))
        data.total = 99
        self.assertEqual((data.total, data.computations), (99, 1))
        del data.total
        self.assertEqual((data.total, data.computations), (5, 2))
        data.replace([10])
        self.assertEqual((data.samples, data.total, data.computations), ((10,), 10, 3))

    def test_collection_snapshot_and_read_only(self):
        samples = [1, 2]
        data = cache.Readings("A", samples)
        samples.append(4)
        self.assertEqual(data.samples, (1, 2))
        with self.assertRaises(AttributeError):
            data.samples = ()
        data.label = "B"
        self.assertEqual(data.label, "B")

    def test_d01_preserves_public_note_and_error_type(self):
        note = choice.Note("A")
        note.text = "B"
        self.assertEqual(note.text, "B")
        a = choice.ChargeLimit(70)
        for value in (True, -1, 101, "70"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    choice.ChargeLimit(value)
                with self.assertRaises(ValueError):
                    a.charge = value
                self.assertEqual(a.charge, 70)

    def test_d01_share_rule_without_share_state(self):
        a, b = choice.Status(80, 40), choice.Status(15, 95)
        self.assertIsInstance(choice.Status.charge, choice.InRange)
        self.assertIsNot(choice.Status.charge, choice.Status.reserve)
        a.reserve = 25
        with self.assertRaises(ValueError):
            b.reserve = True
        self.assertEqual((a.charge, a.reserve, b.charge, b.reserve), (80, 25, 15, 95))

    def test_d01_property_and_descriptor_offer_same_instance_contract(self):
        for kind in (choice.Status, choice.PropertyStatus):
            with self.subTest(kind=kind):
                a, b = kind(80, 40), kind(15, 95)
                a.reserve = 25
                with self.assertRaises(ValueError):
                    a.charge = 101
                self.assertEqual((a.charge, a.reserve, b.charge, b.reserve), (80, 25, 15, 95))
        self.assertIsInstance(choice.PropertyStatus.charge, property)
        self.assertIsInstance(choice.Status.charge, choice.InRange)

    def test_explicit_refresh_fetches_once_and_keeps_old_result_on_failure(self):
        station = choice.ReadingStatus(15)
        log = []

        def read():
            log.append("odczyt")
            return 20

        station.refresh(read)
        self.assertEqual((station.charge, station.charge, log), (20, 20, ["odczyt"]))

        def failure():
            raise OSError("czujnik")

        with self.assertRaises(OSError):
            station.refresh(failure)
        self.assertEqual(station.charge, 20)


class ProjectTests(unittest.TestCase):
    def test_inspection_is_static_and_identifies_owner(self):
        panel = inspection.Panel("A", 40)
        owner, definition, static = inspection.inspect_field(panel, "ready")
        self.assertIs(owner, inspection.Panel)
        self.assertIs(definition, static)
        self.assertIsInstance(static, property)
        self.assertEqual(panel.reads, 0)
        self.assertTrue(panel.ready)
        self.assertEqual(panel.reads, 1)

    def test_inspection_class_override_instance_value_and_absence(self):
        panel = inspection.ServicePanel("B", 70)
        self.assertEqual(inspection.inspect_field(panel, "ready"), (inspection.ServicePanel, False, False))
        self.assertEqual(inspection.inspect_field(panel, "label"), (None, inspection.MISSING, "B"))
        self.assertEqual(inspection.inspect_field(panel, "other"),
                         (None, inspection.MISSING, inspection.MISSING))

    def test_static_inspection_does_not_invoke_getattr(self):
        class Remote:
            def __getattr__(self, name):
                return 17

        panel = Remote()
        self.assertEqual(panel.level, 17)
        self.assertEqual(inspection.inspect_field(panel, "level"),
                         (None, inspection.MISSING, inspection.MISSING))

    def test_model_inherits_defaults_and_supports_explicit_none(self):
        platform = inheritance.Panel(name="A", nickname=None)
        self.assertEqual((platform.name, platform.charge, platform.nickname), ("A", 100, None))
        self.assertIn("name", type(platform).fields())

    def test_plain_subclass_field_removes_inherited_descriptor_rule(self):
        class FixedDevice(inheritance.Panel):
            charge = 10

        self.assertNotIn("charge", FixedDevice.fields())
        self.assertEqual(FixedDevice(name="A").charge, 10)

    def test_model_rejects_bad_and_unknown_values(self):
        with self.assertRaises(ValueError) as caught:
            inheritance.Panel(name=2, charge="40", faulty=True)
        for bad in ("name", "charge", "faulty"):
            self.assertIn(bad, str(caught.exception))

    def test_record_roundtrip_and_checked_state(self):
        item = serialization.Product("S", 49.9, 3)
        copy = serialization.Product.from_dict(item.to_dict())
        item.quantity = 5
        self.assertEqual(copy.to_dict(), {"name": "S", "price": 49.9, "quantity": 3})
        for price in (-1.0, float("nan"), float("inf")):
            with self.subTest(price=price):
                with self.assertRaises(ValueError):
                    copy.price = price
                self.assertEqual(copy.price, 49.9)
        with self.assertRaises(TypeError):
            copy.quantity = True
        self.assertEqual(copy.quantity, 3)

    def test_unset_descriptor_reads_as_missing_attribute(self):
        empty = object.__new__(serialization.Product)
        self.assertFalse(hasattr(empty, "price"))
        with self.assertRaises(AttributeError):
            _ = empty.price


class ReadingRulesTests(unittest.TestCase):
    def test_only_set_and_only_delete_do_not_override_instance_reads(self):
        class Removal:
            def __delete__(self, obj):
                del vars(obj)["y"]

        class Sample:
            x = access.StoreNumber()
            y = Removal()

        sample = Sample()
        sample.x = 17
        vars(sample)["y"] = 18
        self.assertEqual((sample.x, sample.y), (17, 18))
        self.assertEqual(project.protocol(vars(Sample)["x"]), ["__set__"])
        self.assertEqual(project.protocol(vars(Sample)["y"]), ["__delete__"])
        del sample.y
        self.assertNotIn("y", vars(sample))

    def test_inspector_does_not_read_values(self):
        class Alarm:
            def __get__(self, obj, owner):
                raise AssertionError("inspekcja uruchomiła odczyt")

        class Device:
            alarm = Alarm()
            value = 5
            name = property(lambda self: "A")

            def reset(self):
                pass

        fields = vars(Device)
        self.assertEqual(project.protocol(fields["value"]), [])
        for name in ("alarm", "reset"):
            self.assertEqual(project.protocol(fields[name]), ["__get__"])
        self.assertEqual(
            project.protocol(fields["name"]), ["__get__", "__set__", "__delete__"]
        )
        with redirect_stdout(StringIO()) as output:
            project.inspect_class(Device)
        self.assertIn("alarm: __get__", output.getvalue())

    def test_first_definition_in_mro_and_getattr(self):
        class Base:
            @property
            def x(self):
                return 42

        class Derived(Base):
            x = 2

        class Fallback(Base):
            @property
            def x(self):
                raise AttributeError("brak odczytu")

            def __getattr__(self, name):
                return "zastępstwo"

        a, b, c = Base(), Derived(), Fallback()
        for obj in (a, b, c):
            vars(obj)["x"] = 9
        self.assertEqual((a.x, b.x, c.x), (42, 9, "zastępstwo"))

    def test_brightness_limits_and_unchanged_state(self):
        settings = ranges.DeviceSettings(0, 1)
        settings.volume = 10
        settings.brightness = 100
        for key, invalid in (("volume", (-1, 11)), ("brightness", (0, 101))):
            for value in invalid:
                with self.subTest(key=key, value=value):
                    with self.assertRaises(ValueError):
                        setattr(settings, key, value)
                    self.assertEqual((settings.volume, settings.brightness), (10, 100))

    def test_weak_storage_before_initialization(self):
        for cls, name in ((rotors.Rotor, "load"), (accounts.Account, "user_id")):
            item = object.__new__(cls)
            self.assertFalse(hasattr(item, name))
            with self.assertRaises(AttributeError):
                getattr(item, name)

    def test_identifiers_are_immutable_per_instance(self):
        a = accounts.Account(101, "Ada")
        b = accounts.Account(101, "Ewa")
        self.assertEqual(a.user_id, b.user_id)
        with self.assertRaises(AttributeError):
            a.user_id = 202
        with self.assertRaises(AttributeError):
            del a.user_id
        self.assertEqual(a.user_id, 101)

    def test_unexpected_fields_keep_input_order(self):
        with self.assertRaises(ValueError) as caught:
            inheritance.Panel(name="A", z=1, b=2, x=3)
        self.assertEqual(
            str(caught.exception).splitlines()[1:],
            [f"{k}: nieznane pole" for k in ("z", "b", "x")],
        )

    def test_main_examples_with_and_without_optimization(self):
        for name, result in (
            (binding.__file__, "50 70 ('A', 2)\n"),
            (inspection.__file__, "Panel property 1\n"),
        ):
            for flags in ([], ["-O"]):
                with self.subTest(name=name, flags=flags):
                    run = subprocess.run(
                        [sys.executable, "-E", *flags, name],
                        text=True, capture_output=True, timeout=15,
                    )
                    self.assertEqual(run.returncode, 0, run.stderr)
                    self.assertEqual(run.stdout, result)
                    self.assertEqual(run.stderr, "")


if __name__ == "__main__":
    unittest.main()
