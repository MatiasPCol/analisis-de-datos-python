# 02 · Análisis de un restaurante

Analizar un año de pedidos de un restaurante: qué platos dejan más dinero, qué mesero recibe más propina, en qué franja del día entra más plata y cuál fue el mejor y el peor mes.

## Datos

5.000 pedidos simulados de 2026 (`np.random.default_rng(7)`) con hora, mesero, plato, cantidad y porcentaje de propina (0, 5, 10 o 15 %). Los precios de los platos van en un menú aparte.

## Qué hice

1. Uní los pedidos con el menú (`merge`) y calculé subtotal, propina y total, ajustando los tipos de datos (`uint16`, `int16`, `int32`).
2. Resumí por plato con `agg`: unidades vendidas y dinero.
3. Comparé la propina promedio y la propina total de cada mesero con `idxmax`.
4. Clasifiqué cada pedido en almuerzo, tarde o noche según la hora, con `np.select`.
5. Hice una `pivot_table` de dinero por franja y plato, con fila y columna de totales (`margins=True`).
6. Saqué el mejor y el peor mes con `dt.month` y un diccionario con `map`.
7. Guardé las tablas en CSV con `utf-8-sig`, para que Excel muestre bien las tildes.

## Resultados

- La **bandeja paisa** fue el plato que más dinero dejó, aunque la **hamburguesa** vendió más unidades.
- El **almuerzo** es la franja en la que más dinero entra.
- **Andrés** fue el mesero con más propina, tanto en total como en promedio.
- **Octubre** fue el mejor mes y **febrero** el peor, en parte porque tiene menos días.

## Archivos

| Archivo | Contenido |
|---------|-----------|
| `tabla_resultados.csv` | Dinero por franja y plato, con totales |
| `tabla_platos.csv` | Unidades y dinero por plato |
| `mesero_mas_propina.csv` | Propina promedio y total por mesero |
| `total_por_mes.csv` | Dinero por mes, de mayor a menor |

## Cómo correrlo

```bash
python analisis_restaurante.py
```
