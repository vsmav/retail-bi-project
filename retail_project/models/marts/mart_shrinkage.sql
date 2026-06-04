WITH inv      AS (SELECT * FROM {{ source('raw', 'inventory') }}),
     products AS (SELECT * FROM {{ ref('stg_products') }}),
     stores   AS (SELECT * FROM {{ ref('stg_stores') }})

SELECT
    st.store_id,
    st.store_name,
    st.region,
    st.state,
    p.category,
    SUM(i.shrinkage_units)                                      AS total_shrinkage_units,
    ROUND(SUM(i.shrinkage_units * p.unit_cost), 2)              AS shrinkage_cost_usd,
    SUM(i.stock_on_hand)                                        AS total_stock,
    ROUND(SUM(i.shrinkage_units) * 100.0
          / NULLIF(SUM(i.stock_on_hand), 0), 2)                 AS shrinkage_rate_pct
FROM inv i
JOIN products p ON i.product_id = p.product_id
JOIN stores  st ON i.store_id   = st.store_id
GROUP BY 1,2,3,4,5

