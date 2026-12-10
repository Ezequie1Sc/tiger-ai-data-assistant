# Tiger AI Data Assistant

Tiger AI Data Assistant is a local-first sales analytics demonstration built for the MLH Global Hack Week Open Source challenge. It combines a FastAPI analytics API, an Angular dashboard, PostgreSQL/TimescaleDB SQL assets, and a clear separation between demo behavior, direct PostgreSQL access, and Tiger MCP integration.

## Motivation

The project demonstrates how an AI agent can inspect and operate on Tiger Cloud while keeping destructive infrastructure changes, credentials, and billing decisions under explicit human control.

## Features

- Revenue, sales count, and average-ticket dashboard
- Daily trend, top-product, and branch-performance views
- Responsive light/dark Angular interface
- Demo AI assistant with visible demo mode, source, SQL, and execution timing
- Parameter-limited, read-only-oriented API design
- PostgreSQL schema and 90-day fictional sales seed
- TimescaleDB hypertable, index, and analytical SQL assets
- OpenAPI documentation
- pytest API tests

## Stack

- Python 3.14
- FastAPI
- Angular 22
- TypeScript
- PostgreSQL
- TimescaleDB
- Tiger CLI and Tiger MCP
- pytest

## Architecture

```mermaid
flowchart LR
  UI[Angular dashboard] -->|REST| API[FastAPI]
  API -->|Demo mode| DEMO[Fictional in-memory dataset]
  API -. authorized direct connection .-> PG[(PostgreSQL / TimescaleDB)]
  AGENT[Copilot / Tiger MCP] --> CLOUD[Tiger Cloud MCP tools]
  AGENT --> DOCS[Tiger official documentation]
  CLOUD -. db_schema/db_query .-> PG
```

## Local setup

### Prerequisites

- Node.js 24+
- Angular CLI 22+
- Python 3.11+
- Optional: PostgreSQL/TimescaleDB service authorized by the user

### Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install fastapi "uvicorn[standard]" pydantic-settings pytest httpx
uvicorn app.main:app --reload --port 8000
```

### Frontend

```powershell
cd frontend
npm install
npm start
```

Open `http://127.0.0.1:4200`.

## Environment

Copy `.env.example` to `.env`. Never commit real credentials. The default `DEMO_MODE=true` makes it explicit that data is fictional and no AI or cloud provider is being represented as active.

## Example API requests

```powershell
curl.exe http://127.0.0.1:8000/health
curl.exe "http://127.0.0.1:8000/api/v1/dashboard?days=30"
curl.exe "http://127.0.0.1:8000/api/v1/products/top?limit=10"
curl.exe -X POST http://127.0.0.1:8000/api/v1/assistant/query `
  -H "Content-Type: application/json" `
  -d '{\"question\":\"Which branch generated more revenue?\",\"limit\":10}'
```

OpenAPI is available at `http://127.0.0.1:8000/docs`.

## Database scripts

The SQL assets are intentionally not executed against a cloud service automatically.

1. `database/01_schema.sql`
2. `database/02_seed.sql`
3. `database/03_hypertables.sql`
4. `database/04_indexes.sql`
5. `database/05_analytics.sql`

Use `database/06_cleanup.sql` only after explicit authorization and only for the demo database.

## Tiger Cloud status

Validated:

- Tiger MCP `service_list` completed successfully.
- Tiger CLI v0.31.0 was located and executed successfully.
- Tiger CLI OAuth authentication status reports logged in.
- Tiger CLI `service list` now reports the DEV service `tiger-ai-data-demo`.
- Tiger MCP documentation search completed.
- `get_context` completed for the Tiger MCP reference, hypertable indexes, and common tasks.
- TimescaleDB setup skill and index guidance were loaded.
- Live `db_schema` confirms a 14-chunk `sale_events` hypertable with columnstore enabled.
- Live `db_query` confirmed 1,250 sales, 1,250 sale items, and 2,452 sale events.
- Live `db_extensions_list` confirms TimescaleDB 2.32.2 and timescaledb_toolkit 1.30.0.

Not yet validated:

- Runtime MCP integration from FastAPI
- Direct backend-to-PostgreSQL credentials and pool configuration
- Real AI-provider integration

The DEV service was created only after explicit authorization and is tagged `DEV`.

## Testing

Real local results are recorded in `docs/TEST_REPORT.md`. The backend currently reports 4 passing pytest tests. The Angular production build succeeds. Browser verification confirmed the dashboard and demo assistant locally.

## Screenshots

Real local screenshots are available:

- [Desktop dashboard](docs/screenshots/dashboard.png)
- [Desktop assistant](docs/screenshots/assistant.png)
- [Mobile dashboard](docs/screenshots/dashboard-mobile.png)

## Limitations

- Assistant responses are deterministic demo responses, not model-generated answers.
- The backend is not directly connected to PostgreSQL until credentials and an authorized service exist.
- Runtime MCP calls are not embedded in FastAPI.
- The seed is fictional and clearly labeled as demo data.

## Acknowledgments

- Tiger Data
- Major League Hacking
- TimescaleDB community
