SELECT
    sale_id,
    sale_date,
    store_id,
    product_id,
    quantity_sold,
    discount_pct,
    YEAR(sale_date)      AS sale_year,
    MONTH(sale_date)     AS sale_month,
    DAYOFWEEK(sale_date) AS day_of_week
FROM {{ source('raw', 'sales') }}

