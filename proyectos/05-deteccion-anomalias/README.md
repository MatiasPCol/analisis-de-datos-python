# 05 · Detección de anomalías *(en progreso)*

Encontrar ventas raras en una tabla: precios o cantidades que se salen de lo normal.

## Datos

12 ventas hechas a mano con dos valores extremos puestos a propósito: un precio de 900 (cuando los demás rondan 50) y una cantidad de 80 (cuando las demás van de 1 a 3).

## Lo que va hecho

- Calcular el ingreso de cada venta.
- Recorrer las columnas numéricas con `describe()` y mostrar la fila sospechosa de cada una con `idxmax` + `loc`.
- Explicar por qué los valores extremos suben el promedio pero casi no mueven la mediana.
- Contar cuántas ventas hizo cada vendedor con `value_counts`.

## Lo que sigue

Separar las anomalías de forma automática con el rango intercuartílico (IQR).

## Cómo correrlo

```bash
python deteccion_anomalias.py
```
