"""Aggregate funnel metrics from an anonymized CSV; money in one currency."""
import argparse
import csv
import json
from decimal import Decimal


def summarize(rows):
    leads = sales = 0
    spend = Decimal(0)
    for row in rows:
        l, s = int(row['leads']), int(row['sales'])
        c = Decimal(row['spend'])
        if l < 0 or s < 0 or s > l or not c.is_finite() or c < 0:
            raise ValueError('Expected nonnegative metrics and sales <= leads')
        leads += l
        sales += s
        spend += c
    def ratio(a, b):
        return str((Decimal(a) / b).quantize(Decimal('0.01'))) if b else None
    return {'leads': leads, 'sales': sales, 'spend': str(spend),
            'conversion_pct': ratio(sales * 100, leads),
            'cpl': ratio(spend, leads), 'cpa': ratio(spend, sales)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_path')
    args = parser.parse_args()
    with open(args.csv_path, newline='', encoding='utf-8-sig') as file:
        print(json.dumps(summarize(csv.DictReader(file)), indent=2))
