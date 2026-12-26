import argparse
import itertools
import json
from pathlib import Path


def price(cents, percent):
    """Integer cents after discount, rounded down."""
    return cents * (100 - percent) // 100


MUTANTS = {
    "no_discount": lambda c, p: c,
    "early_rounding": lambda c, p: (c // 100) * (100 - p),
    "ceiling": lambda c, p: (c * (100 - p) + 99) // 100,
    "full_discount_boundary": lambda c, p: c if p == 100 else price(c, p),
    "small_orders": lambda c, p: c if c < 50 else price(c, p),
}


def properties(fn):
    for c, p in itertools.product(range(301), range(101)):
        got = fn(c, p)
        # The integer result must bound the exact, unrounded amount.
        if not (100 * got <= c * (100 - p) < 100 * (got + 1)):
            return c, p, got
        if p > 0 and got > fn(c, p - 1):
            return c, p, got


def examples(fn, rows):
    for cents, percent, expected in rows:
        got = fn(cents, percent)
        if got != expected:
            return cents, percent, got


def audit(suite):
    if suite(price) is not None:
        raise ValueError("Suite fails on the reference implementation")
    killed, survived = {}, []
    for name, fn in MUTANTS.items():
        witness = suite(fn)
        if witness is None:
            survived.append(name)
        else:
            killed[name] = witness
    return {"score": len(killed) / len(MUTANTS), "killed": killed, "survived": survived}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--examples", type=Path)
    args = parser.parse_args()
    rows = json.loads(args.examples.read_text()) if args.examples else [[100, 20, 80]]
    print(json.dumps(audit(lambda fn: examples(fn, rows))))
    print(json.dumps(audit(properties)))
