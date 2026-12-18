import pytest

from numbered_storage import BoxAdapter, NumberedBox
from sample_storage import Sample, SampleStore, consume


@pytest.fixture(params=[SampleStore, lambda: BoxAdapter(NumberedBox())],
                ids=["list", "numbered"])
def store(request):
    return request.param()


def test_shared_contract_of_both_stores(store):
    sample, foreign = Sample("K-1", 42), Sample("K-1", 42)
    store.add(sample)
    store.add(sample)
    assert sample == foreign and sample is not foreign
    assert store.contains(sample)
    assert not store.contains(foreign)
    with pytest.raises(ValueError, match="egzemplarza"):
        store.remove(foreign)
    assert len(store.snapshot()) == 2
    assert all(item is sample for item in store.snapshot())

    effects = []
    consume(store, sample, effects.append)

    assert effects == [sample] and effects[0] is sample
    assert len(store.snapshot()) == 1 and store.snapshot()[0] is sample


def test_numbered_storage_uses_live_state_and_translates_refusal():
    box = NumberedBox()
    adapter = BoxAdapter(box)
    sample = Sample("K-1", 42)
    first = box.put(sample)
    second = box.put(sample)
    assert first != second and len(adapter.snapshot()) == 2

    adapter.remove(sample)

    assert box.entries() == ((second, sample),)
    with pytest.raises(ValueError) as caught:
        adapter.remove(Sample("K-1", 42))
    assert isinstance(caught.value.__cause__, KeyError)
    assert box.entries()[0][1] is sample
