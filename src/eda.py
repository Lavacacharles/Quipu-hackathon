from pathlib import Path
import sqlite3

data_dir=Path('data')
sqlite_file=data_dir/'raw'/'quipus.sqlite'
sqlite_file=r'hackaton-quipu-2026\dataset\raw\open-quipu\small\quipus.sqlite'
sqlite_file=r'hackaton-quipu-2026\dataset\raw\open-quipu\medium\quipus.sqlite'
sqlite_file=r'hackaton-quipu-2026\dataset\raw\open-quipu\large\quipus.sqlite'

# TABLE SCHEME
"""
(0, 'cord_id', 'TEXT', 1, None, 1)
(1, 'quipu_id', 'TEXT', 1, None, 0)
(2, 'record_index', 'INTEGER', 1, None, 0)
(3, 'recorded_order', 'INTEGER', 0, None, 0)
(4, 'total_value', 'INTEGER', 0, None, 0)
(5, 'color_pattern', 'TEXT', 0, None, 0)
(6, 'value_status', 'TEXT', 1, None, 0)
(7, 'color_status', 'TEXT', 1, None, 0)
(8, 'okr_level', 'INTEGER', 1, None, 0)
(9, 'parent_cord_id', 'TEXT', 0, None, 0)
(10, 'okr_classification', 'TEXT', 0, None, 0)
(11, 'okr_group_id', 'INTEGER', 0, None, 0)
(12, 'group_spacing_cm', 'REAL', 0, None, 0)
"""
consulta="""
SELECT recorded_order, color_pattern, total_value,
       okr_group_id, group_spacing_cm
FROM cord
WHERE quipu_id = 'QU0291' AND okr_id = 'KH0304'
ORDER BY recorded_order, cord_id
LIMIT 8;
"""

consulta = "PRAGMA table_info(cord);"

consulta="""
SELECT *
FROM cord
LIMIT 1;
"""

consulta="""
SELECT c.cord_id, c.parent_cord_id, c.okr_level,
 c.recorded_order, c.total_value, c.color_pattern,
 c.okr_classification, c.okr_group_id, c.group_spacing_cm
FROM quipu AS q
JOIN json_each(q.okr_ids) AS kh
JOIN cord AS c ON c.quipu_id = q.quipu_id
 AND c.record_index = CAST(kh.key AS INTEGER) + 1
WHERE q.quipu_id = 'QU0001' AND kh.value = 'KH0002'
ORDER BY c.okr_level, c.parent_cord_id, c.recorded_order, c.cord_id;
"""
with sqlite3.connect(str(sqlite_file)) as conexion:
    cursor = conexion.cursor() 
    cursor.execute(consulta)
    filas = cursor.fetchall()
    
    for fila in filas:
        print(fila)