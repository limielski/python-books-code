import asyncio
from functools import wraps
import importlib.util
from pathlib import Path
import sys
import unittest
from unittest.mock import call, patch


CODE = Path(__file__).resolve().parents[1]


def lesson(chapter, name):
    file = next((CODE / str(chapter)).glob(f"*-{name}.py"))
    spec = importlib.util.spec_from_file_location(name, file)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


sequential = lesson(1, "dwa_odczyty")
coroutine = lesson(2, "kontrolowane_zawieszenie")
ready_result = lesson(2, "gotowy_wynik")
start = lesson(4, "eager")
deadline_check = lesson(5, "zmiana_terminu")
loop = lesson(3, "granica_petli")
tasks = lesson(4, "kolejnosc_i_licznik")
clock = lesson(5, "budzet_czasu")
cancellation = lesson(6, "wlasnosc_anulowania")
streams = lesson(7, "kolejka_z_limitem")
resources = lesson(8, "zakres_polaczenia")
project = lesson(9, "sesja_pomiarowa")
network = lesson(9, "odczyt_lokalny")


def bounded(test):
    @wraps(test)
    async def with_watchdog(self):
        async with asyncio.timeout(5):
            await test(self)
    return with_watchdog


class SequentialTests(unittest.TestCase):
    def test_trace_and_order_of_calls(self):
        names = []
        self.assertEqual(sequential.sequential(["B", "A"], names.append), [
            ("B", "start"), ("B", "koniec"), ("A", "start"), ("A", "koniec"),
        ])
        self.assertEqual(names, ["B", "A"])

    def test_empty_plan_does_not_read(self):
        self.assertEqual(sequential.sequential([], self.fail), [])

    def test_calibration_passes_the_measured_reference(self):
        self.assertEqual(sequential.calibration(lambda: 4, lambda value: 17 - value), 13)

    def test_loop_owns_its_synch_entry(self):
        self.assertEqual(loop.run_once(), "A: 17")

    def test_runner_reuses_loop_and_context(self):
        async def running_loop():
            return asyncio.get_running_loop()

        with asyncio.Runner(loop_factory=asyncio.new_event_loop) as runner:
            self.assertIs(runner.run(running_loop()), runner.run(running_loop()))
            self.assertEqual(runner.run(loop.collect()), "A: 17")

    def test_names_validation_precedes_mapping(self):
        for names, unavailable in [
            (["A", "A"], []), ([""], []), ([" "], []), ([7], []),
            (["A"], ["B"]), (["A"], [None]),
        ]:
            with self.subTest(names=names, unavailable=unavailable):
                with self.assertRaises(ValueError):
                    project.validated_plan(names, unavailable)

    def test_plan_consumes_iterators_once_and_retains_order(self):
        self.assertEqual(project.validated_plan(iter(["B", "A"]), iter(["B"])),
                         (("B", "A"), {"B"}))


class AsyncTests(unittest.IsolatedAsyncioTestCase):
    @bounded
    async def test_ready_coroutine(self):
        self.assertEqual(await coroutine.ready_on_entry(), 17)

    @bounded
    async def test_pending_coroutine(self):
        self.assertEqual(await coroutine.controlled_suspension(), 17)

    @bounded
    async def test_waiting_for_a_ready_future_does_not_yield(self):
        stamp = ("obserwator",)
        self.assertEqual(await ready_result.observe(False), (17, (), stamp))
        self.assertEqual(await ready_result.observe(True), (17, stamp, stamp))

    @bounded
    async def test_context_is_restored_after_thread_returns(self):
        token = loop.station.set("C")
        try:
            self.assertEqual(await loop.compare_contexts(), ("B", "C"))
            self.assertEqual(loop.station.get(), "C")
        finally:
            loop.station.reset(token)

    @bounded
    async def test_snapshot_before_await_distinguishes_start_modes(self):
        running = asyncio.get_running_loop()
        previous = running.get_task_factory()
        for eager, before in [(False, ()), (True, ("start",))]:
            self.assertEqual(await start.observe(eager), (before, 7))
            self.assertIs(running.get_task_factory(), previous)

    @bounded
    async def test_rescheduled_deadline_requires_a_suspension(self):
        self.assertEqual(await deadline_check.trial(False), ("limit", True))
        self.assertEqual(await deadline_check.trial(True), ("odczyt", False))

    @bounded
    async def test_reuses_running_loop(self):
        self.assertEqual(await loop.inside_running_loop(), await loop.collect())

    @bounded
    async def test_to_thread_uses_context_from_task(self):
        token = loop.station.set("B")
        try:
            self.assertEqual(await loop.move_blocking_call(), "B")
        finally:
            loop.station.reset(token)

    @bounded
    async def test_cancelling_thread_waiter_does_not_stop_worker(self):
        from threading import Event

        event_loop = asyncio.get_running_loop()
        started, finished = asyncio.Event(), asyncio.Event()
        release = Event()

        def blocking():
            event_loop.call_soon_threadsafe(started.set)
            release.wait()
            event_loop.call_soon_threadsafe(finished.set)

        try:
            async with asyncio.TaskGroup() as group:
                task = group.create_task(asyncio.to_thread(blocking))
                await started.wait()
                task.cancel()
            self.assertTrue(task.cancelled())
            self.assertFalse(finished.is_set())
        finally:
            release.set()
        await finished.wait()

    @bounded
    async def test_completion_and_argument_order_differ(self):
        self.assertEqual(await tasks.read_all(["A", "B", "C"]), (["A", "B", "C"], [2, 1, 0]))

    @bounded
    async def test_empty_and_repeated_positions(self):
        self.assertEqual(await tasks.read_all([]), ([], []))
        self.assertEqual(await tasks.read_all(["A", "A"]), (["A", "A"], [1, 0]))

    @bounded
    async def test_race_and_lock(self):
        self.assertEqual(await tasks.count_two(False), 1)
        self.assertEqual(await tasks.count_two(True), 2)

    @bounded
    async def test_shared_time_limit_preserves_zero(self):
        async def ready():
            return 0

        async def pending():
            await asyncio.Event().wait()

        self.assertEqual(await clock.read_pair(ready, pending, 0), (
            clock.Report(clock.Status.READY, 0),
            clock.Report(clock.Status.DEADLINE, None),
        ))

    @bounded
    async def test_own_timeout_propagates(self):
        async def failed():
            raise TimeoutError("źródło")

        deadline = asyncio.get_running_loop().time() + 1
        with self.assertRaisesRegex(TimeoutError, "źródło"):
            await clock.read_at(failed, deadline)

    @bounded
    async def test_outer_cancellation_propagates_without_conversion(self):
        started = asyncio.Event()

        async def pending():
            started.set()
            await asyncio.Event().wait()

        deadline = asyncio.get_running_loop().time() + 30
        async with asyncio.TaskGroup() as group:
            task = group.create_task(clock.read_at(pending, deadline))
            await started.wait()
            task.cancel()
        self.assertTrue(task.cancelled())

    @bounded
    async def test_shield_separates_waiters_lifetime(self):
        release = asyncio.Event()

        async def work():
            await release.wait()
            return 17

        async with asyncio.TaskGroup() as group:
            task = group.create_task(work())
            with self.assertRaises(TimeoutError):
                async with asyncio.timeout(0):
                    await asyncio.shield(task)
            self.assertFalse(task.done())
            release.set()
            self.assertEqual(await task, 17)

    @bounded
    async def test_unshielded_wait_also_cancels_the_child(self):
        async with asyncio.TaskGroup() as group:
            task = group.create_task(asyncio.Event().wait())
            with self.assertRaises(TimeoutError):
                async with asyncio.timeout(0):
                    await task
        self.assertTrue(task.cancelled())

    @bounded
    async def test_cancel_requested_and_cleanup_received(self):
        self.assertEqual(await cancellation.requested_cancel(), ["otwarto", "zamknięto"])

    @bounded
    async def test_failed_sibling_does_not_escape_cleanup(self):
        self.assertEqual(await cancellation.losing_sibling(),
                         (["otwarto", "zamknięto"], ["wadliwa próbka"], True))

    @bounded
    async def test_native_or_compatible_group_cancellation(self):
        expected = (["otwarto", "zamknięto"], True)
        self.assertEqual(await cancellation.early_group_exit(False), expected)
        if sys.version_info >= (3, 15):
            self.assertEqual(await cancellation.early_group_exit(True), expected)

    @bounded
    async def test_why_gather_leaves_sibling(self):
        started, release = asyncio.Event(), asyncio.Event()

        async def ready():
            started.set()
            await release.wait()
            return "OK"

        async def broken():
            await started.wait()
            raise ValueError("sprzęt")

        async with asyncio.TaskGroup() as group:
            sibling = group.create_task(ready())
            with self.assertRaises(ValueError):
                await asyncio.gather(sibling, broken())
            self.assertFalse(sibling.done())
            release.set()
            self.assertEqual(await sibling, "OK")

    @bounded
    async def test_queue_keeps_empty_values_and_fifo(self):
        self.assertEqual(await streams.collect(["A", "", "B"]), ["A", "", "B"])

    @bounded
    async def test_queue_finishes_empty_and_backpressures(self):
        self.assertEqual(await streams.collect([]), [])
        self.assertEqual(await streams.backpressure(), ("A", "B"))

    @bounded
    async def test_consumer_cancelled_if_producer_fails(self):
        def broken():
            yield "A"
            raise ValueError("źródło")

        with self.assertRaises(ExceptionGroup) as raised:
            await streams.collect(broken())
        self.assertTrue(any(isinstance(error, ValueError) for error in raised.exception.exceptions))

    @bounded
    async def test_successful_connections_close_in_reverse_order(self):
        trace = []
        self.assertEqual(await resources.open_many(["A", "B"], trace), ["A", "B"])
        self.assertEqual(trace, [
            ("A", "otwarto"), ("B", "otwarto"),
            ("B", "zamknięto"), ("A", "zamknięto"),
        ])

    @bounded
    async def test_failed_second_connection_closes_first(self):
        trace = []
        with self.assertRaises(OSError):
            await resources.open_many(["A", "B"], trace, unavailable="B")
        self.assertEqual(trace, [("A", "otwarto"), ("A", "zamknięto")])

    @bounded
    async def test_body_error_closes_handle_and_propagates(self):
        trace = []
        with self.assertRaises(ValueError):
            async with resources.connection("A", trace):
                raise ValueError
        self.assertEqual(trace, [("A", "otwarto"), ("A", "zamknięto")])

    @bounded
    async def test_second_cancellation_interrupts_awaited_cleanup(self):
        for twice, expected in (
            (False, [("A", "otwarto"), ("A", "zamknięto")]),
            (True, [("A", "otwarto")]),
        ):
            with self.subTest(twice=twice):
                trace = []
                self.assertTrue(await resources.cancelled_use(trace, twice=twice))
                self.assertEqual(trace, expected)

    @bounded
    async def test_empty_and_invalid_plan_do_not_open_session(self):
        trace = []
        self.assertEqual(await project.collect([], [], self.fail, trace), {})
        with self.assertRaises(ValueError):
            await project.collect(["A"], ["B"], self.fail, trace)
        self.assertEqual(trace, [])

    @bounded
    async def test_sessions_distinguish_zero_partial_and_all_missing(self):
        async def read(name):
            self.assertEqual(name, "A")
            return 0

        trace = []
        self.assertEqual(await project.collect(["A"], [], read, trace), {"A": project.Reading(0)})
        trace.clear()
        self.assertEqual(await project.collect(["B", "A"], ["B"], read, trace),
                         {"A": project.Reading(0), "B": project.Missing()})
        self.assertEqual(trace[0], "otwarcie")
        self.assertEqual(trace[-1], "zamknięcie")
        self.assertCountEqual(trace[1:-1], ["A: start", "A: koniec", "B: start", "B: koniec"])
        self.assertEqual(await project.collect(["B"], ["B"], self.fail, []), {"B": project.Missing()})

    @bounded
    async def test_failure_retains_cause_and_no_tasks_are_left(self):
        sibling_started = asyncio.Event()
        trace = []
        contexts = []
        running = asyncio.get_running_loop()
        previous = running.get_exception_handler()
        running.set_exception_handler(lambda _, context: contexts.append(context))
        before = asyncio.all_tasks()

        async def read(name):
            if name == "A":
                sibling_started.set()
                await asyncio.Event().wait()
            await sibling_started.wait()
            raise TimeoutError("błąd klienta")

        try:
            with self.assertRaises(ExceptionGroup) as raised:
                await project.collect(["A", "B"], [], read, trace)
            self.assertIsInstance(raised.exception.exceptions[0], TimeoutError)
            self.assertEqual(str(raised.exception.exceptions[0]), "błąd klienta")
            self.assertEqual(trace[0], "otwarcie")
            self.assertCountEqual(
                trace[1:-1], ["A: start", "A: koniec", "B: start", "B: koniec"]
            )
            for name in ("A", "B"):
                self.assertLess(trace.index(f"{name}: start"), trace.index(f"{name}: koniec"))
            self.assertEqual(trace[-1], "zamknięcie")
            self.assertEqual(asyncio.all_tasks(), before)
            await asyncio.sleep(0)
            self.assertEqual(contexts, [])
        finally:
            running.set_exception_handler(previous)

    @bounded
    async def test_main_performs_all_three_reads_even_when_optimized(self):
        partial = asyncio.IncompleteReadError(b"17", None)
        values = iter([b"17", partial, TimeoutError()])
        # Klient zwraca wyjątki jako dane. Lista side_effect rzucałaby je.
        def reply(*args, **kwargs):
            return next(values)

        with patch.object(network, "controlled_read", side_effect=reply) as read:
            with patch("builtins.print") as announce:
                await network.main()
        self.assertEqual(read.await_args_list, [
            call(b"17\n"), call(b"17"), call(b"17\n", expire=True),
        ])
        announce.assert_called_once()

    @bounded
    async def test_main_reports_no_success_when_one_read_is_wrong(self):
        for bad in range(3):
            values = [b"17", asyncio.IncompleteReadError(b"17", None), TimeoutError()]
            values[bad] = b"wrong"

            def reply(*args, **kwargs):
                return values.pop(0)

            with self.subTest(bad=bad):
                with patch.object(network, "controlled_read", side_effect=reply):
                    with patch("builtins.print") as announce:
                        with self.assertRaises(AssertionError):
                            await network.main()
                        announce.assert_not_called()

    @bounded
    async def test_loopback_complete_partial_and_timeout(self):
        self.assertEqual(await network.controlled_read(b"17\n"), b"17")
        partial = await network.controlled_read(b"17")
        self.assertIsInstance(partial, asyncio.IncompleteReadError)
        self.assertEqual(partial.partial, b"17")
        self.assertIsInstance(await network.controlled_read(b"17\n", expire=True), TimeoutError)


if __name__ == "__main__":
    unittest.main()
