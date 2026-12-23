"""The guard rails: allowed symbols, wheel-state sanity, duplicate-order stop.

The wheel is self-consistent: you sell a cash-secured put only when flat, and
a covered call only when holding shares. Each rule returns (ok, reason) so the
log can say *why* we stopped.
"""


class Safety:
    def __init__(self, allowed_symbols=("SPY",)):
        self.allowed = set(allowed_symbols)
        self._seen = set()

    def check(self, symbol, action, date, current_positions):
        if symbol not in self.allowed:
            return False, f"{symbol} is not on the allowed list"
        holding = len(current_positions)
        if action == "sell_put" and holding:
            return False, "sells a put only when flat"
        if action == "sell_call" and not holding:
            return False, "sells a call only when holding shares"
        key = (date, symbol, action)
        if key in self._seen:
            return False, "duplicate order for this date+action"
        self._seen.add(key)
        return True, "ok"