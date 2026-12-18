from unittest.mock import Mock

import pytest

from lowest_reading import (
    ListReadings, NumberedReadings, choose_by_representation, use_lowest,
)
from sample_storage import Sample


def test_access_to_private_representation_breaks_after_replacement():
    sample = Sample("K-1", 42)
    original, alternative = ListReadings(), NumberedReadings()
    original.add(sample)
    alternative.add(sample)
    assert choose_by_representation(original) is sample
    with pytest.raises(AttributeError):
        choose_by_representation(alternative)


@pytest.fixture(params=[ListReadings, NumberedReadings])
def store(request):
    return request.param()


def test_same_contract_for_empty_store_and_tie(store):
    action = Mock()
    assert use_lowest(store, action) is None
    action.assert_not_called()

    first, second = Sample("A", 42), Sample("A", 42)
    highest = Sample("H", 60)
    for sample in (highest, first, second):
        store.add(sample)

    assert use_lowest(store, action) is first
    action.assert_called_once()
    assert action.call_args.args[0] is first
    assert store.snapshot()[1] is second
    assert store.snapshot()[0] is highest


def test_refusal_retains_lowest_entry(store):
    sample = Sample("K-1", 42)
    store.add(sample)
    error = OSError("zapis niedostępny")
    with pytest.raises(OSError) as caught:
        use_lowest(store, Mock(side_effect=error))
    assert caught.value is error
    assert store.snapshot()[0] is sample


def test_ties_follow_arrival_order_even_for_different_names(store):
    highest = Sample("X", 45)
    first, second = Sample("B", 39), Sample("A", 39)
    for sample in (highest, first, second):
        store.add(sample)

    seen = []
    assert use_lowest(store, seen.append) is first
    assert use_lowest(store, seen.append) is second
    assert len(seen) == 2 and seen[0] is first and seen[1] is second
    assert store.snapshot() == (highest,)
