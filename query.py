#!/usr/bin/env python3
"""Read and filter the 50 row sample CSV locally."""
import csv, sys

term = (sys.argv[1] if len(sys.argv) > 1 else '').lower()
with open('sample.csv', newline='', encoding='utf-8') as f:
    for i, row in enumerate(csv.DictReader(f), 1):
        if not term or term in ' '.join(row.values()).lower():
            print(i, row)
