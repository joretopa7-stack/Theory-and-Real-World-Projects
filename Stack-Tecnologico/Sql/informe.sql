-- Estas órdenes pertenecen a la consola sqlite3 y van sin punto y coma.
.bail on
.mode csv
-- STRICT comprueba la afinidad de tipos y CHECK restringe los estados.
CREATE TABLE eventos (
    id INTEGER PRIMARY KEY,
    servicio TEXT NOT NULL,
    estado INTEGER NOT NULL CHECK (estado BETWEEN 100 AND 599)
) STRICT;

-- Cada tupla respeta el orden de las columnas declaradas.
INSERT INTO eventos (id, servicio, estado) VALUES
    (1, 'api', 200), (2, 'api', 500), (3, 'api', 503), (4, 'web', 404);

-- COUNT cuenta todas las filas y SUM añade uno solo por error.
SELECT servicio, COUNT(*) AS total,
       SUM(CASE WHEN estado >= 500 THEN 1 ELSE 0 END) AS fallos
FROM eventos
GROUP BY servicio  -- Forma un grupo por nombre de servicio.
HAVING SUM(CASE WHEN estado >= 500 THEN 1 ELSE 0 END) >= 2
ORDER BY servicio; -- Orden determinista, incluso con varios grupos.
