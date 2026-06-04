WITH sales    AS (SELECT * FROM {{ ref('stg_sales') }}),
     products AS (SELECT * FROM {{ ref('stg_products') }}),
     stores   AS (SELECT * FROM {{ ref('stg_stores') }})

SELECT
    s.sale_date,
    s.sale_year,
    s.sale_month,
    st.store_id,
    st.store_name,
    st.region,
    st.state,
    st.store_type,
    p.category,
    SUM(s.quantity_sold)                                AS total_units_sold,
    ROUND(SUM(s.quantity_sold * p.unit_price), 2)       AS gross_revenue,
    ROUND(SUM(s.quantity_sold * p.unit_cost),  2)       AS total_cogs,
    ROUND(SUM(s.quantity_sold * p.unit_price)
        - SUM(s.quantity_sold * p.unit_cost),  2)       AS gross_profit,
    ROUND(AVG(s.discount_pct), 2)                       AS avg_discount_pct
FROM sales s
JOIN products p ON s.product_id = p.product_id
JOIN stores  st ON s.store_id   = st.store_id
GROUP BY 1,2,3,4,5,6,7,8,9

