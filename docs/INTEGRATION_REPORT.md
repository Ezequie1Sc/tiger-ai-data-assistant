# Tiger integration report

## Validation date

2026-12-10

## MCP connectivity

| Check | Result |
|---|---|
| MCP service listing | Passed; initially found no services, then found the authorized DEV service |
| Official documentation search | Passed |
| Documentation context | Passed |
| TimescaleDB setup skill | Passed |
| db_schema | Passed; returned tables, indexes, and hypertable metadata |
| db_query | Passed; schema, seed, hypertable, indexes, and analytics executed |
| db_extensions_list | Passed; TimescaleDB 2.32.2 and timescaledb_toolkit 1.30.0 |

## CLI evidence

Tiger CLI v0.31.0 was found outside `PATH` and executed successfully:

- Authentication status: Logged in
- Auth method: OAuth
- Initial `tiger service list`: No services found
- Current `tiger service list`: one `tiger-ai-data-demo` DEV service

## Cloud resources

The `tiger-ai-data-demo` DEV service was created after explicit authorization. It has 0.5 CPU, 2 GB memory, 0 replicas, and is in `us-east-1`. Its password is stored in the system keyring and was not published.

## Integration status

- Tiger MCP development-agent integration: live data operations validated
- Direct backend PostgreSQL: not configured
- Runtime FastAPI MCP: not implemented
- Demo assistant: implemented and explicitly labeled
