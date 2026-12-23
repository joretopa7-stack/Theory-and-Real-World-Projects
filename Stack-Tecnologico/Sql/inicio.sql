WITH tiempos(ms) AS (
    VALUES (80), (120)
)
SELECT SUM(ms)
FROM tiempos;
