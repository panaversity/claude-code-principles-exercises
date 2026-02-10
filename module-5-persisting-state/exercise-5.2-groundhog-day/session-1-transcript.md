# Session 1 Transcript -- Blog Platform Setup

**User:** I'm building a blog platform with FastAPI. Let's start with the project structure.

**Claude:** I'll set up a standard FastAPI project structure with SQLAlchemy and Alembic.

[Claude creates project structure]

**User:** The database migration isn't working. I'm getting `sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) no such table: posts`

**Claude:** The issue is that we're running the app before running migrations. Let's fix this:

1. First run `alembic upgrade head`
2. Then start the server

[Fixes the migration, takes 15 minutes of debugging]

**User:** Now I want to add categories for blog posts. Should I use a separate table or an enum?

**Claude:** For a blog with potentially growing categories, a separate `categories` table with a many-to-many relationship through `post_categories` is better. Enums are rigid -- you'd need a migration every time you add a category.

[Implements categories table, 20 minutes]

**User:** I tried to add markdown rendering for posts but `markdown2` package has a weird bug with code blocks inside lists. The indentation gets corrupted.

**Claude:** That's a known issue with `markdown2`. Let's switch to `mistune` instead -- it handles nested markdown elements more reliably.

[Switches from markdown2 to mistune, 10 minutes]

**User:** The API response for posts is really slow. It takes 3 seconds for 50 posts.

**Claude:** That's the N+1 query problem. Each post loads its categories in a separate query. Let's add `selectinload` to the query:

```python
posts = db.query(Post).options(selectinload(Post.categories)).all()
```

[Fixes N+1 query, 15 minutes]

**User:** OK great, let's stop here for today. I'll continue next week.

[Session ends. No notes saved. No CLAUDE.md created. No ADRs written.]
