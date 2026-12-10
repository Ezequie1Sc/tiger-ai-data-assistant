from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from random import Random


def build_demo_dataset() -> dict:
    rng = Random(2026)
    products = [
        ("Aurora Headphones", "Electronics", 129.00),
        ("Nova Smartwatch", "Electronics", 249.00),
        ("Pulse Speaker", "Electronics", 89.00),
        ("Lumen Desk Lamp", "Office", 59.00),
        ("Graphite Notebook Set", "Office", 24.00),
        ("Terra Coffee Maker", "Home", 149.00),
        ("Cloud Linen Set", "Home", 119.00),
        ("Stride Training Mat", "Sports", 44.00),
        ("Orbit Water Bottle", "Sports", 19.00),
    ]
    branches = ["North Hub", "Central Hub", "South Hub", "West Hub"]
    today = date.today()
    start = today - timedelta(days=89)
    trends = []
    sales = []
    hourly = [0] * 24

    for day_offset in range(90):
        day = start + timedelta(days=day_offset)
        count = 10 + rng.randint(2, 12)
        for sale_index in range(count):
            hour = rng.randrange(8, 22)
            hourly[hour] += 1
            branch = branches[rng.randrange(len(branches))]
            product_name, category, price = products[rng.randrange(len(products))]
            quantity = rng.randint(1, 4)
            revenue = round(price * quantity * rng.choice([0.9, 0.95, 1.0]), 2)
            sales.append({
                "date": day.isoformat(),
                "sold_at": datetime.combine(day, datetime.min.time(), tzinfo=timezone.utc).replace(hour=hour).isoformat(),
                "branch": branch,
                "product": product_name,
                "category": category,
                "quantity": quantity,
                "revenue": revenue,
            })

    totals_by_day: dict[str, dict] = {}
    for sale in sales:
        entry = totals_by_day.setdefault(sale["date"], {"revenue": 0.0, "count": 0})
        entry["revenue"] += sale["revenue"]
        entry["count"] += 1
    for day, values in totals_by_day.items():
        trends.append({
            "date": day,
            "revenue": round(values["revenue"], 2),
            "sales_count": values["count"],
        })
    trends.sort(key=lambda row: row["date"])

    product_totals = {}
    branch_totals = {}
    for sale in sales:
        product_totals[sale["product"]] = product_totals.get(sale["product"], 0.0) + sale["revenue"]
        branch_totals[sale["branch"]] = branch_totals.get(sale["branch"], 0.0) + sale["revenue"]

    top_products = [
        {"name": name, "revenue": round(revenue, 2)}
        for name, revenue in sorted(product_totals.items(), key=lambda item: item[1], reverse=True)
    ]
    branches_performance = [
        {"name": name, "revenue": round(revenue, 2)}
        for name, revenue in sorted(branch_totals.items(), key=lambda item: item[1], reverse=True)
    ]

    total_revenue = round(sum(sale["revenue"] for sale in sales), 2)
    total_sales = len(sales)
    return {
        "source": "fictional-demo",
        "sales": sales,
        "trends": trends,
        "top_products": top_products,
        "branches": branches_performance,
        "hourly": [{"hour": index, "sales_count": count} for index, count in enumerate(hourly)],
        "summary": {
            "total_revenue": total_revenue,
            "total_sales": total_sales,
            "average_ticket": round(total_revenue / total_sales, 2),
        },
    }
