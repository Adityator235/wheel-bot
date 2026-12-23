"""Leg selection: puts at/below price, calls above."""

from wheel import legs


def test_put_strike_at_or_below():
    assert legs.put_strike(103) == 100


def test_call_strike_above():
    assert legs.call_strike(103) == 105


def test_pick_contract_put_nearest_below():
    from datetime import date, timedelta
    from types import SimpleNamespace

    exp = date.today() + timedelta(days=7)
    contracts = [SimpleNamespace(type=SimpleNamespace(name="PUT"), tradable=True,
                                 expiration_date=exp, strike_price=s)
                 for s in (95.0, 100.0, 105.0)]
    pick = legs.pick_contract(contracts, 103, "put")
    assert pick.strike_price == 100.0