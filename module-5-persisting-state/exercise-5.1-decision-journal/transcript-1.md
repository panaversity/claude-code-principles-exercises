# Session 1 Transcript Excerpt -- Architecture Decisions

**User:** I'm building an order management system for a small e-commerce business. About 100 orders per day, 3 staff members. Let's figure out the architecture.

**Claude:** For that scale, a monolithic architecture makes sense. Microservices would be overengineered. I'd suggest:

- FastAPI for the backend (async, good performance, auto-docs)
- PostgreSQL for the database
- A simple REST API with JWT auth

**User:** What about Django? We might need admin panels.

**Claude:** Django has a great admin, but FastAPI's async support is better for the order processing pipeline you described. For admin needs, we can build a simple React dashboard later, or use a tool like Retool.

**User:** OK let's go with FastAPI. Should we use SQLAlchemy or something lighter?

**Claude:** SQLAlchemy with async support (via asyncpg). It's the standard ORM for FastAPI projects. We'll use Alembic for migrations.

**User:** Agreed. Let's also plan for a simple notification system -- email when orders ship.

**Claude:** For email, we'll use a task queue (Celery with Redis) so sending emails doesn't block the API. This also gives us retry logic for free.

**User:** Perfect. Let's start building.
