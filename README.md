# Proyecto ETL sencilla con Python

## Descripción
Pipeline ETL desarrollado en Python que procesa datos de e-commerce para generar métricas de ventas y un dataset limpio optimizado para análisis.

## Estructura
- `data/`: Archivos CSV de entrada
- `etl.py`: Script principal del proceso ETL
- `output/`: Métricas y dataset procesado
- `README.md`: Documentación del proyecto

## Proceso ETL
**Extract**
- Lectura de archivos CSV desde `data/`

**Transform**
- Limpieza de valores nulos en campos críticos
- Detección de duplicados
- Conversión de tipos de datos (fechas)

**Load**
- Métricas en CSV (ventas por cliente y ventas por mes)
- Dataset limpio en formato Parquet y CSV

## Cómo ejecutar
```bash
pip install -r requirements.txt
python etl.py
```

## Notas
Este proyecto fue desarrollado con fines de aprendizaje y portafolio en ingeniería de datos.
