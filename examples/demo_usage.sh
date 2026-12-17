#!/bin/bash
set -e
cd "$(dirname "$0")/.."
python3 main.py -i data/transactions.json -o data/output.json -m process --category продукты
cat data/output.json
python3 main.py -i data/transactions.json -o data/output.json -m analyze --min-amount 2000
cat data/output.json
python3 main.py -i data/transactions.json -o data/output.json -m stats --start 2026-11-01 --end 2026-11-30
cat data/output.json
python3 main.py -i data/input.json -o data/output.json -m process -v
cat data/output.json
python3 main.py -i data/transactions.csv -o data/output.json -m analyze
cat data/output.json
