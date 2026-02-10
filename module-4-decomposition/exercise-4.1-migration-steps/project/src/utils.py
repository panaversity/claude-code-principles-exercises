"""Utility functions for data processing."""

from datetime import datetime


def formatDate(dateStr):
    """Convert various date formats to ISO 8601."""
    formats = ['%m/%d/%Y', '%d-%m-%Y', '%Y%m%d', '%B %d, %Y']
    for fmt in formats:
        try:
            return datetime.strptime(dateStr.strip(), fmt).strftime('%Y-%m-%d')
        except ValueError:
            continue
    print(f"WARNING: Could not parse date: {dateStr}")
    return dateStr


def parseAmount(amountStr):
    """Parse amount string to float, handling currency symbols."""
    cleaned = amountStr.strip().replace('$', '').replace(',', '').replace('PKR', '').strip()
    try:
        return float(cleaned)
    except ValueError:
        print(f"WARNING: Could not parse amount: {amountStr}")
        return 0.0


def validateRecord(record, requiredFields):
    """Check that a record has all required fields."""
    missing = [f for f in requiredFields if f not in record or not record[f]]
    if missing:
        print(f"WARNING: Missing fields: {missing}")
    return len(missing) == 0
