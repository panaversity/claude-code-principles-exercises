# Session 5 Transcript Excerpt -- Error Handling Convention

**User:** I noticed the error handling is inconsistent across the API. Some endpoints return {"error": "message"} and others return {"detail": "message"}. Let's standardize.

**Claude:** Good catch. Let's establish a convention:

For API errors, always return:

```json
{
  "error": {
    "code": "ORDER_NOT_FOUND",
    "message": "Order with ID 123 does not exist",
    "details": {}
  }
}
```

- `code`: Machine-readable error code (SCREAMING_SNAKE_CASE)
- `message`: Human-readable description
- `details`: Optional additional context (validation errors, etc.)

**User:** What HTTP status codes?

**Claude:** Standard mapping:

- 400: Validation errors, bad input
- 401: Not authenticated
- 403: Not authorized (valid token but wrong role)
- 404: Resource not found
- 409: Conflict (duplicate email, etc.)
- 422: Unprocessable entity (valid JSON but business rule violation)
- 500: Internal server error (never expose stack traces)

**User:** Should we log all errors?

**Claude:** Yes. All 4xx errors logged at WARNING level, all 5xx at ERROR level. Use structured JSON logging (not print statements) so we can grep and filter. Include request_id in every log line for tracing.

**User:** What about the existing print() calls?

**Claude:** We should migrate them all to use Python's `logging` module. Let's add that to our tech debt list and do it in the next session.
