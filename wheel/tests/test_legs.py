"""Leg selection: puts at/below price, calls above."""

from wheel import legs


def test_put_strike_at_or_below():
    assert legs.put_strike(103) == 100


def test_call_strike_above():
    assert legs.call_strike(103) == 105