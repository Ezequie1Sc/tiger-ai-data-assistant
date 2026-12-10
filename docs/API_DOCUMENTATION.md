# API documentation

OpenAPI is available at `/docs` when FastAPI is running.

## Endpoints

- `GET /health`
- `GET /api/v1/dashboard?days=30`
- `GET /api/v1/sales?limit=50`
- `GET /api/v1/sales/trends?days=30`
- `GET /api/v1/products/top?limit=10`
- `GET /api/v1/branches/performance?limit=10`
- `GET /api/v1/analytics/hourly`
- `GET /api/v1/analytics/daily?days=30`
- `POST /api/v1/assistant/query`

## Assistant contract

```json
{
  "question": "Which branch generated more revenue?",
  "limit": 10
}
```

The demo response identifies `mode: "demo"` and `source: "fictional-demo"`; it must not be interpreted as model or live database output.
