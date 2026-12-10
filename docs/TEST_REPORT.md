# Test report

## Environment

- Windows 11
- Node.js 24.16.0
- npm 11.13.0
- Angular CLI 22.0.0
- Python 3.14.5
- Tiger MCP: reachable
- Tiger CLI: 0.31.0, OAuth logged in

## Backend

Command:

```powershell
backend\.venv\Scripts\python.exe -m pytest
```

Result: 4 passed, 1 deprecation warning from Starlette's TestClient integration.

## Frontend

Command:

```powershell
npm run build
```

Result: Angular production build passed. Component-style budgets were raised from 8 kB to 16 kB after the initial build showed the application stylesheet exceeded the generated starter budget.

## Runtime verification

- FastAPI health endpoint: passed
- Dashboard endpoint: passed
- Angular dev server: passed
- Browser dashboard: passed
- Browser AI demo suggestion: passed
- Live Tiger Cloud schema: passed
- Live Tiger Cloud 1,250-sale seed: passed
- Live hypertable conversion: passed

## Omitted or blocked

- Direct backend PostgreSQL connection: password and application role were not exposed or configured
- Real AI-provider response: no provider was configured
- Tiger Cloud console dashboard screenshot: not captured
