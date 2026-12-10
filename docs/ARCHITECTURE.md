# Architecture

## Components

1. Angular 22 dashboard
2. FastAPI REST API
3. In-memory fictional demo dataset
4. Optional PostgreSQL/TimescaleDB connection
5. Tiger MCP tools used by the development agent
6. Optional future runtime AI provider

## Integration boundaries

### MCP in VS Code

Validated for `service_list`, `search_docs`, `get_context`, and TimescaleDB skill access.

### Direct backend PostgreSQL

Not active. It will require a database role, connection URL, pooling configuration, and explicit authorization.

### Runtime assistant MCP

Not active. The FastAPI assistant intentionally identifies its provider as `demo`.

## Data flow

```mermaid
sequenceDiagram
  participant U as User
  participant F as Angular
  participant A as FastAPI
  participant D as Demo dataset
  U->>F: Open dashboard
  F->>A: GET /api/v1/dashboard
  A->>D: Aggregate fictional sales
  D-->>A: Metrics
  A-->>F: JSON
  F-->>U: Visualized results
```
