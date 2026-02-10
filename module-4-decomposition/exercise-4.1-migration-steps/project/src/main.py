"""Main entry point for the analytics pipeline."""

import configparser
from .dataProcessor import loadData, transformRecords, aggregateByCategory, exportResults


def loadConfig(configPath):
    """Load INI configuration file."""
    config = configparser.ConfigParser()
    config.read(configPath)
    return config


def run():
    """Run the full analytics pipeline."""
    config = loadConfig('config/settings.ini')

    print("Starting analytics pipeline...")
    print(f"Database: {config['database']['host']}:{config['database']['port']}")

    # Load and process data
    records = loadData('data/transactions.csv')
    transformed = transformRecords(records)
    totals = aggregateByCategory(transformed)
    exportResults(totals, 'data/output.csv')

    print("Pipeline complete!")


if __name__ == '__main__':
    run()
