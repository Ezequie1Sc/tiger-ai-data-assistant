# Security

## Implemented controls

- Demo mode is enabled by default.
- Environment values are isolated with Pydantic settings.
- `.env` is ignored.
- API inputs use Pydantic bounds and limits.
- CORS origins are allowlisted.
- Central HTTP error handling is present.
- Request logging does not print credentials.
- SQL scripts use no credentials.
- Production and destructive service operations are not automated.

## PostgreSQL controls planned for live use

- Dedicated read-only application role
- Parameterized SQL
- Query allowlists
- Statement and row limits
- Connection timeouts and pooling
- Secret storage outside source control

## Not allowed without authorization

- Creating cloud services
- Updating credentials
- Resizing or deleting services
- Publishing the repository
- Committing or pushing code
