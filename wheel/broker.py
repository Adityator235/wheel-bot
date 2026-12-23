"""Thin broker wrappers. The real Alpaca client is imported lazily so tests
and dry-runs never need the library or the network."""


class FakeBroker:
    """Records intended orders instead of sending them (tests + dry-run)."""

    def __init__(self):
        self.orders = []
        self.positions = {}

    def position(self, symbol):
        return self.positions.get(symbol, 0)

    def submit_option(self, symbol, price, action):
        self.orders.append((symbol, price, action))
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

    def submit_option(self, symbol, price, action, days=7):
        # Fetch the real chain, pick one listed contract, and place a LIMIT
        # SELL order (day). Limit keeps the fill price sane on wide options.
        from alpaca.trading.enums import (ContractType, OrderSide, OrderType,
                                          TimeInForce)
        from alpaca.trading.requests import (GetOptionContractsRequest,
                                            LimitOrderRequest)
        from . import legs

        kind = "put" if action == "sell_put" else "call"
        # A single page returns one expiry; ask for a window so future
        # expirations come back and we can pick the nearest to target.
        from datetime import date as _d, timedelta as _td
        today = _d.today()
        req = GetOptionContractsRequest(
            underlying_symbols=[symbol],
            type=ContractType.PUT if kind == "put" else ContractType.CALL,
            expiration_date_gte=today + _td(days=2),
            expiration_date_lte=today + _td(days=30))
        resp = self.client.get_option_contracts(req)
        contracts = (resp.option_contracts if hasattr(resp, "option_contracts")
                     else resp.get("option_contracts", []))
        contract = legs.pick_contract(contracts, price, kind, days)
        if contract is None:
            raise RuntimeError("no tradable contract found")

        limit = round(float(contract.close_price), 2) if contract.close_price else 0.5
        order = LimitOrderRequest(
            symbol=contract.symbol, qty=100, side=OrderSide.SELL,
            type=OrderType.LIMIT, time_in_force=TimeInForce.DAY,
            limit_price=limit)
        return self.client.submit_order(order)