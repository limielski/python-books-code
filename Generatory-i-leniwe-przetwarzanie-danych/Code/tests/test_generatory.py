from contextlib import contextmanager
from copy import copy
from inspect import getgeneratorstate
from io import StringIO
from itertools import batched, count, groupby, islice, pairwise, takewhile, tee
from pathlib import Path
from runpy import run_path
from sys import version_info
from tempfile import TemporaryDirectory
import unittest
import warnings

CODE = Path(__file__).resolve().parents[1]
OUTSIDE = object()


def load_chapter(number, name):
    (path,) = (CODE / str(number)).glob(f"*-{name}.py")
    return run_path(str(path))


LAZY = load_chapter(1, "leniwe_formatowanie")
TRACE = load_chapter(2, "slad_odczytu")
NUMBER = load_chapter(3, "numeracja_odczytow")
REPORT = load_chapter(4, "raport_z_odczytow")
FLOW = load_chapter(5, "potok_ostrzezen")
DELEGATE = load_chapter(6, "delegowanie_rejestrow")
FILE = load_chapter(7, "plik_ostrzezen")
ERROR = load_chapter(8, "bledy_potoku")
PROJECT = load_chapter(9, "przeglad_rejestrow")

ROWS = ("INFO: start", "WARN: A", "INFO: odczyt", "WARN: A", "INFO: koniec")
PAYLOAD = "\n".join(ROWS) + "\n"


class Traced:
    def __init__(self, source):
        self.cursor = iter(source)
        self.trace = []

    def __iter__(self):
        self.trace.append("iter")
        return self

    def __next__(self):
        self.trace.append("next")
        return next(self.cursor)


def keep_warning(row):
    return row.startswith("WARN:")


class IterationTests(unittest.TestCase):
    def test_e01_record_once_and_render_when_requested(self):
        actions, rendered = [], []

        def calibration():
            actions.append("kalibracja")
            return 18, 24

        def render(value):
            rendered.append(value)
            return str(value)

        log = LAZY["record_calibration"](calibration)
        eager = LAZY["render_all"](log, render)
        source = Traced(log)
        lazy = LAZY["render_lazily"](source, render)
        self.assertEqual(rendered, [18, 24])
        self.assertEqual(source.trace, ["iter"])
        self.assertEqual(list(lazy), eager)
        self.assertEqual(rendered, [18, 24, 18, 24])
        self.assertEqual(actions, ["kalibracja"])

    def test_e02_equal_prefix_and_exact_work_counts(self):
        log = (18, 24)
        calls = []

        def render(value):
            calls.append(value)
            return str(value)

        eager = LAZY["render_all"](LAZY["replay"](log, 1000), render)
        self.assertEqual(len(calls), 2000)
        calls.clear()
        source = Traced(LAZY["replay"](log, 1000))
        result = LAZY["prefix"](LAZY["render_lazily"](source, render), 3)
        self.assertEqual(result, eager[:3])
        self.assertEqual(calls, [18, 24, 18])
        self.assertEqual(source.trace.count("next"), 3)
        self.assertEqual(next(source), 24)

    def test_e02_limits_and_independent_replays(self):
        for limit, error in ((-1, ValueError), (True, TypeError)):
            with self.subTest(limit=limit):
                source = Traced([18])
                with self.assertRaises(error):
                    LAZY["prefix"](source, limit)
                self.assertEqual(source.trace, [])
        source = Traced([18])
        self.assertEqual(LAZY["prefix"](source, 0), [])
        self.assertNotIn("next", source.trace)
        for _ in range(2):
            self.assertEqual(list(LAZY["replay"]((18, 24), 2)), [18, 24, 18, 24])

    def test_iterator_defaults_and_callable_sentinel(self):
        cursor = iter([None, 0])
        self.assertIsNone(next(cursor, OUTSIDE))
        self.assertEqual(next(cursor, OUTSIDE), 0)
        self.assertIs(next(cursor, OUTSIDE), OUTSIDE)
        blocks = iter([b"A", b"B", b"", b"C"])
        self.assertEqual(list(iter(blocks.__next__, b"")), [b"A", b"B"])
        self.assertEqual(next(blocks), b"C")

    def test_e03_generator_defers_even_iter_and_matches_map(self):
        source = Traced([1, 2])
        trace = []
        review = TRACE["format_readings"](source, str, trace)
        self.assertEqual(source.trace, [])
        self.assertEqual(trace, [])
        self.assertEqual(list(review), list(map(str, [1, 2])))
        self.assertEqual(source.trace, ["iter", "next", "next", "next"])
        self.assertEqual(list(TRACE["format_readings"]([1, 2], str, [])), ["1", "2"])

    def test_e04_trace_and_exact_limit(self):
        trace = []
        review = TRACE["format_readings"]([1, 2], str, trace)
        self.assertEqual(list(islice(review, 2)), ["1", "2"])
        self.assertEqual(trace, ["przed 1", "yield 1", "wznowienie 1", "przed 2", "yield 2"])
        self.assertEqual(getgeneratorstate(review), "GEN_SUSPENDED")
        with self.assertRaises(StopIteration):
            next(review)
        self.assertEqual(trace[-2:], ["wznowienie 2", "koniec"])
        self.assertEqual(getgeneratorstate(review), "GEN_CLOSED")

    def test_e04_empty_and_formatter_failure(self):
        trace = []
        self.assertEqual(list(TRACE["format_readings"]([], str, trace)), [])
        self.assertEqual(trace, ["koniec"])

        def render(value):
            if value == 2:
                raise ValueError("wadliwy odczyt")
            return str(value)

        trace = []
        review = TRACE["format_readings"]([1, 2], render, trace)
        self.assertEqual(next(review), "1")
        with self.assertRaisesRegex(ValueError, "wadliwy"):
            next(review)
        self.assertEqual(trace[-2:], ["wznowienie 1", "przed 2"])
        self.assertEqual(getgeneratorstate(review), "GEN_CLOSED")

    def test_stop_iteration_from_generator_body_is_runtime_error(self):
        def wrong():
            next(iter(()))
            yield 1

        with self.assertRaises(RuntimeError) as failure:
            next(wrong())
        self.assertIsInstance(failure.exception.__cause__, StopIteration)

    def test_e04_empty_render_is_data(self):
        trace = []
        values = TRACE["format_readings"]([0, 1], lambda i: str(i) if i else "", trace)
        self.assertEqual(list(values), ["", "1"])
        self.assertEqual(trace[-1], "koniec")

    def test_e05_all_four_states_and_empty(self):
        states = []

        def source():
            states.append(getgeneratorstate(review))
            yield 18

        review = NUMBER["numbered"](source())
        self.assertEqual(getgeneratorstate(review), "GEN_CREATED")
        self.assertEqual(list(islice(review, 0)), [])
        self.assertEqual(getgeneratorstate(review), "GEN_CREATED")
        self.assertEqual(next(review), (1, 18))
        self.assertEqual(states, ["GEN_RUNNING"])
        self.assertEqual(getgeneratorstate(review), "GEN_SUSPENDED")
        self.assertEqual(list(review), [])
        self.assertEqual(getgeneratorstate(review), "GEN_CLOSED")
        empty = NUMBER["numbered"]([])
        self.assertEqual(list(empty), [])
        self.assertEqual(getgeneratorstate(empty), "GEN_CLOSED")

    def test_e06_distinct_cursors_shared_cursor_and_alias(self):
        log = (18, 24)
        a, b = NUMBER["numbered"](log), NUMBER["numbered"](log)
        self.assertIsNot(a, b)
        self.assertEqual((next(a), next(b)), ((1, 18), (1, 18)))
        alias = a
        self.assertIs(a, alias)
        self.assertEqual(next(alias), (2, 24))
        self.assertEqual(list(a), [])
        shared = iter(log)
        a, b = NUMBER["numbered"](shared), NUMBER["numbered"](shared)
        self.assertEqual((next(a), next(b)), ((1, 18), (1, 24)))
        self.assertEqual(list(a), [])
        self.assertEqual(list(b), [])

    def test_e06_false_values_keep_their_numbers(self):
        result = list(NUMBER["numbered"]([0, "", 3]))
        self.assertEqual(result, [(1, 0), (2, ""), (3, 3)])

    def test_e07_two_passes_and_remaining_values(self):
        self.assertEqual(REPORT["twice"]([18, 24, 18]), (3, 18))
        cursor = (value for value in (18, 24, 18))
        self.assertEqual(REPORT["twice"](cursor), (3, None))
        self.assertEqual(list(cursor), [])
        cursor = (value for value in (18, 24, 18))
        with self.assertRaises(TypeError):
            len(cursor)
        with self.assertRaises(TypeError):
            cursor[0]
        self.assertEqual(next(cursor), 18)
        self.assertEqual(list(cursor), [24, 18])

    def test_e08_equivalent_reports_and_factory_contract(self):
        for values in ((), (18, 24, 18), (0, 24)):
            with self.subTest(values=values):
                calls = []

                def factory():
                    calls.append("nowy przebieg")
                    return iter(values)

                expected = len(values), next(iter(values), None)
                self.assertEqual(REPORT["materialized"](iter(values)), expected)
                self.assertEqual(REPORT["single_pass"](iter(values)), expected)
                self.assertEqual(REPORT["from_factory"](factory), expected)
                self.assertEqual(len(calls), 2)
        shared = iter([18, 24, 18])
        self.assertEqual(REPORT["from_factory"](lambda: shared), (3, None))

    def test_e08_snapshot_and_changed_factory_source(self):
        record = {"value": 18}
        source = [record]
        saved = list(iter(source))
        source.append({"value": 24})
        record["value"] = 20
        self.assertEqual(saved, [{"value": 20}])
        views = iter([(18, 24), (99,)])
        self.assertEqual(REPORT["from_factory"](lambda: iter(next(views))), (2, 99))

    def test_e08_second_cursor_reads_just_one(self):
        cursors = [Traced([10, 20]) for _ in range(2)]
        source = iter(cursors)
        self.assertEqual(REPORT["from_factory"](lambda: next(source)), (2, 10))
        self.assertEqual(cursors[1].trace.count("next"), 1)

    def test_tee_retains_unread_prefix_for_second_reader(self):
        source = Traced([18, 24, 18])
        a, b = tee(source)
        self.assertEqual(list(a), [18, 24, 18])
        reads = source.trace.count("next")
        self.assertEqual(next(b), 18)
        self.assertEqual(source.trace.count("next"), reads)
        self.assertEqual(list(b), [24, 18])


class PipelineTests(unittest.TestCase):
    def counted(self):
        source = Traced(ROWS)
        work = [0, 0]

        def keep(value):
            work[0] += 1
            return keep_warning(value)

        def render(value):
            work[1] += 1
            return value.lower()

        return source, work, keep, render

    def test_e09_preserves_order_duplicates_and_predicate(self):
        result = FLOW["warning_stream"](ROWS, keep_warning, str.lower)
        self.assertEqual(list(result), ["warn: a", "warn: a"])
        result = FLOW["warning_stream"](ROWS, lambda row: row.startswith("ERROR:"), str.lower)
        self.assertEqual(list(result), [])
        result = FLOW["warning_stream"](ROWS, lambda row: "odczyt" in row, str.upper)
        self.assertEqual(list(result), ["INFO: ODCZYT"])

    def test_e10_counts_then_resumes_same_pipeline(self):
        source, work, keep, render = self.counted()
        items = FLOW["eager_warnings"](source, keep, render)
        self.assertEqual((source.trace.count("next") - 1, *work), (5, 5, 2))
        source, work, keep, render = self.counted()
        stream = FLOW["warning_stream"](source, keep, render)
        self.assertEqual(next(stream), items[0])
        self.assertEqual((source.trace.count("next"), *work), (2, 2, 1))
        self.assertEqual(next(stream), items[1])
        self.assertEqual((source.trace.count("next"), *work), (4, 4, 2))
        self.assertEqual(list(stream), [])

    def test_e10_zero_short_and_infinite_sources(self):
        source, work, keep, render = self.counted()
        self.assertEqual(FLOW["first_warnings"](source, keep, render, 0), [])
        self.assertEqual((source.trace, work), ([], [0, 0]))
        self.assertEqual(FLOW["first_warnings"](ROWS, keep, render, 4), ["warn: a", "warn: a"])
        result = FLOW["first_warnings"](count(), lambda x: x % 3 == 0, str, 3)
        self.assertEqual(result, ["0", "3", "6"])

    def test_groupby_pairwise_takewhile_and_short_circuit(self):
        groups = [(key, list(group)) for key, group in groupby("AABA")]
        self.assertEqual(groups, [("A", ["A", "A"]), ("B", ["B"]), ("A", ["A"])])
        self.assertEqual(list(pairwise([18, 24, 18])), [(18, 24), (24, 18)])
        source = iter([1, 2, 0, 3])
        self.assertEqual(list(takewhile(bool, source)), [1, 2])
        self.assertEqual(next(source), 3)
        source = iter([0, 2, 3])
        self.assertTrue(any(source))
        self.assertEqual(next(source), 3)
        source = iter([2, 0, 3])
        self.assertFalse(all(source))
        self.assertEqual(next(source), 3)

    def test_e09_eager_order(self):
        records = ["WARN: B", "INFO", "WARN: A"]
        result = FLOW["eager_warnings"](records, keep_warning, str)
        self.assertEqual(result, ["WARN: B", "WARN: A"])

    def test_e10_limit_is_an_integer_but_not_a_boolean(self):
        with self.assertRaises(TypeError):
            FLOW["first_warnings"]([1], bool, str, True)

    def test_e10_first_warnings_leaves_the_next_match(self):
        cursor = iter([1, 2])
        self.assertEqual(FLOW["first_warnings"](cursor, bool, str, 1), ["1"])
        self.assertEqual(next(cursor), 2)

    def test_expression_outer_iter_and_late_binding(self):
        source = Traced([1, 2])
        factor = 10
        converted = (value * factor for value in source)
        self.assertEqual(source.trace, ["iter"])
        factor = 100
        self.assertEqual(list(converted), [100, 200])


class DelegationTests(unittest.TestCase):
    def reading(self, value):
        return DELEGATE["Reading"](value)

    def test_e11_open_second_only_when_first_is_exhausted(self):
        marks = []

        def factory(name, values):
            def opened():
                marks.append(name)
                return DELEGATE["inspect_log"](map(self.reading, values))

            return opened

        stream = DELEGATE["inspect_all"]([factory("A", (18, 18)), factory("B", (24, 18))])
        self.assertEqual(marks, [])
        self.assertEqual([next(stream), next(stream)], [self.reading(18)] * 2)
        self.assertEqual(marks, ["A"])
        self.assertEqual(next(stream), self.reading(24))
        self.assertEqual(marks, ["A", "B"])
        self.assertEqual(next(stream), self.reading(18))
        with self.assertRaises(StopIteration) as done:
            next(stream)
        self.assertEqual(done.exception.value, 4)

    def test_e11_shared_cursor_is_not_replayed(self):
        observations = iter(map(self.reading, (18, 24)))

        def factory():
            return DELEGATE["inspect_log"](observations)

        self.assertEqual(list(DELEGATE["inspect_all"]([factory, factory])), [self.reading(18), self.reading(24)])

    def test_e12_empty_and_zero_summary(self):
        stream = DELEGATE["inspect_all"]([lambda: DELEGATE["inspect_log"]([])])
        with self.assertRaises(StopIteration) as done:
            next(stream)
        self.assertEqual(done.exception.value, 0)

    def test_e12_close_and_failure_leave_second_unopened(self):
        for closing in (True, False):
            with self.subTest(closing=closing):
                marks = []

                def child():
                    try:
                        yield self.reading(18)
                        raise ValueError("uszkodzone źródło")
                    finally:
                        marks.append("finally")

                def later():
                    self.fail("Drugie źródło nie powinno być otwarte")

                stream = DELEGATE["inspect_all"]([child, later])
                next(stream)
                if closing:
                    self.assertIsNone(stream.close())
                else:
                    with self.assertRaisesRegex(ValueError, "uszkodzone"):
                        next(stream)
                self.assertEqual(marks, ["finally"])

    def test_e12_send_throw_and_close_value(self):
        def relay():
            return (yield from DELEGATE["calibrator"]())

        initial = relay()
        try:
            with self.assertRaises(TypeError):
                initial.send(5)
            self.assertEqual(initial.send(None), 0)
            self.assertEqual(initial.send(5), 5)
            self.assertEqual(initial.throw(ValueError("zerowanie")), 0)
            self.assertEqual(initial.send(7), 7)
        finally:
            self.assertIsNone(initial.close())
        direct = DELEGATE["calibrator"]()
        next(direct)
        direct.send(9)
        self.assertEqual(direct.close(), 9)

    def test_e12_adjustment_is_cumulative(self):
        g = DELEGATE["calibrator"]()
        self.addCleanup(g.close)
        self.assertEqual(next(g), 0)
        self.assertEqual(g.send(2), 2)
        self.assertEqual(g.send(3), 5)

    def test_e12_only_value_error_resets(self):
        g = DELEGATE["calibrator"]()
        self.addCleanup(g.close)
        next(g)
        with self.assertRaises(TypeError):
            g.throw(TypeError("inna przyczyna"))

    def test_e11_inspect_log_reads_on_demand(self):
        first, second = map(DELEGATE["Reading"], [11, 12])
        cursor = iter([first, second])
        g = DELEGATE["inspect_log"](cursor)
        self.addCleanup(g.close)
        self.assertEqual(next(g), first)
        self.assertEqual(next(cursor), second)

    def test_yield_during_close_is_a_runtime_error(self):
        def wrong():
            try:
                yield 1
            except GeneratorExit:
                yield 2

        generator = wrong()
        next(generator)
        with self.assertRaisesRegex(RuntimeError, "GeneratorExit"):
            generator.close()
        generator.close()


class FileFixture:
    def setUp(self):
        folder = self.enterContext(TemporaryDirectory())
        self.path = Path(folder) / "czujnik.txt"
        self.path.write_text(PAYLOAD, encoding="utf-8")
        self.handles = []

    def open(self, path):
        handle = path.open(encoding="utf-8")
        self.handles.append(handle)
        return handle

class FileTests(FileFixture, unittest.TestCase):
    def test_e13_first_read_release_and_original_bytes(self):
        payload = b"  value  \r\n\r\nlast"
        self.path.write_bytes(payload)
        stream = FILE["iter_lines"](self.path, self.open)
        self.assertEqual(self.handles, [])
        self.assertEqual(next(stream), "  value  ")
        self.assertFalse(self.handles[0].closed)
        self.assertEqual(list(stream), ["", "last"])
        self.assertTrue(self.handles[0].closed)
        self.assertEqual(self.path.read_bytes(), payload)

    def test_e13_bad_file_and_encoding_appear_on_pull(self):
        with self.assertRaises(FileNotFoundError):
            next(FILE["iter_lines"](self.path.with_name("brak"), self.open))
        self.path.write_bytes(b"\xff")
        with self.assertRaises(UnicodeDecodeError):
            next(FILE["iter_lines"](self.path, self.open))
        self.assertTrue(self.handles[0].closed)

    def test_e13_warning_prefix_and_spaces(self):
        lines = ["INFO: WARN: A", "WARNING: B", "WARN: C "]
        self.assertEqual(list(FILE["iter_warnings"](lines)), ["WARN: C "])

    def test_e14_break_needs_explicit_close(self):
        with FILE["open_warning_review"](self.path, self.open) as review:
            for warning in review:
                self.assertEqual(warning, "WARN: A")
                break
            self.assertFalse(self.handles[0].closed)
        self.assertTrue(self.handles[0].closed)
        self.assertEqual(getgeneratorstate(review), "GEN_CLOSED")

    def test_e14_zero_consumer_failure_and_reopening(self):
        with FILE["open_warning_review"](self.path, self.open) as review:
            self.assertEqual(list(islice(review, 0)), [])
        self.assertEqual(self.handles, [])
        with self.assertRaisesRegex(ValueError, "odbiorca"):
            with FILE["open_warning_review"](self.path, self.open) as review:
                next(review)
                raise ValueError("odbiorca")
        self.assertTrue(self.handles[0].closed)
        with FILE["open_warning_review"](self.path, self.open) as review:
            self.assertEqual(list(review), ["WARN: A", "WARN: A"])
            self.assertTrue(self.handles[1].closed)
        self.assertEqual(self.path.read_text(encoding="utf-8"), PAYLOAD)


class FailureTests(unittest.TestCase):
    def test_e15_second_format_error_is_after_first_success(self):
        calls = []

        def render(row):
            calls.append(row)
            if len(calls) == 2:
                raise ValueError("format liczbowy")
            return row

        stream = ERROR["diagnosed_review"](ROWS, keep_warning, render)
        self.assertEqual(list(islice(stream, 1)), ["WARN: A"])
        self.assertEqual(calls, ["WARN: A"])
        with self.assertRaises(ERROR["StageError"]) as failure:
            next(stream)
        exc = failure.exception
        self.assertEqual((exc.stage, exc.attempt), ("format", 2))
        self.assertIsInstance(exc.__cause__, ValueError)
        self.assertEqual(list(stream), [])

    def test_e15_live_snapshot_and_effects(self):
        live = [18, 24]
        snapshot = tuple(live)
        effects = []

        def render(value):
            effects.append(value)
            return value

        stream = ERROR["diagnosed_review"](live, lambda x: True, render)
        self.assertEqual(next(stream), 18)
        live[1] = 99
        self.assertEqual(next(stream), 99)
        stream.close()
        self.assertEqual(snapshot, (18, 24))
        self.assertEqual(effects, [18, 99])

    def test_e16_predicate_accepts_zero(self):
        self.assertEqual(list(ERROR["selected"]([0], lambda _: True)), [0])

    def test_e16_preserve_iterator_construction_error(self):
        failure = ERROR["StageError"]("źródło", 4)

        class Broken:
            def __iter__(self):
                raise failure

        with self.assertRaises(ERROR["StageError"]) as caught:
            next(ERROR["guard_stage"]("filtr", Broken()))
        self.assertIs(caught.exception, failure)

    def test_e16_error_in_iter_and_error_in_next(self):
        class BrokenIter:
            def __iter__(self):
                raise TypeError("brak iteratora")

        def broken_next():
            yield "WARN: A"
            raise OSError("błąd wejścia")

        for source, attempt, cause in ((BrokenIter(), 0, TypeError), (broken_next(), 2, OSError)):
            with self.subTest(attempt=attempt):
                stream = ERROR["diagnosed_review"](source, keep_warning, str)
                if attempt:
                    next(stream)
                with self.assertRaises(ERROR["StageError"]) as failure:
                    next(stream)
                exc = failure.exception
                self.assertEqual((exc.stage, exc.attempt), ("wejście", attempt))
                self.assertIsInstance(exc.__cause__, cause)

    def test_e16_filter_and_existing_stage_error(self):
        earlier = ERROR["StageError"]("inne źródło", 8)

        def failing_test(row):
            raise ZeroDivisionError("filtr")

        def earlier_failure(row):
            raise earlier

        for predicate, stage, cause in (
            (failing_test, "filtr", ZeroDivisionError), (earlier_failure, "inne źródło", type(None))
        ):
            with self.subTest(stage=stage):
                stream = ERROR["diagnosed_review"](ROWS, predicate, str)
                with self.assertRaises(ERROR["StageError"]) as failure:
                    next(stream)
                self.assertEqual(failure.exception.stage, stage)
                self.assertIsInstance(failure.exception.__cause__, cause)
                if predicate is earlier_failure:
                    self.assertIs(failure.exception, earlier)

    def test_e16_interrupt_consumer_and_normal_end(self):
        def interrupted():
            raise KeyboardInterrupt
            yield

        with self.assertRaises(KeyboardInterrupt):
            next(ERROR["diagnosed_review"](interrupted(), keep_warning, str))
        stream = ERROR["diagnosed_review"](ROWS, keep_warning, str)
        with self.assertRaises(ValueError):
            for _ in stream:
                raise ValueError("odbiorca")
        self.assertEqual(next(stream), "WARN: A")
        stream.close()
        self.assertEqual(list(ERROR["diagnosed_review"]([], keep_warning, str)), [])


class ProjectTests(FileFixture, unittest.TestCase):
    def test_e17_order_duplicate_and_line_provenance(self):
        event = PROJECT["Event"]
        first = [event("A", 3, "WARN: A"), event("A", 4, "INFO: test")]
        preview = PROJECT["preview"](first, self.path, 10, opener=self.open)
        self.assertEqual(
            preview.items,
            ("A:3 WARN: A", f"{self.path}:2 WARN: A", f"{self.path}:4 WARN: A"),
        )
        self.assertEqual(preview.status, "exhausted")
        self.assertTrue(self.handles[0].closed)

    def test_e17_no_extra_next_and_no_open_when_prefix_suffices(self):
        def first():
            yield PROJECT["Event"]("A", 1, "WARN: A")
            self.fail("Nadmiarowe pobranie z pierwszego źródła")

        result = PROJECT["preview"](first(), self.path, 1, opener=self.open)
        self.assertEqual((result.items, result.status), (("A:1 WARN: A",), "limit"))
        self.assertEqual(self.handles, [])

    def test_e17_file_prefix_and_spaces(self):
        data = "INFO: WARN: A\nWARNING: B\n WARN: C\nWARN: D \n"
        result = PROJECT["preview"](
            [], Path("f"), 4, opener=lambda _: StringIO(data)
        )
        self.assertEqual(result.items, ("f:4 WARN: D ",))
        self.assertEqual(result.status, "exhausted")

    def test_e17_preview_keeps_order_and_calls_once(self):
        events = [
            PROJECT["Event"]("r", n, "WARN: " + v)
            for n, v in enumerate("BA", 1)
        ]
        selected, formatted = [], []

        def keep(event):
            selected.append(event)
            return True

        def render(event):
            formatted.append(event)
            return event.text

        result = PROJECT["preview"](
            events, Path("f"), 2, keep=keep, format_event=render
        )
        self.assertEqual(result.items, ("WARN: B", "WARN: A"))
        self.assertEqual(selected, events)
        self.assertEqual(formatted, events)

    def test_e18_no_second_file_read(self):

        class OneLine(StringIO):
            def __next__(self):
                if self.tell():
                    raise AssertionError("dodatkowy odczyt")
                return super().__next__()

        stream = OneLine("WARN: A\nWARN: B\n")
        result = PROJECT["preview"]([], Path("f"), 1, opener=lambda _: stream)
        self.assertEqual(result.items, ("f:1 WARN: A",))
        self.assertTrue(stream.closed)

    def test_e18_exact_limit_is_not_exhaustion_and_file_closes(self):
        for limit, status in ((1, "limit"), (2, "limit"), (3, "exhausted")):
            with self.subTest(limit=limit):
                result = PROJECT["preview"]([], self.path, limit, opener=self.open)
                self.assertEqual(len(result.items), min(limit, 2))
                self.assertEqual(result.status, status)
                self.assertTrue(self.handles[-1].closed)

    def test_e18_zero_invalid_and_empty_sources(self):
        source = Traced([])
        self.assertEqual(PROJECT["preview"](source, self.path, 0, opener=self.open).status, "limit")
        for invalid, error in ((-1, ValueError), (False, TypeError), (0.0, TypeError)):
            with self.subTest(invalid=invalid):
                with self.assertRaises(error):
                    PROJECT["preview"](source, self.path, invalid, opener=self.open)
        self.assertEqual(source.trace, [])
        self.assertEqual(self.handles, [])
        self.path.write_text("", encoding="utf-8")
        self.assertEqual(PROJECT["preview"]([], self.path, 1).status, "exhausted")

    def test_e18_errors_preserve_cause_and_close_owned_file(self):
        def broken(event):
            raise ValueError("niepoprawny odczyt")

        for name, argument, location in (
            ("filtr", "keep", 1), ("format", "format_event", 2)
        ):
            with self.subTest(name=name):
                with self.assertRaises(PROJECT["ReviewError"]) as failure:
                    PROJECT["preview"]([], self.path, 2, opener=self.open, **{argument: broken})
                self.assertEqual((failure.exception.operation, failure.exception.line), (name, location))
                self.assertEqual(failure.exception.source, str(self.path))
                self.assertIsInstance(failure.exception.__cause__, ValueError)
                self.assertTrue(self.handles[-1].closed)

        self.path.write_bytes(b"\xff")
        with self.assertRaises(PROJECT["ReviewError"]) as failure:
            PROJECT["preview"]([], self.path, 2, opener=self.open)
        self.assertEqual((failure.exception.operation, failure.exception.line), ("odczyt", None))
        self.assertIsInstance(failure.exception.__cause__, UnicodeDecodeError)
        self.assertTrue(self.handles[-1].closed)

        with self.assertRaises(PROJECT["ReviewError"]) as failure:
            PROJECT["preview"]([], self.path.with_name("brak"), 2, opener=self.open)
        self.assertIsInstance(failure.exception.__cause__, FileNotFoundError)

    def test_e18_borrowed_generator_stays_open_and_its_error_has_context(self):
        marks = []

        def first():
            try:
                yield PROJECT["Event"]("A", 1, "WARN: A")
                raise OSError("pożyczone źródło")
            finally:
                marks.append("zamknięty")

        source = first()
        try:
            PROJECT["preview"](source, self.path, 1, opener=self.open)
            self.assertEqual(getgeneratorstate(source), "GEN_SUSPENDED")
            self.assertEqual(marks, [])
            with self.assertRaises(PROJECT["ReviewError"]) as failure:
                PROJECT["preview"](source, self.path, 1, opener=self.open)
            self.assertEqual(failure.exception.operation, "wejście")
            self.assertIsInstance(failure.exception.__cause__, OSError)
            self.assertEqual(marks, ["zamknięty"])
            self.assertEqual(self.handles, [])
        finally:
            source.close()


class VersionTests(unittest.TestCase):
    def test_batched_strict_reports_incomplete_later(self):
        chunks = batched([1, 2, 3], 2, strict=True)
        self.assertEqual(next(chunks), (1, 2))
        with self.assertRaises(ValueError):
            next(chunks)

    def test_map_strict_and_zip_equivalent(self):
        def add(a, b):
            return a + b

        parts = (1, 2), (10,)
        if version_info[:2] >= (3, 14):
            stream = map(add, *parts, strict=True)
        else:
            stream = (add(*pair) for pair in zip(*parts, strict=True))
            with self.assertRaises(TypeError):
                map(add, *parts, strict=True)
        self.assertEqual(next(stream), 11)
        with self.assertRaises(ValueError):
            next(stream)

    def test_unpacking_pulls_the_next_portion_only_when_needed(self):
        portions_read = []

        def portions():
            for n in (1, 2):
                portions_read.append(n)
                yield (n, n)

        if version_info[:2] >= (3, 15):
            review = eval("(*part for part in portions())", {"portions": portions})
        else:
            with self.assertRaises(SyntaxError):
                compile("(*part for part in portions())", "<test>", "eval")
            review = (item for part in portions() for item in part)
        self.assertEqual(list(islice(review, 2)), [1, 1])
        self.assertEqual(portions_read, [1])
        self.assertEqual(list(review), [2, 2])
        self.assertEqual(portions_read, [1, 2])

    def test_context_decorator_generator_and_portable_with(self):
        trace = []

        @contextmanager
        def scope():
            trace.append("otwarcie")
            try:
                yield
            finally:
                trace.append("zamknięcie")

        @scope()
        def decorated():
            trace.append("ciało")
            yield 18

        decorated_review = decorated()
        if version_info[:2] >= (3, 15):
            self.assertEqual(trace, [])
            self.assertEqual(list(decorated_review), [18])
            self.assertEqual(trace, ["otwarcie", "ciało", "zamknięcie"])
        else:
            self.assertEqual(trace, ["otwarcie", "zamknięcie"])
            self.assertEqual(list(decorated_review), [18])
            self.assertEqual(trace, ["otwarcie", "zamknięcie", "ciało"])

        def portable():
            with scope():
                yield 18

        trace.clear()
        self.assertEqual(list(portable()), [18])
        self.assertEqual(trace, ["otwarcie", "zamknięcie"])

    def test_itertools_copy_removal(self):
        source = count(10)
        if version_info[:2] >= (3, 14):
            with self.assertRaises(TypeError):
                copy(source)
        else:
            with self.assertWarns(DeprecationWarning):
                self.assertEqual(next(copy(source)), 10)
        self.assertEqual(next(source), 10)

    def test_deprecated_throw_and_single_argument(self):
        def receiver():
            try:
                yield 1
            except ValueError:
                yield 2

        old = receiver()
        next(old)
        with self.assertWarns(DeprecationWarning):
            self.assertEqual(old.throw(ValueError, ValueError(), None), 2)
        old.close()
        new = receiver()
        next(new)
        with warnings.catch_warnings(record=True) as events:
            warnings.simplefilter("always")
            self.assertEqual(new.throw(ValueError()), 2)
        self.assertEqual(events, [])
        new.close()


if __name__ == "__main__":
    unittest.main()
