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