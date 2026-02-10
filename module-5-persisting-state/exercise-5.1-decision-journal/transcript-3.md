# Session 3 Transcript Excerpt -- Authentication

**User:** Let's add authentication. The 3 staff members need to log in.

**Claude:** For 3 users, we don't need a full auth system. Options:

1. Simple JWT with hardcoded users in a config file
2. JWT with users in the database
3. OAuth via Google (staff all have company Google accounts)

**User:** Option 2. I might hire more staff. Don't want to redeploy to add a user.

**Claude:** Agreed. We'll create a `users` table with hashed passwords (bcrypt), and issue JWTs on login. Token expiry: 24 hours with refresh tokens.

**User:** Do we need role-based access?

**Claude:** Not yet for 3 users. But let's add a `role` field (admin, staff) to the users table now so we don't need a migration later. We just won't enforce it in middleware until you need it.

**User:** Smart. What about the API -- do all endpoints need auth?

**Claude:** All except health check and the login endpoint itself. We'll use a FastAPI dependency that validates the JWT on every request.

**User:** What about API keys for future integrations?

**Claude:** Let's NOT add API key auth now. If we need it later, we'll add a separate `api_keys` table. Adding it prematurely complicates the auth middleware for no current benefit.
