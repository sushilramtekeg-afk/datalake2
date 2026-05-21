SELECT
    product,
    SUM(amount) AS total_sales
FROM sales_iceberg
GROUP BY product