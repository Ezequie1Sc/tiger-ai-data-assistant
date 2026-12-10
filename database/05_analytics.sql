-- Revenue trend by day
SELECT
    time_bucket(INTERVAL '1 day', s.sold_at) AS bucket,
    SUM(si.quantity * si.unit_price - si.discount) AS revenue,
    COUNT(DISTINCT s.sale_id) AS sales_count
FROM sales s
JOIN sale_items si ON si.sale_id = s.sale_id
WHERE s.status = 'completed'
GROUP BY bucket
ORDER BY bucket DESC;

-- Top products
SELECT p.name,
       SUM(si.quantity) AS units_sold,
       SUM(si.quantity * si.unit_price - si.discount) AS revenue
FROM sale_items si
JOIN products p ON p.product_id = si.product_id
JOIN sales s ON s.sale_id = si.sale_id
WHERE s.status = 'completed'
GROUP BY p.product_id, p.name
ORDER BY revenue DESC
LIMIT 10;

-- Branch performance
SELECT b.name,
       COUNT(DISTINCT s.sale_id) AS sales_count,
       SUM(si.quantity * si.unit_price - si.discount) AS revenue
FROM branches b
JOIN sales s ON s.branch_id = b.branch_id
JOIN sale_items si ON si.sale_id = s.sale_id
WHERE s.status = 'completed'
GROUP BY b.branch_id, b.name
ORDER BY revenue DESC;
