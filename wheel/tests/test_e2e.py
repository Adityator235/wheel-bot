"""End-to-end: the wheel loop from price to a recorded order, offline."""

import numpy as np
import pandas as pd

from wheel import wheel
from wheel.broker import FakeBroker
from wheel.safety import Safety


def _px():
    idx = pd.bdate_range("2024-01-01", periods=10)
    return pd.Series(np.linspace(100, 103, 10), index=idx)


def test_flat_to_recorded_put(tmp_path):
    broker = FakeBroker()
    dry = wheel.decide(_px(), broker, Safety(), "2026-12-23",
                       dry_run=True, log_path=str(tmp_path / "w.log"))
    assert dry["action"] == "sell_put" and broker.orders == []

    live = wheel.decide(_px(), broker, Safety(), "2026-12-24",
                        dry_run=False, log_path=str(tmp_path / "w.log"))
    assert live["action"] == "sell_put"
    assert broker.orders == [("SPY", 103.0, "sell_put")]