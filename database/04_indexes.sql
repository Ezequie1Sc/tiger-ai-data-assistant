CREATE INDEX IF NOT EXISTS idx_sales_sold_at
    ON sales (sold_at DESC);

CREATE INDEX IF NOT EXISTS idx_sales_branch_sold_at
    ON sales (branch_id, sold_at DESC);

CREATE INDEX IF NOT EXISTS idx_sale_items_sale
    ON sale_items (sale_id);

CREATE INDEX IF NOT EXISTS idx_sale_items_product
    ON sale_items (product_id);

CREATE INDEX IF NOT EXISTS idx_sale_events_sale_time
    ON sale_events (sale_id, event_time DESC);
