import pytest


def fixed_calibration(raw):
    return raw + 2


class FixedCalibration:
    def __call__(self, raw):
        return fixed_calibration(raw)


class Calibrator:
    def __init__(self, correction=fixed_calibration):
        self.correction = correction

    def read(self, raw):
        if type(raw) is not int:
            raise TypeError("Odczyt musi być liczbą całkowitą")
        if raw < 0:
            raise ValueError("Odczyt nie może być ujemny")
        if raw == 0:
            return 0
        return self.correction(raw)


class AlternateCalibration:
    def __init__(self):
        self._index = 0

    def __call__(self, raw):
        offset = (2, 4)[self._index]
        self._index = 1 - self._index
        return raw + offset


@pytest.mark.parametrize("policy", [fixed_calibration, FixedCalibration()])
def test_function_and_stateless_object_satisfy_same_contract(policy):
    assert Calibrator(policy).read(40) == 42
    assert Calibrator(policy).read(0) == 0


def test_independent_state_and_zero_do_not_change_next_offset():
    first = Calibrator(AlternateCalibration())
    second = Calibrator(AlternateCalibration())
    assert [first.read(40), first.read(0), first.read(40)] == [42, 0, 44]
    assert [second.read(40), second.read(40)] == [42, 44]


def test_sharing_a_stateful_policy_shares_the_sequence():
    shared = AlternateCalibration()
    first, second = Calibrator(shared), Calibrator(shared)
    assert [first.read(40), second.read(40), first.read(40)] == [42, 44, 42]


@pytest.mark.parametrize("bad,error", [(True, TypeError), (-1, ValueError)])
def test_bad_input_leaves_the_next_decision_untouched(bad, error):
    calibrator = Calibrator(AlternateCalibration())
    with pytest.raises(error):
        calibrator.read(bad)
    assert calibrator.read(40) == 42
