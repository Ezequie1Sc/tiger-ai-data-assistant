-- Run after the schema and seed scripts on a TimescaleDB-enabled PostgreSQL service.
TRUNCATE TABLE sale_events;
SELECT create_hypertable('sale_events', 'event_time', if_not_exists => TRUE);

ALTER TABLE sale_events SET (
    timescaledb.enable_columnstore = true,
    timescaledb.segmentby = 'event_type',
    timescaledb.orderby = 'event_time DESC'
);

INSERT INTO sale_events (sale_id, event_type, event_time, metadata)
SELECT sale_id, 'created', sold_at, '{"source":"fictional-demo"}'::jsonb
FROM sales;

INSERT INTO sale_events (sale_id, event_type, event_time, metadata)
SELECT sale_id, 'paid', sold_at + INTERVAL '2 minutes',
       '{"source":"fictional-demo","payment":"demo"}'::jsonb
FROM sales
WHERE status = 'completed';
