# Session 4 Transcript Excerpt -- Deployment Strategy

**User:** How should we deploy this? I have a VPS on Hetzner.

**Claude:** For a single VPS with your traffic level, Docker Compose is the simplest approach:

- App container (FastAPI + Uvicorn)
- PostgreSQL container
- Redis container
- Nginx as reverse proxy

**User:** What about Kubernetes?

**Claude:** Massively overkill for 100 orders/day on a single server. K8s adds operational complexity you don't need. Docker Compose gives you everything: isolation, easy updates, and simple rollbacks via image tags.

**User:** How do we handle deployments? Just SSH in and docker-compose up?

**Claude:** Slightly better: use a simple deploy script that:

1. Pulls the latest image
2. Runs migrations
3. Does a rolling restart (zero downtime via Nginx upstream)
4. Runs a health check
5. Rolls back if health check fails

No CI/CD pipeline needed at this scale. A bash script triggered manually is fine. We can add GitHub Actions later when you have a team.

**User:** What about backups?

**Claude:** PostgreSQL: pg_dump daily to an S3-compatible bucket (Hetzner has Object Storage). Keep 30 days. Automate with cron. We should also test restore from backup monthly -- untested backups are not backups.
