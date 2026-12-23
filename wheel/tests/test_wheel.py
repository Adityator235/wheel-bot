"""The loop: flat sells a put, holding sells a call; dry-run submits nothing."""

import numpy as np
import pandas as pd

from wheel import wheel
from wheel.broker import FakeBroker
from wheel.safety import Safety


def _px():
    idx = pd.bdate_range("2024-01-01", periods=10)
    return pd.Series(np.linspace(100, 103, 10), index=idx)


def test_flat_sells_put_dry_run(tmp_path):
    broker, safety = FakeBroker(), Safety()
    out = wheel.decide(_px(), broker, safety, "2026-12-23",
                       dry_run=True, log_path=str(tmp_path / "w.log"))
    assert broker.orders == []
    assert out["action"] == "sell_put"


def test_holding_sells_call(tmp_path):
    broker, safety = FakeBroker(), Safety()
    broker.positions["SPY"] = 100
    out = wheel.decide(_px(), broker, safety, "2026-12-23",
                       dry_run=False, log_path=str(tmp_path / "w.log"))
    assert out["action"] == "sell_call"