
{{ config(materialized='table') }}

SELECT
    c.STORE_A,
    c.STORE_B,
    c.SHARED_VISITORS,
    a.UNIQUE_VISITORS AS STORE_A_VISITORS,
    b.UNIQUE_VISITORS AS STORE_B_VISITORS,

    ROUND(
        100.0 * c.SHARED_VISITORS /
        NULLIF(a.UNIQUE_VISITORS, 0),
        2
    ) AS STORE_A_OVERLAP_PERCENT,

    ROUND(
        100.0 * c.SHARED_VISITORS /
        NULLIF(b.UNIQUE_VISITORS, 0),
        2
    ) AS STORE_B_OVERLAP_PERCENT

FROM {{ ref('mart_store_cannibalization') }} c

JOIN {{ ref('mart_store_footfall') }} a
    ON c.STORE_A_ID = a.STORE_ID

JOIN {{ ref('mart_store_footfall') }} b
    ON c.STORE_B_ID = b.STORE_ID
