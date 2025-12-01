
# Dashboard de Etiquetas HTML por Página

Este paquete incluye:
- `dashboard_etiquetas.py`: Script para procesar URLs y generar un dashboard interactivo.
- `pages-advanced.csv`: Archivo de ejemplo con URLs.

## Requisitos
- Python 3.x
- Librerías:
```
pip install pandas requests beautifulsoup4 plotly dash
```

## Cómo usar
1. Coloca tus URLs en `inventario.csv` (debe tener columna `URL`).
2. Ejecuta el script:
```
python dashboard_etiquetas.py
```
3. Abre el navegador en:
```
http://127.0.0.1:8050
```

## Funcionalidades
- Tabla interactiva con URL, etiqueta y contenido.
- Filtros por etiqueta y búsqueda de texto.
- Gráfico de frecuencia de etiquetas.
