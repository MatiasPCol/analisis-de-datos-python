# 04 · Limpieza de datos de productos

Un refuerzo del proyecto 03, esta vez sin pistas de qué métodos usar: limpiar una tabla de productos y decidir cómo rellenar los precios que faltan.

## Datos

Una tabla de 9 productos hecha a mano con texto sucio, precios con texto (`"abc"`, vacío), stock faltante, fechas en varios formatos (incluido `"dato malo"`), un producto sin nombre y un producto repetido escondido.

## Qué hice

1. Diagnóstico inicial con `info`, `duplicated` e `isnull`.
2. Texto con formato de nombre propio (`.str.strip().str.title()`).
3. Precio a número con `pd.to_numeric(errors="coerce")`, stock y fechas con sus tipos correctos.
4. Quité los duplicados **antes** de calcular las medianas, para que el repetido no pesara doble.
5. Rellené cada precio faltante con la **mediana de su categoría**, y con la mediana general cuando la categoría no tenía ningún precio real (Muebles).
6. Puse `"Sin nombre"`, guardé `productos_limpio.csv` y cerré con `info()`.

## Lo que encontré

- Al principio `duplicated()` decía **0** duplicados, y después de limpiar el texto y las fechas apareció **1**. El duplicado estaba escondido detrás de los espacios, las mayúsculas y los formatos de fecha distintos.
- Elegí la mediana y no el promedio porque el monitor de $620.000 subiría mucho el promedio.
- La silla quedó en $107.500, pero ese precio es una estimación, no su precio real.

## Cómo correrlo

```bash
python limpieza_productos.py
```
