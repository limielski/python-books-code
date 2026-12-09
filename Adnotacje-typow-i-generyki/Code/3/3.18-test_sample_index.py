from sample_index import find_group, first_measurement, group, snapshot
from sample_lookup import Sample


def test_snapshot_protects_structure_but_shares_elements():
    sample = Sample("X", 0)
    samples = [sample]
    initial = snapshot(samples)
    samples.append(Sample("Y", 60))
    sample.value = 42

    assert len(initial) == 1 and initial[0] is sample
    assert first_measurement(initial) == ("X", 42)
    assert first_measurement([]) is None


def test_group_preserves_duplicate_occurrences_and_order():
    first, equal = Sample("X", 42), Sample("X", 42)
    samples = [first, Sample("Y", 60), equal, first]
    index = group(samples)
    hits = find_group(index, "X")
    assert len(hits) == 3 and hits[0] is hits[2] is first
    assert hits[1] is equal and hits[1] is not first
    assert find_group(index, "brak") == ()

    first.name = "Z"
    assert find_group(index, "X")[0].name == "Z"
    assert find_group(index, "Z") == ()
    assert find_group(group(samples), "Z")[0] is first
