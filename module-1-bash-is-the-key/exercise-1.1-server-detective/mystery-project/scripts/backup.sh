#!/bin/bash
# Backup script - runs nightly via cron
# Last updated: March 2024

BACKUP_DIR="/var/backups/inventory"
DB_NAME="inventory"
DATE=$(date +%Y%m%d)

mongodump --db $DB_NAME --out $BACKUP_DIR/$DATE

# Keep only last 30 days
find $BACKUP_DIR -type d -mtime +30 -exec rm -rf {} \;

echo "Backup completed: $BACKUP_DIR/$DATE"
