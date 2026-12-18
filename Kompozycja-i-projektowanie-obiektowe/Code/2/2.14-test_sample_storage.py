from unittest.mock import Mock

import pytest

from sample_storage import Sample, SampleStore, consume


def test_equal_objects_are_not_interchangeable():
    store = SampleStore()
    owned, foreign = Sample("K-1", 42), Sample("K-1", 42)
    store.add(owned)
    assert foreign == owned and foreign is not owned
    assert not store.contains(foreign)
    effect = Mock()
    with pytest.raises(ValueError, match="egzemplarza"):
        consume(store, foreign, effect)
    effect.assert_not_called()
    assert store.snapshot()[0] is owned


def test_one_occurrence_is_removed_and_the_snapshot_is_shallow():
    store = SampleStore()
    item = Sample("K-1", 42)
    store.add(item)
    store.add(item)
    old = store.snapshot()
    seen = []

    consume(store, item, seen.append)

    assert len(seen) == 1 and seen[0] is item
    assert len(old) == 2 and len(store.snapshot()) == 1
    assert old[1] is store.snapshot()[0] is item
    item.value = 43
    assert old[0].value == 43


def test_effect_precedes_removal_and_refusal_keeps_the_position():
    store = SampleStore()
    item = Sample("K-1", 42)
    store.add(item)

    def refuse(sample):
        assert store.contains(sample)
        raise ValueError("Błąd odczytu")

    with pytest.raises(ValueError, match="Błąd odczytu"):
        consume(store, item, refuse)
    assert store.snapshot()[0] is item


def test_store_isolation_allows_intentional_object_sharing():
    first, second = SampleStore(), SampleStore()
    item = Sample("K-1", 42)
    first.add(item)
    second.add(item)
    first.remove(item)
    assert first.snapshot() == ()
    assert second.snapshot()[0] is item


def test_consuming_the_second_of_two_equal_samples():
    first = Sample("K-1", 42)
    second = Sample("K-1", 42)
    store = SampleStore()
    store.add(first)
    store.add(second)
    seen = []

    consume(store, second, seen.append)

    assert len(seen) == 1 and seen[0] is second
    assert len(store.snapshot()) == 1
    assert store.snapshot()[0] is first
