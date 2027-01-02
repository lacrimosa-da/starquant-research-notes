"""Three synthetic counterexamples. No market data. Python 3.10+."""
import argparse
import json
import unittest
from decimal import Decimal as D
from pathlib import Path


def endpoint_difference(initial, a, b):
    return {"a_return": (a - initial) / initial,
            "b_return": (b - initial) / initial,
            "b_minus_a_return": (b - a) / initial}


def path(initial, returns, weights):
    if len(returns) != len(weights):
        raise ValueError("length mismatch")
    values = [initial]
    for r, w in zip(returns, weights):
        if not D(0) <= w <= D(1):
            raise ValueError("weight outside [0,1]")
        values.append(values[-1] * (D(1) + r * w))
    return values


def trade(budget, price, end_price, lot=100, min_fee=D("5"), fee_rate=D("0.00025")):
    if budget <= 0 or price <= 0 or end_price <= 0 or lot <= 0:
        raise ValueError("nonpositive input")
    shares = int(budget // (price * lot)) * lot
    while shares and price * shares + max(min_fee, price * shares * fee_rate) > budget:
        shares -= lot
    if not shares:
        return {"status": "REJECTED", "shares": 0, "net_pnl": D(0), "occupied_cash": D(0)}
    buy = price * shares
    sell = end_price * shares
    buy_fee = max(min_fee, buy * fee_rate)
    sell_fee = max(min_fee, sell * fee_rate)
    return {"status": "SIMULATED", "shares": shares,
            "net_pnl": sell - sell_fee - buy - buy_fee,
            "occupied_cash": buy + buy_fee}


def results():
    return {"evidence": "SYNTHETIC_ONLY",
            "relative_vs_absolute": endpoint_difference(D("100"), D("60"), D("80")),
            "full_exposure": path(D("100"), [D("-.2")] * 2, [D(1)] * 2),
            "reduced_exposure": path(D("100"), [D("-.2")] * 2, [D(1), D(".1")]),
            "lot_rejection": trade(D("3000"), D("31"), D("31.62")),
            "lot_executable": trade(D("4000"), D("31"), D("31.62"))}


class Tests(unittest.TestCase):
    def test_relative_and_absolute(self):
        r = endpoint_difference(D(100), D(60), D(80))
        self.assertEqual(r["b_minus_a_return"], D(".2"))
        self.assertEqual(r["b_return"], D("-.2"))

    def test_occupancy(self):
        r = results()
        self.assertEqual(r["full_exposure"][-1], D("64"))
        self.assertEqual(r["reduced_exposure"][-1], D("78.4"))

    def test_invalid_weight(self):
        with self.assertRaises(ValueError):
            path(D(100), [D("-.2")], [D("1.01")])

    def test_mismatch(self):
        with self.assertRaises(ValueError):
            path(D(100), [D("-.2")], [])

    def test_rejection(self):
        a = results()["lot_rejection"]
        self.assertEqual(a["status"], "REJECTED")
        self.assertEqual(a["net_pnl"], D(0))

    def test_exact_budget_includes_fee(self):
        self.assertEqual(trade(D(3104), D(31), D("31.62"))["shares"], 0)
        self.assertEqual(trade(D(3105), D(31), D("31.62"))["shares"], 100)

    def test_net_profit(self):
        self.assertEqual(results()["lot_executable"]["net_pnl"], D(52))
        self.assertEqual(results()["lot_executable"]["occupied_cash"], D(3105))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--test", action="store_true")
    p.add_argument("--out", type=Path)
    args = p.parse_args()
    if args.test:
        unittest.main(argv=["reproduce.py"], exit=True)
    if not args.out:
        p.error("--out required unless --test")
    args.out.write_bytes((json.dumps(results(), default=str, indent=2) + chr(10)).encode("utf-8"))
