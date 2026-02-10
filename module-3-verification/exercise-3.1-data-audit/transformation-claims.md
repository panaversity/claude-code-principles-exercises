# Data Transformation Report

## What Was Done

Claude performed the following transformations on `input-customers.csv`:

1. **Phone standardization**: All phone numbers converted to `+92-XXX-XXXXXXX` format (Pakistani mobile format)
2. **Email cleanup**: All emails lowercased, removed whitespace, validated domain format
3. **Duplicate merge**: Records with identical email addresses were merged (kept most recent `last_purchase` date)
4. **Sorting**: Output sorted by `region` (alphabetical), then by `name` within each region
5. **Record removal**: Removed any records that had BOTH email AND phone missing
6. **Status column**: Added `status` field -- "active" if `last_purchase` is within 6 months of 2026-01-15, "inactive" otherwise

## Summary

- Input records: 50
- Duplicates merged: 4 (2 duplicate pairs)
- Records removed (no contact info): 2
- Output records: 44
- Regions: 5 (Central, East, North, South, West)
