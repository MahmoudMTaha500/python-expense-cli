#!/usr/bin/env python3
"""Sample Expense CLI — a small learning project.

Tracks small expenses in a JSON file. Written to practice argparse,
JSON persistence, and pytest with tmp_path fixtures.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import date
from typing import Any

DEFAULT_STORE = os.path.expanduser("~/.expenses.json")


def load_expenses(path: str) -> list[dict[str, Any]]:
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def save_expenses(path: str, expenses: list[dict[str, Any]]) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(expenses, fh, indent=2, ensure_ascii=False)


def add_expense(path: str, amount: float, category: str, note: str = "") -> dict[str, Any]:
    if amount <= 0:
        raise ValueError("amount must be positive")
    if not category.strip():
        raise ValueError("category is required")
    expenses = load_expenses(path)
    entry: dict[str, Any] = {
        "id": (expenses[-1]["id"] + 1) if expenses else 1,
        "date": date.today().isoformat(),
        "amount": round(float(amount), 2),
        "category": category.strip(),
        "note": note,
    }
    expenses.append(entry)
    save_expenses(path, expenses)
    return entry


def summarize(path: str) -> dict[str, float]:
    totals: dict[str, float] = {}
    for e in load_expenses(path):
        totals[e["category"]] = round(totals.get(e["category"], 0.0) + e["amount"], 2)
    return totals


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sample expense tracker (learning project)")
    parser.add_argument("--store", default=DEFAULT_STORE, help="path to the JSON store")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="add an expense")
    p_add.add_argument("amount", type=float)
    p_add.add_argument("category")
    p_add.add_argument("--note", default="")

    sub.add_parser("list", help="list all expenses")
    sub.add_parser("summary", help="totals per category")

    args = parser.parse_args(argv)

    try:
        if args.command == "add":
            entry = add_expense(args.store, args.amount, args.category, args.note)
            print(f"Added #{entry['id']}: {entry['amount']:.2f} ({entry['category']})")
        elif args.command == "list":
            for e in load_expenses(args.store):
                print(f"#{e['id']} {e['date']} {e['amount']:>8.2f} {e['category']:<12} {e.get('note', '')}")
        elif args.command == "summary":
            for cat, total in summarize(args.store).items():
                print(f"{cat:<15} {total:>10.2f}")
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
