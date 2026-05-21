
  
    

    create table "iceberg"."demo"."sales_summary"
      
      
    as (
      SELECT
    product,
    SUM(amount) AS total_sales
FROM sales_iceberg
GROUP BY product
    );

  