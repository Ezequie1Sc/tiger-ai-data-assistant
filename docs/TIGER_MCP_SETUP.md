# Tiger MCP setup

## Validated MCP operations

The following operations were executed through real Tiger MCP tools:

- `tiger-service_list`: succeeded and returned an empty service array.
- `tiger-search_docs`: retrieved official Tiger Data documentation for MCP tools, hypertable indexes, and common CLI/MCP tasks.
- `tiger-get_context`: retrieved full official sections for Tiger MCP, hypertable indexes, and common tasks.
- `tiger-view_skill`: loaded the setup-timescaledb-hypertables skill.

## Local CLI status
Tiger CLI v0.31.0 was located at `C:\Users\EZEQUIEL SALAZAR\AppData\Local\Programs\TigerCLI\tiger.exe`.

Real validation:

- `tiger version`: 0.31.0
- `tiger auth status`: Logged in with OAuth
- Initial `tiger service list`: No services found
- After authorization: `tiger-ai-data-demo` DEV service confirmed READY

## MCP vs runtime

Tiger MCP is an agent-development integration, not automatically a dependency available inside a FastAPI process. This project does not claim runtime MCP access.

## Read-only and destructive safety

- Use read-only database roles for analytics.
- Do not embed write credentials in FastAPI.
- Use forks or explicit disposable databases for DDL tests.
- Never create or resize infrastructure without authorization.
