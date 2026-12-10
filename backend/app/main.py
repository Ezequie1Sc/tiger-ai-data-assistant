import logging
import time
from datetime import date, timedelta
from typing import Literal

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from .config import settings
from .demo_data import build_demo_dataset

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
logger = logging.getLogger("tiger-ai-data-assistant")

app = FastAPI(
    title="Tiger AI Data Assistant",
    version="0.1.0",
    description="A reproducible fictional sales analytics API with optional Tiger Cloud integration.",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.cors_origins.split(",")],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

DEMO = build_demo_dataset()


class AssistantQuery(BaseModel):
    question: str = Field(min_length=3, max_length=500)
    limit: int = Field(default=10, ge=1, le=50)


class AssistantResponse(BaseModel):
    answer: str
    mode: Literal["demo", "tiger-mcp", "direct-postgres"]
    source: str
    data: list[dict] = Field(default_factory=list)
    sql: str | None = None
    execution_ms: float


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    logger.warning("HTTP %s %s", exc.status_code, request.url.path)
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


@app.middleware("http")
async def request_logging(request: Request, call_next):
    started = time.perf_counter()
    response = await call_next(request)
    logger.info(
        "method=%s path=%s status=%s duration_ms=%.2f",
        request.method,
        request.url.path,
        response.status_code,
        (time.perf_counter() - started) * 1000,
    )
    return response


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "demo_mode": settings.demo_mode,
        "database_configured": bool(settings.database_url),
        "tiger_cloud_connected": False,
        "ai_provider": settings.ai_provider,
    }


@app.get("/api/v1/dashboard")
def dashboard(days: int = Query(default=30, ge=1, le=90)) -> dict:
    cutoff = (date.today() - timedelta(days=days - 1)).isoformat()
    filtered_sales = [row for row in DEMO["sales"] if row["date"] >= cutoff]
    revenue = round(sum(row["revenue"] for row in filtered_sales), 2)
    count = len(filtered_sales)
    product_totals: dict[str, dict[str, float | int]] = {}
    branch_totals: dict[str, dict[str, float | int]] = {}
    for row in filtered_sales:
        product = product_totals.setdefault(row["product"], {"revenue": 0.0, "units_sold": 0})
        product["revenue"] += row["revenue"]
        product["units_sold"] += row["quantity"]

        branch = branch_totals.setdefault(row["branch"], {"revenue": 0.0, "sales_count": 0})
        branch["revenue"] += row["revenue"]
        branch["sales_count"] += 1

    return {
        "source": "fictional-demo",
        "summary": {
            "total_revenue": revenue,
            "total_sales": count,
            "average_ticket": round(revenue / count, 2) if count else 0.0,
        },
        "trends": [row for row in DEMO["trends"] if row["date"] >= cutoff],
        "top_products": [
            {"name": name, **values}
            for name, values in sorted(
                product_totals.items(),
                key=lambda item: item[1]["revenue"],
                reverse=True,
            )[:10]
        ],
        "branches": [
            {"name": name, **values}
            for name, values in sorted(
                branch_totals.items(),
                key=lambda item: item[1]["revenue"],
                reverse=True,
            )
        ],
    }


@app.get("/api/v1/sales")
def sales(limit: int = Query(default=50, ge=1, le=200)) -> dict:
    return {"source": "fictional-demo", "items": DEMO["sales"][-limit:]}


@app.get("/api/v1/sales/trends")
def sales_trends(days: int = Query(default=30, ge=1, le=90)) -> dict:
    cutoff = (date.today() - timedelta(days=days - 1)).isoformat()
    return {
        "source": "fictional-demo",
        "items": [row for row in DEMO["trends"] if row["date"] >= cutoff],
    }


@app.get("/api/v1/products/top")
def top_products(limit: int = Query(default=10, ge=1, le=50)) -> dict:
    return {"source": "fictional-demo", "items": DEMO["top_products"][:limit]}


@app.get("/api/v1/branches/performance")
def branch_performance(limit: int = Query(default=10, ge=1, le=50)) -> dict:
    return {"source": "fictional-demo", "items": DEMO["branches"][:limit]}


@app.get("/api/v1/analytics/hourly")
def hourly() -> dict:
    return {"source": "fictional-demo", "items": DEMO["hourly"]}


@app.get("/api/v1/analytics/daily")
def daily(days: int = Query(default=30, ge=1, le=90)) -> dict:
    cutoff = (date.today() - timedelta(days=days - 1)).isoformat()
    return {
        "source": "fictional-demo",
        "items": [row for row in DEMO["trends"] if row["date"] >= cutoff],
    }


@app.post("/api/v1/assistant/query", response_model=AssistantResponse)
def assistant_query(payload: AssistantQuery) -> AssistantResponse:
    started = time.perf_counter()
    question = payload.question.lower()

    if "hour" in question or "horario" in question:
        answer = "The fictional demo has peak recorded sales in the displayed hourly distribution."
        data = DEMO["hourly"]
        sql = "SELECT EXTRACT(HOUR FROM sold_at) AS hour, COUNT(*) FROM demo_sales GROUP BY 1 ORDER BY 1;"
    elif "branch" in question or "sucursal" in question:
        answer = "The branch with the highest fictional revenue is listed first."
        data = DEMO["branches"][:payload.limit]
        sql = "SELECT branch_name, SUM(revenue) FROM demo_sales GROUP BY branch_name ORDER BY 2 DESC LIMIT :limit;"
    elif "trend" in question or "semana" in question or "30" in question or "ventas" in question:
        answer = "The 30-day fictional sales trend is presented in the data series."
        data = DEMO["trends"][-30:]
        sql = "SELECT time_bucket('1 day', sold_at), SUM(revenue) FROM sales GROUP BY 1 ORDER BY 1;"
    else:
        answer = "The fictional top products are listed in descending revenue."
        data = DEMO["top_products"][:payload.limit]
        sql = "SELECT product_name, SUM(revenue) FROM demo_sales GROUP BY product_name ORDER BY 2 DESC LIMIT :limit;"

    return AssistantResponse(
        answer=answer,
        mode="demo",
        source="fictional-demo",
        data=data,
        sql=sql,
        execution_ms=round((time.perf_counter() - started) * 1000, 3),
    )
