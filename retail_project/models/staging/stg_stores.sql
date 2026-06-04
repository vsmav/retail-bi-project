SELECT
    store_id,
    UPPER(store_name) AS store_name,
    region,
    state,
    store_type
FROM {{ source('raw', 'stores') }}

