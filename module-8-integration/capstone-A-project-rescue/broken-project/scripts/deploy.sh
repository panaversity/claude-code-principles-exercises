#!/bin/bash
# Deploy script - cobbled together over multiple sessions
# WARNING: Nobody has tested this end-to-end

set -e

echo "Deploying Standup Bot..."

# Pull latest code
git pull origin main

# Install dependencies
pip install -r requirements.txt

# Run migrations (but migrations/ directory doesn't exist)
alembic upgrade head

# Restart the service
# BUG: References a systemd service that may not exist
sudo systemctl restart standup-bot

# Check health
sleep 5
curl -f http://localhost:8000/health || echo "Health check failed!"

echo "Deploy complete!"
