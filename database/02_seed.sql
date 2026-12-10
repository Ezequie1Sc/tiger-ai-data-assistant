BEGIN;

TRUNCATE TABLE sale_events, sale_items, sales, products, branches, categories RESTART IDENTITY CASCADE;

INSERT INTO categories (name, description) VALUES
    ('Electronics', 'Fictional consumer electronics'),
    ('Office', 'Fictional office and stationery supplies'),
    ('Home', 'Fictional home products'),
    ('Sports', 'Fictional sporting goods');

INSERT INTO branches (name, city) VALUES
    ('North Hub', 'Seattle'),
    ('Central Hub', 'Chicago'),
    ('South Hub', 'Austin'),
    ('West Hub', 'Los Angeles');

INSERT INTO products (category_id, name, sku, unit_price) VALUES
    (1, 'Aurora Headphones', 'DEM-AU-001', 129.00),
    (1, 'Nova Smartwatch', 'DEM-NV-002', 249.00),
    (1, 'Pulse Speaker', 'DEM-PS-003', 89.00),
    (2, 'Lumen Desk Lamp', 'DEM-LD-004', 59.00),
    (2, 'Graphite Notebook Set', 'DEM-GN-005', 24.00),
    (3, 'Terra Coffee Maker', 'DEM-TC-006', 149.00),
    (3, 'Cloud Linen Set', 'DEM-CL-007', 119.00),
    (4, 'Stride Training Mat', 'DEM-ST-008', 44.00),
    (4, 'Orbit Water Bottle', 'DEM-OW-009', 19.00);

INSERT INTO sales (branch_id, sold_at, channel, status)
SELECT
    1 + (gs % 4),
    (CURRENT_DATE - 89)::timestamptz
      + gs * INTERVAL '106 minutes'
      + ((gs * 37) % 840) * INTERVAL '1 minute',
    CASE WHEN gs % 3 = 0 THEN 'web' ELSE 'store' END,
    CASE WHEN gs % 41 = 0 THEN 'cancelled'
         WHEN gs % 67 = 0 THEN 'refunded'
         ELSE 'completed' END
FROM generate_series(1, 1250) AS gs;

INSERT INTO sale_items (sale_id, product_id, quantity, unit_price, discount)
SELECT
    s.sale_id,
    1 + ((s.sale_id * 7) % 9),
    1 + ((s.sale_id * 3) % 4),
    p.unit_price,
    CASE WHEN s.sale_id % 10 = 0 THEN ROUND(p.unit_price * 0.10, 2) ELSE 0 END
FROM sales s
JOIN products p ON p.product_id = 1 + ((s.sale_id * 7) % 9);

INSERT INTO sale_events (sale_id, event_type, event_time, metadata)
SELECT sale_id, 'created', sold_at, '{"source":"fictional-demo"}'::jsonb
FROM sales;

INSERT INTO sale_events (sale_id, event_type, event_time, metadata)
SELECT sale_id, 'paid',
       sold_at + INTERVAL '2 minutes',
       '{"source":"fictional-demo","payment":"demo"}'::jsonb
FROM sales
WHERE status = 'completed';

COMMIT;
