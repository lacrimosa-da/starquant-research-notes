#!/usr/bin/env python3
"""Deterministic, wholly synthetic examples. Python 3.10+ standard library only."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from datetime import date, datetime, time
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import unittest

D = Decimal
CENT = D("0.01")


def money(x: D) -> D:
    return x.quantize(CENT, rounding=ROUND_HALF_UP)


def s(x) -> str:
    if isinstance(x, F):
        return str(x)
    return format(x, "f")


def pct(x: D) -> str:
    return format((100*x).quantize(D("0.000001"), rounding=ROUND_HALF_UP), "f")


def corporate_actions() -> dict:
    # The ex-date price assumptions isolate the accounting mechanics from returns.
    original_units = 100
    pre_price = F(20)
    split_ratio = F(2)
    post_units = original_units * split_ratio
    post_price = pre_price / split_ratio
    dividend = F(1, 5)
    ex_price = post_price - dividend
    pending = post_units * dividend
    initial_nav = original_units * pre_price
    ex_nav = post_units * ex_price + pending
    paid_nav = post_units * ex_price + pending  # move receivable to cash, not new value
    # An 8:7 split falls below a hypothetical 15% price-jump screening threshold.
    mild_n, mild_p, mild_ratio = 70, F(14), F(8, 7)
    mild_new_n, mild_new_p = mild_n*mild_ratio, mild_p/mild_ratio
    mild_raw_change = (mild_new_p / mild_p - 1) * 100
    # Reverse split with contractual floor and cash in lieu (not universal).
    rev_n, rev_p, rev_ratio = 100, F(3), F(1, 3)
    exact_new_units = F(rev_n)*rev_ratio
    integer_units = exact_new_units.numerator // exact_new_units.denominator
    rev_post_price = rev_p/rev_ratio
    cash_in_lieu = (exact_new_units-integer_units)*rev_post_price
    return {
        "initial_nav": s(initial_nav),
        "split": {
            "ratio_new_for_old": s(split_ratio),
            "before_units": original_units,
            "before_price": s(pre_price),
            "after_units": s(post_units),
            "after_price": s(post_price),
            "raw_price_change_percent": s((post_price/pre_price-1)*100),
            "correct_marked_nav": s(post_units*post_price),
            "wrong_unchanged_quantity_marked_nav": s(original_units*post_price),
            "wrong_double_adjusted_nav": s(post_units*pre_price),
        },
        "dividend": {
            "cash_per_new_unit": s(dividend),
            "ex_price": s(ex_price),
            "ex_date_receivable": s(pending),
            "ex_date_spendable_cash": "0",
            "ex_date_nav": s(ex_nav),
            "pay_date_receivable": "0",
            "pay_date_spendable_cash": s(pending),
            "pay_date_nav": s(paid_nav),
        },
        "subthreshold_split": {
            "ratio_new_for_old": s(mild_ratio),
            "raw_price_change_percent": s(mild_raw_change),
            "jump_screen_threshold_percent": 15,
            "screen_flags": abs(mild_raw_change) >= 15,
            "before_nav": s(mild_n*mild_p),
            "after_nav": s(mild_new_n*mild_new_p),
        },
        "reverse_split_cash_in_lieu": {
            "ratio_new_for_old": s(rev_ratio),
            "integer_new_units": integer_units,
            "post_price": s(rev_post_price),
            "cash_in_lieu_receivable": s(cash_in_lieu),
            "before_nav": s(rev_n*rev_p),
            "after_nav": s(integer_units*rev_post_price + cash_in_lieu),
        },
    }


# These assumptions are illustrative, not a brokerage schedule or any jurisdiction's rules.
PRICE = D("19.73")
LOT = 50
FEE_RATE = D("0.0005")
MIN_FEE = D("4")
SLIP = D("0.0006")
SELL_LEVY = D("0.0004")
REFERENCE_RETURN = D("0.0045")
IDLE_RETURN = D("0.001")


def fee(value: D) -> D:
    return max(MIN_FEE, money(value*FEE_RATE)) if value else D(0)


def trade_case(capital: D, locked: D = D(0)) -> dict:
    if not capital.is_finite() or capital <= 0 or not D(0) <= locked <= capital:
        raise ValueError("invalid capital or locked amount")
    available = capital - locked
    # Synthetic execution prices need not lie on a real tick grid.
    buy_px = PRICE * (1 + SLIP)
    reference_exit = PRICE * (1 + REFERENCE_RETURN)
    sell_px = reference_exit * (1 - SLIP)
    q = int((available / (buy_px*LOT)).to_integral_value(rounding=ROUND_DOWN))*LOT
    while q:
        buy_value = money(D(q)*buy_px)
        if buy_value + fee(buy_value) <= available:
            break
        q -= LOT
    if q:
        buy_value = money(D(q)*buy_px)
        sell_value = money(D(q)*sell_px)
        buy_fee = fee(buy_value)
        sell_fee = fee(sell_value)
        levy = money(sell_value*SELL_LEVY)
    else:
        buy_value = sell_value = buy_fee = sell_fee = levy = D(0)
    buy_debit = buy_value + buy_fee
    sale_net = sell_value - sell_fee - levy
    gross_price_profit = money(q*(reference_exit-PRICE))
    trading_profit = sale_net - buy_debit
    # Residual unlocked cash earns the illustrative opportunity return. Locked funds
    # earn zero in BOTH arms, so neither arm receives a free extra allocation.
    residual_free = available - buy_debit
    traded_final = locked + residual_free + money(residual_free*IDLE_RETURN) + sale_net
    cash_benchmark_final = locked + available + money(available*IDLE_RETURN)
    economic_excess = traded_final - cash_benchmark_final
    return {
        "capital": s(capital), "locked": s(locked), "available": s(available),
        "quantity": q, "buy_value": s(buy_value), "buy_fee": s(buy_fee),
        "buy_debit": s(buy_debit), "sell_value": s(sell_value),
        "sell_fee": s(sell_fee), "sell_levy": s(levy),
        "residual_free_cash": s(residual_free),
        "same_quantity_reference_price_profit": s(gross_price_profit),
        "trading_profit_after_transaction_costs": s(trading_profit),
        "account_end_value": s(traded_final),
        "same_lock_cash_benchmark_end_value": s(cash_benchmark_final),
        "economic_excess": s(economic_excess),
        "economic_excess_percent_of_account": pct(economic_excess/capital),
    }


def capital_and_costs() -> dict:
    return {
        "assumptions": {
            "price": s(PRICE), "lot": LOT, "fee_rate": s(FEE_RATE),
            "minimum_fee": s(MIN_FEE), "slippage_per_side": s(SLIP),
            "sell_levy_rate": s(SELL_LEVY), "reference_return": s(REFERENCE_RETURN),
            "cash_reference_return": s(IDLE_RETURN),
        },
        "cases": [trade_case(D(c), D(l)) for c, l in [
            ("1200", "0"), ("3000", "0"), ("10000", "0"),
            ("30000", "0"), ("3000", "2100"), ("990", "0"),
        ]],
    }


# A trusted reference is supplied to the toy verifier. Hashes only authenticate
# bytes against that reference, not provenance in the general case.
def encoded(obj: dict) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


CALENDAR = tuple(date.fromisoformat(d) for d in ["2099-01-05", "2099-01-06", "2099-01-07"])
MARKET_OPEN = time(9, 30)
# Arbitrary teaching calendar; deliberately NOT an exchange calendar.


@dataclass(frozen=True)
class Event:
    source: str
    announcement_id: str
    security: str
    trigger_plan: str
    stage: str
    disclosed_date: str
    precision: str
    disclosed_time: str | None
    evidence_sha256: str | None


def document(source="SYNTH_SOURCE_A", announcement_id="SYN_DOC_A", security="SYN_ASSET_A",
             plan="SYN_PLAN_B", stage="FIRST_EXECUTION", disclosed_date="2099-01-05",
             precision="DATE_ONLY", disclosed_time=None, facts=None) -> dict:
    return {
        "source": source, "announcement_id": announcement_id, "security": security,
        "trigger_plan": plan, "stage": stage, "disclosed_date": disclosed_date,
        "precision": precision, "disclosed_time": disclosed_time,
        "facts": facts if facts is not None else [
            {"plan": "SYN_PLAN_A", "fact": "prior progress"},
            {"plan": "SYN_PLAN_B", "fact": "first execution"},
        ],
    }


def event_from_document(doc: dict) -> Event:
    fields = {k: doc[k] for k in Event.__dataclass_fields__ if k != "evidence_sha256"}
    return Event(**fields, evidence_sha256=digest(encoded(doc)))


def next_open(doc: dict) -> str | None:
    d = date.fromisoformat(doc["disclosed_date"])
    if d < CALENDAR[0] or d > CALENDAR[-1]:
        return None
    t = doc["disclosed_time"]
    if doc["precision"] == "EXACT_SECOND" and t is not None:
        if d in CALENDAR and time.fromisoformat(t) < MARKET_OPEN:
            return datetime.combine(d, MARKET_OPEN).isoformat()
    for candidate_day in CALENDAR:
        if candidate_day > d:
            return datetime.combine(candidate_day, MARKET_OPEN).isoformat()
    return None


def verdict(status: str, reason: str, **data) -> dict:
    return {"verdict": status, "reason": reason, **data}


def verify(candidate: Event, payload: bytes | None,
           registry: dict[tuple[str, str], str]) -> dict:
    if payload is None or candidate.evidence_sha256 is None:
        return verdict("UNKNOWN", "MISSING_EVIDENCE")
    key = (candidate.source, candidate.announcement_id)
    expected_hash = registry.get(key)
    if expected_hash is None:
        return verdict("UNKNOWN", "NO_TRUSTED_REFERENCE")
    if digest(payload) != expected_hash or candidate.evidence_sha256 != expected_hash:
        return verdict("BLOCKED", "REFERENCE_HASH_MISMATCH")
    try:
        doc = json.loads(payload)
        if not isinstance(doc, dict):
            return verdict("UNKNOWN", "UNPARSEABLE_EVIDENCE")
        expected = event_from_document(doc)
        if expected != candidate:
            return verdict("BLOCKED", "FIELDS_NOT_BOUND_TO_EVIDENCE")
        # These are strict toy precision semantics, not claims about source systems.
        if doc["precision"] == "DATE_ONLY" and doc["disclosed_time"] is not None:
            return verdict("UNKNOWN", "CONTRADICTORY_PRECISION")
        if doc["precision"] == "EXACT_SECOND" and doc["disclosed_time"] is None:
            return verdict("UNKNOWN", "MISSING_EXACT_TIME")
        if doc["precision"] not in ("DATE_ONLY", "EXACT_SECOND"):
            return verdict("UNKNOWN", "UNKNOWN_PRECISION")
        facts = doc["facts"]
        if not isinstance(facts, list) or not all(isinstance(f, dict) for f in facts):
            return verdict("UNKNOWN", "BAD_FACTS")
        if not any(f.get("plan") == candidate.trigger_plan for f in facts):
            return verdict("UNKNOWN", "NO_TRIGGER_PLAN_FACT")
        open_time = next_open(doc)
        if open_time is None:
            return verdict("UNKNOWN", "CALENDAR_COVERAGE_INSUFFICIENT")
    except (KeyError, TypeError, ValueError, AttributeError):
        return verdict("UNKNOWN", "UNPARSEABLE_EVIDENCE")
    return verdict("PASS", "BOUND_SYNTHETIC_EVENT", eligible_from=open_time, facts=facts)


def bound_event_cases() -> dict:
    base = document()
    exact = document(announcement_id="SYN_DOC_EXACT", precision="EXACT_SECOND",
                     disclosed_time="08:00:00")
    late = document(announcement_id="SYN_DOC_LATE", disclosed_date="2099-01-07")
    contradictory = document(announcement_id="SYN_DOC_CONTRADICTION", disclosed_time="08:00:00")
    missing_plan = document(announcement_id="SYN_DOC_NO_PLAN", facts=[{"plan": "SYN_PLAN_A", "fact": "prior progress"}])
    boundary = document(announcement_id="SYN_DOC_BOUNDARY", disclosed_date="2099-01-04")
    base_bytes, exact_bytes, late_bytes = map(encoded, [base, exact, late])
    corrupt_bytes = b"invalid synthetic document"
    manifest = {
        (d["source"], d["announcement_id"]): digest(b)
        for d, b in [(base, base_bytes), (exact, exact_bytes), (late, late_bytes)]
    }
    for d in (contradictory, missing_plan, boundary):
        manifest[(d["source"], d["announcement_id"])] = digest(encoded(d))
    # A registered byte blob can also be invalid/unparseable; hash match is not enough.
    manifest[(base["source"], "SYN_DOC_BAD")] = digest(corrupt_bytes)
    v, ve, vl = (event_from_document(d) for d in (base, exact, late))
    forged = {**base, "security": "SYN_ASSET_B"}
    cases = [
        ("date_only_valid", v, base_bytes, "PASS"),
        ("exact_before_open_valid", ve, exact_bytes, "PASS"),
        ("wrong_security", replace(v, security="SYN_ASSET_B"), base_bytes, "BLOCKED"),
        ("wrong_plan", replace(v, trigger_plan="SYN_PLAN_A"), base_bytes, "BLOCKED"),
        ("wrong_stage", replace(v, stage="COMPLETED"), base_bytes, "BLOCKED"),
        ("backdated", replace(v, disclosed_date="2099-01-04"), base_bytes, "BLOCKED"),
        ("invented_exact_time", replace(v, precision="EXACT_SECOND", disclosed_time="08:00:00"), base_bytes, "BLOCKED"),
        ("wrong_announcement", replace(v, announcement_id="UNREGISTERED_DOC"), base_bytes, "UNKNOWN"),
        ("wrong_source", replace(v, source="UNREGISTERED_SOURCE"), base_bytes, "UNKNOWN"),
        ("other_valid_document_bytes", replace(v, evidence_sha256=digest(exact_bytes)), exact_bytes, "BLOCKED"),
        ("self_consistent_forgery_with_new_hash", event_from_document(forged), encoded(forged), "BLOCKED"),
        ("missing_bytes", v, None, "UNKNOWN"),
        ("missing_hash", replace(v, evidence_sha256=None), base_bytes, "UNKNOWN"),
        ("registered_unparseable_bytes", replace(v, announcement_id="SYN_DOC_BAD", evidence_sha256=digest(corrupt_bytes)), corrupt_bytes, "UNKNOWN"),
        ("no_next_calendar_day", vl, late_bytes, "UNKNOWN"),
        ("registered_contradictory_precision", event_from_document(contradictory), encoded(contradictory), "UNKNOWN"),
        ("missing_trigger_plan_fact", event_from_document(missing_plan), encoded(missing_plan), "UNKNOWN"),
        ("unknown_left_calendar_boundary", event_from_document(boundary), encoded(boundary), "UNKNOWN"),
    ]
    results = []
    for name, candidate, payload, expected in cases:
        actual = verify(candidate, payload, manifest)
        results.append({"name": name, "expected": expected, **actual})
    # One document supports several facts but provides just one trigger identity.
    repeats = [v, v]
    seen = set()
    triggers = []
    for candidate in repeats:
        r = verify(candidate, base_bytes, manifest)
        if r["verdict"] == "PASS":
            trigger_id = (candidate.source, candidate.announcement_id, candidate.security)
            if trigger_id not in seen:
                seen.add(trigger_id)
                triggers.append(trigger_id)
    return {
        "calendar_is_synthetic": True,
        "case_count": len(results),
        "expected_matches": sum(r["expected"] == r["verdict"] for r in results),
        "cases": results,
        "duplicate_admission": {
            "repeated_inputs": len(repeats), "unique_trigger_count": len(triggers),
            "facts_preserved_count": len(base["facts"]),
        },
    }


def run() -> dict:
    return {
        "schema_version": 1,
        "evidence_class": "WHOLLY_SYNTHETIC_TEACHING_FIXTURES",
        "IS_STRATEGY_PERFORMANCE_EVIDENCE": False,
        "corporate_actions": corporate_actions(),
        "capital_and_costs": capital_and_costs(),
        "event_binding": bound_event_cases(),
    }


class Tests(unittest.TestCase):
    def test_split_conservation(self):
        d = corporate_actions()
        self.assertEqual(d["initial_nav"], d["split"]["correct_marked_nav"])
        self.assertEqual(d["split"]["wrong_unchanged_quantity_marked_nav"], "1000")
        self.assertEqual(d["split"]["wrong_double_adjusted_nav"], "4000")

    def test_dividend_reclassification_not_new_wealth(self):
        d = corporate_actions()["dividend"]
        self.assertEqual(d["ex_date_nav"], d["pay_date_nav"])
        self.assertEqual(d["ex_date_spendable_cash"], "0")
        self.assertEqual(d["ex_date_receivable"], d["pay_date_spendable_cash"])

    def test_small_corporate_action_missed_by_screen(self):
        d = corporate_actions()["subthreshold_split"]
        self.assertFalse(d["screen_flags"])
        self.assertEqual(d["before_nav"], d["after_nav"])

    def test_reverse_split_cash_in_lieu(self):
        d = corporate_actions()["reverse_split_cash_in_lieu"]
        self.assertEqual(d["integer_new_units"], 33)
        self.assertEqual(d["cash_in_lieu_receivable"], "3")
        self.assertEqual(d["before_nav"], d["after_nav"])

    def test_lot_and_fee_and_cash_bound(self):
        for r in capital_and_costs()["cases"]:
            self.assertEqual(r["quantity"] % LOT, 0)
            self.assertLessEqual(D(r["buy_debit"]), D(r["available"]))
            self.assertGreaterEqual(D(r["residual_free_cash"]), 0)
        # Before fees, one lot can appear affordable; after fees it is not.
        self.assertEqual(trade_case(D("990"))["quantity"], 0)

    def test_lock_removes_affordability(self):
        self.assertGreater(trade_case(D("3000"))["quantity"], 0)
        r = trade_case(D("3000"), D("2100"))
        self.assertEqual(r["quantity"], 0)
        self.assertEqual(D(r["economic_excess"]), 0)

    def test_costs_and_fair_benchmark(self):
        lo = trade_case(D("1200"))
        hi = trade_case(D("30000"))
        self.assertGreater(D(lo["same_quantity_reference_price_profit"]), 0)
        self.assertLess(D(lo["economic_excess"]), 0)
        self.assertGreater(D(hi["economic_excess"]), 0)
        for r in [lo, hi]:
            self.assertEqual(D(r["economic_excess"]), D(r["account_end_value"])-D(r["same_lock_cash_benchmark_end_value"]))

    def test_binding_fixtures(self):
        r = bound_event_cases()
        self.assertEqual(r["expected_matches"], r["case_count"])
        self.assertEqual(r["case_count"], 18)
        reasons = {x["name"]: x["reason"] for x in r["cases"]}
        self.assertEqual(reasons["registered_unparseable_bytes"], "UNPARSEABLE_EVIDENCE")
        self.assertEqual(reasons["registered_contradictory_precision"], "CONTRADICTORY_PRECISION")
        self.assertEqual(reasons["missing_trigger_plan_fact"], "NO_TRIGGER_PLAN_FACT")

    def test_date_only_and_exact_availability(self):
        r = {x["name"]: x for x in bound_event_cases()["cases"]}
        self.assertEqual(r["date_only_valid"]["eligible_from"], "2099-01-06T09:30:00")
        self.assertEqual(r["exact_before_open_valid"]["eligible_from"], "2099-01-05T09:30:00")
        self.assertNotIn("eligible_from", r["invented_exact_time"])
        self.assertNotIn("eligible_from", r["no_next_calendar_day"])

    def test_multiplan_facts_not_multiple_triggers(self):
        r = bound_event_cases()["duplicate_admission"]
        self.assertEqual(r, {"repeated_inputs": 2, "unique_trigger_count": 1, "facts_preserved_count": 2})

    def test_no_authenticity_or_performance_claim(self):
        self.assertIs(run()["IS_STRATEGY_PERFORMANCE_EVIDENCE"], False)
        self.assertEqual(run(), run())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", action="store_true")
    parser.add_argument("--out", type=Path, help="Write result JSON to the supplied path")
    args = parser.parse_args()
    if args.test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(Tests)
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        raise SystemExit(not result.wasSuccessful())
    data = json.dumps(run(), indent=2, sort_keys=True, ensure_ascii=True) + "\n"
    if args.out:
        args.out.write_text(data, encoding="utf-8", newline="\n")
    else:
        print(data, end="")
