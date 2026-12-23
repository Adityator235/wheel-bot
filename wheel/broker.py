"""Thin broker wrappers. The real Alpaca client is imported lazily so tests
and dry-runs never need the library or the network."""


class FakeBroker:
    """Records intended orders instead of sending them (tests + dry-run)."""

    def __init__(self):
        self.orders = []
        self.positions = {}

    def position(self, symbol):
        return self.positions.get(symbol, 0)

    def submit_option(self, symbol, strike, action, expiry):
        self.orders.append((symbol, strike, action, expiry))
        return {"status": "recorded", "symbol": symbol, "action": action}


class PaperBroker:
    # Thin wrapper around alpaca-py options. Verify method names against
    # docs.alpaca.markets before the first real run; paper=True hard-coded.
    def __init__(self, key, secret):
        from alpaca.trading.client import TradingClient
        self.client = TradingClient(key, secret, paper=True)

    def position(self, symbol):
        try:
            pos = self.client.get_open_position(symbol)
            return int(float(pos.qty))
        except Exception:
            return 0

    def submit_option(self, symbol, strike, action, expiry):
        # Options order shape varies; confirm against docs.alpaca.markets.
        raise NotImplementedError("wire to Alpaca options before real runs")