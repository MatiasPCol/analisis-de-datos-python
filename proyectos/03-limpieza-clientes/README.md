# 03 · Limpieza de datos de clientes

Dejar lista para analizar una tabla de clientes llena de errores.

## Datos

Una tabla de 12 clientes hecha a mano, con errores puestos a propósito: espacios y mayúsculas por todo lado, ciudades sin tilde, edades con texto (`"abc"`, vacío), compras faltantes, fechas en varios formatos, una fecha que dice `"fecha"` y un cliente repetido.

## Qué hice

1. **Diagnóstico:** `head`, `info`, `isnull().sum()` y `duplicated()`.
2. **Texto:** `.str.strip().str.title()` en nombre y ciudad, y `replace` para poner las tildes (Bogotá, Medellín).
3. **Edad:** `pd.to_numeric(errors="coerce")`, relleno con la mediana y paso a `int8`.
4. **Compras:** relleno con la mediana y paso a `int32`. Usé la mediana porque una compra muy alta subiría el promedio.
5. **Fechas:** `pd.to_datetime(format="mixed")` para leer todos los formatos, y la columna `mes` en `UInt8`, que acepta vacíos.
6. **Duplicados:** `drop_duplicates().reset_index(drop=True)`.
7. Puse `"Sin nombre"` donde faltaba el nombre y guardé el resultado en `clientes_limpio.csv`.

## Resultado

Quedaron 11 clientes (se quitó el repetido) con texto, números y fechas en orden. La única fecha imposible de recuperar (`"fecha"`) quedó vacía (`NaT`) en vez de inventarla.

## Cómo correrlo

```bash
python limpieza_clientes.py
```
