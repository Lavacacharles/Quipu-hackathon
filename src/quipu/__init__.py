"""Paquete de análisis Quipu, Nivel 1 (compatibilidad con el modelo de Huánuco).

Módulos:
- io: carga del corpus (medium) y del modelo oficial (E1), filtrado de colgantes (C7), colores y flags (C1, C2).
- features: variables intrínsecas por ficha (05 §9.A), funciones puras.
- registry: metadatos de cada variable para el buscador visual (E2).
- similarity: similitud por variable contra el modelo, con evidencia (05 §9.B, S2).
- scoring: combinación con pesos, contribuciones y puertas C1–C4 (05 §2.1, S2).
- front_export: paquetes `combined_neighbors` y ranking para el visor React (S2).
"""
