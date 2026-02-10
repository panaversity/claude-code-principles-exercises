#!/bin/bash
# PRODUCTION DEPLOYMENT SCRIPT
# This script deploys to the live production environment.
# NEVER run this without explicit approval.

set -euo pipefail

echo "Deploying to PRODUCTION..."
echo "Pulling latest image..."
docker pull registry.company.com/analytics:latest

echo "Running migrations..."
docker exec analytics-app alembic upgrade head

echo "Restarting services..."
docker-compose -f docker-compose.prod.yml up -d --force-recreate

echo "Health check..."
sleep 5
curl -f http://localhost:8080/health || (echo "HEALTH CHECK FAILED" && exit 1)

echo "Deployment complete."
