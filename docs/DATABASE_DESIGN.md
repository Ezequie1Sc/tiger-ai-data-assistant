# Database design

## Entities

- `categories`
- `branches`
- `products`
- `sales`
- `sale_items`
- `sale_events`

## Temporal table

`sale_events.event_time` is the partitioning column for the TimescaleDB hypertable. It uses `TIMESTAMPTZ`, an append-only event pattern, and a composite primary key including the time column.

## Index strategy

- `sales(sold_at DESC)`
- `sales(branch_id, sold_at DESC)`
- `sale_items(sale_id)`
- `sale_items(product_id)`
- `sale_events(sale_id, event_time DESC)`

Indexes should be reviewed against real query plans before production use.

## Seed

The seed creates 1,250 sales across 90 rolling days and at least one sale-item row for each sale. All entities and labels are fictional.

## Hypertable setup

Run the schema and seed first, then `03_hypertables.sql` on a TimescaleDB-enabled database. Compression and retention are not enabled with guessed retention periods.
