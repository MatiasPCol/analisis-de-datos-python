# Aprendiendo librerías: NumPy y Pandas

Aquí guardo mis prácticas y proyectos de análisis y limpieza de datos con Python, NumPy y Pandas. Los voy haciendo mientras estudio el Técnico en Programación de Software del SENA.

## Proyectos

| # | Proyecto | Qué se practica |
|---|----------|-----------------|
| 01 | [Análisis de ventas](proyectos/01-analisis-ventas) | `merge`, columnas calculadas, percentil 75 con `np.percentile`, tablas dinámicas, conclusiones calculadas con código |
| 02 | [Análisis de un restaurante](proyectos/02-analisis-restaurante) | `agg`, propinas por mesero, franjas horarias con `np.select`, `pivot_table` con totales, exportar a CSV |
| 03 | [Limpieza de datos de clientes](proyectos/03-limpieza-clientes) | Texto sucio, números con errores, fechas en varios formatos, duplicados, relleno con mediana |
| 04 | [Limpieza de datos de productos](proyectos/04-limpieza-productos) | Relleno con la mediana de cada categoría, duplicados escondidos en el texto |
| 05 | [Detección de anomalías](proyectos/05-deteccion-anomalias) *(en progreso)* | `describe`, `idxmax`, por qué la mediana aguanta mejor los valores extremos |

Cada carpeta tiene su propio README con el objetivo, los pasos y los resultados.

## Cómo correrlos

```bash
pip install -r requirements.txt
cd proyectos/01-analisis-ventas
python analisis_ventas.py
```

Se necesita Python 3.12 o más nuevo, porque algunos f-strings usan comillas dobles adentro.

## Sobre los datos

Todos los datos son simulados con `np.random` (con semilla, para que salgan siempre iguales) o son tablas pequeñas hechas a mano para practicar. No son datos reales de personas ni de empresas.

## Otras carpetas

- `clases/`: primeras prácticas de NumPy.

## Herramientas

Python · NumPy · Pandas · Git

---

Matías Palacio · [github.com/MatiasPCol](https://github.com/MatiasPCol)
