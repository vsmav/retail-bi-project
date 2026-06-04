SELECT
    product_id,
    product_name,
    category,
    unit_cost,
    unit_price,
    ROUND(unit_price - unit_cost, 2) AS unit_margin
FROM {{ source('raw', 'products') }}

