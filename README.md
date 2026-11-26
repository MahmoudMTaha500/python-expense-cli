# Sample Expense CLI (Python)

> **Sample / learning project.** A tiny command-line expense tracker built to
> practice `argparse`, JSON file persistence, and pytest with `tmp_path`.
> Not a production tool — no locking, no concurrency, single local JSON file.

## What it does

Stores expenses in a JSON file and reports totals per category.

```bash
python expense_cli.py add 12.50 food --note "lunch"
python expense_cli.py add 7 coffee
python expense_cli.py list
python expense_cli.py summary
# coffee               7.00
# food                12.50
```

Use `--store PATH` to point at a different store file (default: `~/.expenses.json`).

## Stack

- Python 3.11+
- Standard library only (`argparse`, `json`, `datetime`)

## Test

```bash
pip install pytest
pytest
```
