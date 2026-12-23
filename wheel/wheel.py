"""The daily wheel loop: flat -> sell a put; holding -> sell a call."""

from . import legs, log
from .safety import Safety

SYMBOL = "SPY"


def decide(px, broker, safety_obj, date, dry_run=True, log_path="wheel/wheel.log"):
    price = float(px.iloc[-1])
    holding = broker.position(SYMBOL)
    if holding == 0:
        action, strike = "sell_put", legs.put_strike(price)
    else:
        action, strike = "sell_call", legs.call_strike(price)

    held = {SYMBOL: holding} if holding else {}
    ok, reason = safety_obj.check(SYMBOL, action, date, held)
    if not ok:
        log.log(log_path, f"{date}: skipped {action} - {reason}")
        return None

    if dry_run:
        log.log(log_path, f"{date}: DRY-RUN would {action} {SYMBOL} strike {strike}")
        return {"dry_run": True, "action": action, "strike": strike}

    broker.submit_option(SYMBOL, strike, action, legs.expiry())
    log.log(log_path, f"{date}: submitted {action} {SYMBOL} strike {strike}")
    return {"dry_run": False, "action": action, "strike": strike}