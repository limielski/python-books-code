from functools import partial
from unittest.mock import Mock

import pytest


def previous_choice(available, *, mode):
    if mode == "oszczędny":
        return min(available, 2)
    if mode == "dokładny":
        return min(available, 5)
    raise ValueError("Nieznany tryb")


def capped(available, *, limit):
    return min(available, limit)


class PowerController:
    def __init__(self, policy):
        self.policy = policy
        self.used = 0

    def select(self, available):
        if type(available) is not int:
            raise TypeError("Energia musi być liczbą całkowitą")
        if available < 0:
            raise ValueError("Energia nie może być ujemna")
        if available == 0:
            return 0
        proposed = self.policy(available)
        if type(proposed) is not int or not 0 <= proposed <= available:
            raise ValueError("Strategia przekroczyła kontrakt")
        return proposed

    def run(self, available):
        chosen = self.select(available)
        self.used += chosen
        return chosen


@pytest.mark.parametrize(("mode", "limit"), [("oszczędny", 2), ("dokładny", 5)])
def test_policy_preserves_initial_decisions(mode, limit):
    controller = PowerController(partial(capped, limit=limit))
    assert controller.select(3) == previous_choice(3, mode=mode)
    assert controller.used == 0


def test_can_replace_policy_on_the_same_controller():
    controller = PowerController(partial(capped, limit=2))
    assert controller.run(6) == 2
    controller.policy = partial(capped, limit=5)
    assert controller.run(6) == 5
    controller.policy = lambda available: available // 2
    assert controller.run(6) == 3
    assert controller.used == 10


def test_zero_and_invalid_input_do_not_call_policy():
    policy = Mock()
    controller = PowerController(policy)
    assert controller.run(0) == 0
    with pytest.raises(ValueError):
        controller.run(-1)
    with pytest.raises(TypeError):
        controller.run(True)
    policy.assert_not_called()
    assert controller.used == 0


@pytest.mark.parametrize("bad", [True, -1, 7])
def test_refusal_of_policy_result_does_not_record_power_use(bad):
    controller = PowerController(lambda _: bad)
    with pytest.raises(ValueError, match="kontrakt"):
        controller.run(6)
    assert controller.used == 0


def test_policy_can_choose_zero_when_energy_is_available():
    policy = Mock(return_value=0)
    controller = PowerController(policy)
    assert controller.run(6) == 0
    policy.assert_called_once_with(6)
    assert controller.used == 0
