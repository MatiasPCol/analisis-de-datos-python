# 01 · Análisis de ventas

Analizar un año de ventas de una tienda de tecnología para saber qué producto, qué ciudad y qué mes dejan más plata.

## Datos

1.000 ventas simuladas de 2026 (`np.random.default_rng(42)`) en Pereira, Cali, Medellín y Bogotá, con cuatro productos: mouse, teclado, monitor y audífonos. Los precios van en una tabla aparte.

## Qué hice

1. Uní las ventas con la tabla de precios usando `merge` (`how="left"`).
2. Ajusté los tipos de datos (`category`, `int8`) para que ocupen menos memoria.
3. Calculé el ingreso de cada venta (cantidad × precio) y el mes.
4. Separé las ventas en grandes y pequeñas con el percentil 75 (`np.percentile` + `np.where`).
5. Armé tablas dinámicas con `pivot_table`: ingreso por mes y ciudad (con totales), número de ventas grandes y pequeñas por ciudad, y dinero y ventas por producto y ciudad.
6. Saqué las conclusiones con código, no escritas a mano.

## Resultados

- El **teclado** fue el que más unidades vendió (804), pero solo dejó el 15,9 % del dinero.
- El **monitor** quedó de último en unidades, pero dejó el 52,5 % del dinero.
- **Bogotá** fue la ciudad con más ingresos.
- **Febrero** fue el mes con más ingresos.

Lo que más me enseñó este proyecto es que vender más unidades no siempre es lo mismo que ganar más plata.

## Cómo correrlo

```bash
python analisis_ventas.py
```
