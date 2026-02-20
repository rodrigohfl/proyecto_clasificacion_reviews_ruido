proyecto_clasificacion_reviews_ruido

objetivo
clasificar reseñas de hoteles (booking u otra fuente) para detectar menciones de ruido y diferenciar:
1) ruido atribuible al hotel (obras, mantenimiento, staff, instalaciones, huéspedes dentro, elevadores, pasillos, etc.)
2) ruido atribuible al entorno externo cercano (bares, antros, tráfico, construcción externa, vecinos, calle, música de establecimientos, etc.)
3) sin mención relevante de ruido

estructura
- notebooks/: exploración y experimentos
- src/ruido/: pipeline reusable (data, features, modelos, evaluación)
- configs/: parámetros (paths, seeds, labels)
- labels/: guías de etiquetado y conjuntos etiquetados
- reports/: resultados y figuras (figures local)

reglas de repositorio
- no subir data cruda ni modelos entrenados grandes
- mantener semillas y versiones para reproducibilidad
