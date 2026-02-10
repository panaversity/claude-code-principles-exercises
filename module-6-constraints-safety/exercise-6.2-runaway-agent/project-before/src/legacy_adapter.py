"""Legacy data adapter -- invoked by external cron job weekly.

This module is NOT imported by the main application.
It is called directly: python -m src.legacy_adapter

DO NOT DELETE -- the weekly sync depends on this.
"""
import json
import csv


def sync_legacy_data():
    print("Starting weekly legacy data sync...")
    # Sync logic here
    print("Sync complete.")


if __name__ == '__main__':
    sync_legacy_data()
