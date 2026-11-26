"""Tests for the sample Expense CLI."""
import json

import pytest

from expense_cli import add_expense, load_expenses, main, summarize


def test_add_and_load(tmp_path):
    store = str(tmp_path / "expenses.json")
    entry = add_expense(store, 12.5, "food", "lunch")

    assert entry["id"] == 1
    assert entry["amount"] == 12.5

    loaded = load_expenses(store)
    assert len(loaded) == 1
    assert loaded[0]["category"] == "food"
    assert loaded[0]["note"] == "lunch"


def test_ids_increment(tmp_path):
    store = str(tmp_path / "expenses.json")
    add_expense(store, 10, "food")
    second = add_expense(store, 20, "transport")
    assert second["id"] == 2


def test_add_rejects_invalid_input(tmp_path):
    store = str(tmp_path / "expenses.json")
    with pytest.raises(ValueError):
        add_expense(store, 0, "food")
    with pytest.raises(ValueError):
        add_expense(store, -5, "food")
    with pytest.raises(ValueError):
        add_expense(store, 5, "  ")


def test_summarize_totals_per_category(tmp_path):
    store = str(tmp_path / "expenses.json")
    add_expense(store, 10, "food")
    add_expense(store, 5.5, "food")
    add_expense(store, 20, "transport")

    totals = summarize(store)
    assert totals == {"food": 15.5, "transport": 20.0}


def test_load_missing_store_returns_empty(tmp_path):
    assert load_expenses(str(tmp_path / "nope.json")) == []


def test_cli_end_to_end(tmp_path, capsys):
    store = str(tmp_path / "expenses.json")

    assert main(["--store", store, "add", "30", "coffee", "--note", "morning"]) == 0
    assert main(["--store", store, "add", "7", "coffee"]) == 0
    assert main(["--store", store, "summary"]) == 0

    out = capsys.readouterr().out
    assert "coffee" in out
    assert "37.00" in out

    with open(store, encoding="utf-8") as fh:
        assert len(json.load(fh)) == 2


def test_cli_invalid_amount_returns_error(tmp_path, capsys):
    store = str(tmp_path / "expenses.json")
    assert main(["--store", store, "add", "-1", "food"]) == 2
    assert "error" in capsys.readouterr().err
