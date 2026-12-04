# notas-api

API pequeña en Python (solo biblioteca estándar) que calcula el promedio de notas de un
estudiante y el ranking del curso. Escala vigesimal: aprueba con 11.

## Ejecutar

```
python app.py
```

Escucha en `http://127.0.0.1:8000`.

## Rutas

| Ruta | Qué devuelve |
|---|---|
| `GET /api/promedio?notas=14,16,12,18` | Promedio y estado (aprobado, bueno, excelente...) |
| `GET /api/estudiante?codigo=U24300005` | Promedio de un estudiante del curso |
| `GET /api/ranking` | Los 10 mejores promedios del curso |

## Pruebas

```
python -m unittest
```
