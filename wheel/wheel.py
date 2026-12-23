"""The daily wheel loop: flat -> sell a put; holding -> sell a call."""

from . import legs, log
from .safety import Safety

SYMBOL = "SPY"


def decide(px, broker, safety_obj, date, dry_run=True, log_path="wheel/wheel.log"):
    price = float(px.iloc[-1])
    holding = broker.position(SYMBOL)
    if holding == 0:
        action, strike = "sell_put", legs.put_strike(price)
    elif holding >= 100:
        # One contract = 100 shares; a call is only covered at >= 100 shares.
        action, strike = "sell_call", legs.call_strike(price)
    else:
        # Fewer than 100 shares: can't cover a call, not flat for a put.
        log.log(log_path, f"{date}: holding {holding} shares, no wheel action")
        return None

    held = {SYMBOL: holding} if holding else {}
    ok, reason = safety_obj.check(SYMBOL, action, date, held)
    if not ok:
        log.log(log_path, f"{date}: skipped {action} - {reason}")
        return None

    if dry_run:
        log.log(log_path, f"{date}: DRY-RUN would {action} {SYMBOL} strike {strike}")
        return {"dry_run": True, "action": action, "strike": strike}

    broker.submit_option(SYMBOL, price, action)
    log.log(log_path, f"{date}: submitted {action} {SYMBOL}")
    return {"dry_run": False, "action": action, "strike": strike}


def main():
    import argparse
    import datetime as _dt
    import os

    import yfinance as yf

    from . import env
    from .broker import FakeBroker, PaperBroker
    from .safety import Safety

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--submit", action="store_true",
                    help="send the order to the paper broker (default: dry-run)")
    args = ap.parse_args()

    env.load_env()
    date = _dt.date.today().isoformat()
    px = yf.download("SPY", period="5d", auto_adjust=True,
                     progress=False)["Close"].squeeze().dropna()

    if args.submit:
        broker = PaperBroker(os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"])
    else:
        broker = FakeBroker()

    decide(px, broker, Safety(), date, dry_run=not args.submit,
           log_path="wheel/wheel.log")


if __name__ == "__main__":
    main()