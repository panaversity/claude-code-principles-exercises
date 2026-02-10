"""Data processing module for analytics pipeline."""

import csv
from .utils import formatDate, parseAmount


def loadData(filePath):
    """Load pipe-delimited CSV data."""
    records = []
    with open(filePath, 'r') as f:
        reader = csv.reader(f, delimiter='|')
        headers = next(reader)
        for row in reader:
            record = dict(zip(headers, row))
            records.append(record)
    print(f"Loaded {len(records)} records from {filePath}")
    return records


def transformRecords(records):
    """Apply transformations to raw records."""
    transformed = []
    for record in records:
        newRecord = {
            'date': formatDate(record['date']),
            'amount': parseAmount(record['amount']),
            'category': record['category'].strip().lower(),
            'source': record['source'],
        }
        transformed.append(newRecord)
    print(f"Transformed {len(transformed)} records")
    return transformed


def aggregateByCategory(records):
    """Aggregate records by category."""
    totals = {}
    for record in records:
        cat = record['category']
        if cat not in totals:
            totals[cat] = {'count': 0, 'total_amount': 0.0}
        totals[cat]['count'] += 1
        totals[cat]['total_amount'] += record['amount']
    print(f"Aggregated into {len(totals)} categories")
    return totals


def exportResults(totals, outputPath):
    """Export aggregated results to pipe-delimited CSV."""
    with open(outputPath, 'w', newline='') as f:
        writer = csv.writer(f, delimiter='|')
        writer.writerow(['category', 'count', 'total_amount'])
        for cat, data in sorted(totals.items()):
            writer.writerow([cat, data['count'], f"{data['total_amount']:.2f}"])
    print(f"Exported results to {outputPath}")
