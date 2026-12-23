"""The wheel-state guards block what they should, with a reason."""

from wheel.safety import Safety


def test_disallowed_symbol_blocked():
    ok, reason = Safety().check("QQQ", "sell_put", "d1", {})
    assert not ok and "allowed list" in reason


def test_put_only_when_flat():
    ok, reason = Safety().check("SPY", "sell_put", "d1", {"SPY": 100})
    assert not ok and "flat" in reason


def test_call_only_when_holding():
    ok, reason = Safety().check("SPY", "sell_call", "d1", {})
    assert not ok and "holding" in reason


def test_duplicate_blocked():
    s = Safety()
    ok1, _ = s.check("SPY", "sell_put", "d1", {})
    ok2, _ = s.check("SPY", "sell_put", "d1", {})
    assert ok1 and not ok2