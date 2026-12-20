
{{ config(materialized='table') }}

WITH stores AS (

    SELECT 1 AS STORE_ID, 'Store_A' AS STORE_NAME,
           27.1767 AS LAT, 78.0081 AS LON

    UNION ALL

    SELECT 2, 'Store_B', 27.1844, 78.0155

    UNION ALL

    SELECT 3, 'Store_C', 27.1908, 78.0084

),

device_store_visits AS (

    SELECT DISTINCT
        g.DEVICE_ID,
        s.STORE_ID,
        s.STORE_NAME

    FROM GEOPULSE_DB.RAW.RAW_GPS_PINGS g

    CROSS JOIN stores s

    WHERE ST_DISTANCE(
        g.LOCATION,
        TO_GEOGRAPHY(
            ST_MAKEPOINT(s.LON, s.LAT)
        )
    ) <= 500

),

store_pairs AS (

    SELECT
        a.STORE_ID AS STORE_A_ID,
        a.STORE_NAME AS STORE_A,
        b.STORE_ID AS STORE_B_ID,
        b.STORE_NAME AS STORE_B,
        COUNT(DISTINCT a.DEVICE_ID) AS SHARED_VISITORS

    FROM device_store_visits a

    JOIN device_store_visits b
        ON a.DEVICE_ID = b.DEVICE_ID
        AND a.STORE_ID < b.STORE_ID

    GROUP BY 1, 2, 3, 4

)

SELECT *
FROM store_pairs
ORDER BY SHARED_VISITORS DESC
