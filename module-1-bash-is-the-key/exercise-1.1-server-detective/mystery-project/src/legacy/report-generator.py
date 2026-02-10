"""
Legacy report generator - was used in v1.x for PDF inventory reports.
Replaced by the web dashboard in v2.0.
Last modified: June 2024
"""

import csv
import json
from datetime import datetime


def load_inventory(filepath):
    with open(filepath, 'r') as f:
        return list(csv.DictReader(f))


def generate_summary(inventory):
    total_items = len(inventory)
    total_value = sum(float(item['price']) * int(item['quantity']) for item in inventory)
    categories = set(item['category'] for item in inventory)

    return {
        'generated_at': datetime.now().isoformat(),
        'total_items': total_items,
        'total_value': round(total_value, 2),
        'categories': list(categories),
        'low_stock': [
            item for item in inventory
            if int(item['quantity']) < 10
        ]
    }


def export_report(summary, output_path):
    with open(output_path, 'w') as f:
        json.dump(summary, f, indent=2)
    print(f"Report saved to {output_path}")


if __name__ == '__main__':
    inventory = load_inventory('data/inventory.csv')
    summary = generate_summary(inventory)
    export_report(summary, 'data/report.json')
