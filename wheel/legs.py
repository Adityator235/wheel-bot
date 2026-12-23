"""Pick the wheel's two legs, simply and explainably.

The wheel alternates between selling a cash-secured put (when flat) and a
covered call (when holding shares). Strikes are round numbers around the
current price; expiry is ~a week out. Real option-chain pricing would need
Alpaca's options data (documented limitation).
"""

from datetime import date, timedelta

STEP = 5
DAYS_TO_EXPIRY = 7


def put_strike(price, step=STEP):
    # Highest round strike at or below the price (cash-secured).
    return int(price // step * step)


def call_strike(price, step=STEP):
    # Lowest round strike strictly above the price (covered).
    return int((price // step + 1) * step)


def expiry(days=DAYS_TO_EXPIRY):
    return (date.today() + timedelta(days=days)).isoformat()


def pick_contract(contracts, price, kind, days=DAYS_TO_EXPIRY):
    """Choose one real listed contract: nearest expiry ~`days` out, strike
    nearest below (put) / above (call) the price."""
    # Skip expirations that are today or already past cutoff (< 2 days out).
    cutoff = date.today() + timedelta(days=2)
    want = [c for c in contracts
            if c.type.name == kind.upper() and getattr(c, "tradable", True)
            and c.expiration_date >= cutoff]
    if not want:
        return None
    target = date.today() + timedelta(days=days)
    exp = min({c.expiration_date for c in want}, key=lambda d: abs((d - target).days))
    same = [c for c in want if c.expiration_date == exp]
    if kind == "put":
        below = [c for c in same if c.strike_price <= price]
        return max(below, key=lambda c: c.strike_price) if below \
            else min(same, key=lambda c: c.strike_price)
    above = [c for c in same if c.strike_price >= price]
    return min(above, key=lambda c: c.strike_price) if above \
        else max(same, key=lambda c: c.strike_price)