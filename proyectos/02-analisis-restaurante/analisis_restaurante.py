import pandas as pd
import numpy as np

rng = np.random.default_rng(7)
n = 5_000
platos = ["Bandeja paisa", "Ajiaco", "Hamburguesa", "Pizza", "Ensalada"]
propinas = np.array([0, 5, 10, 15], dtype=np.int8)
meseros = ["Andrés", "Camila", "Julián", "Sara"]
pedidos = pd.DataFrame({
    "fecha": pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D"),
    "hora": rng.integers(11, 23, n, dtype=np.int8),
    "mesero": pd.Categorical.from_codes(rng.integers(0, len(meseros), size=n, dtype=np.int8), categories=meseros),
    "plato": pd.Categorical.from_codes(rng.integers(0, len(platos), size=n, dtype=np.int8), categories=platos),
    "cantidad": rng.integers(1, 5,size=n, dtype=np.int8),
    "propina_pct": propinas[rng.integers(0, len(propinas), size=n, dtype=np.int8)],
})

menu = pd.DataFrame({
    "plato": pd.Series(
        ["Bandeja paisa", "Ajiaco", "Hamburguesa", "Pizza", "Ensalada"],
        dtype="category",
    ),
    "precio plato": pd.Series(
        [32000, 28000, 25000, 30000, 18000],
        dtype="uint16",
    ),
})

def titulo(texto):
    print(f"\n{'=' * 50}\n{texto}\n{'=' * 50}")

df = pedidos.merge(menu, on="plato", how="left")
df["subtotal"] = (df["cantidad"] * df["precio plato"]).astype("int32")
df["propina"] = ((df["subtotal"] * df["propina_pct"]) / 100).astype("int16")
df["total"] = (df["subtotal"] + df["propina"]).astype("int32")
df["mes"] = df["fecha"].dt.month.astype("int8")
pedidos.info()
tabla_platos = df.groupby("plato", as_index=False).agg(
    unidades= ("cantidad", "sum"),
    dinero= ("total", "sum")
)

""" podemos ver q no siempre el que siempre se pide mas es el que recibe mas ingresos
    plato          unidades  dinero
0         Ajiaco   2491      75210800
1  Bandeja paisa   2436      83625600
2       Ensalada   2565      49691700
3    Hamburguesa   2571      69142500
4          Pizza   2446      78733500
"""

mesero_mas_propina = df.groupby("mesero").agg(
    promedio=("propina", "mean"),
    total=("propina", "sum")
)
print(f"\nEl mesero con el promedio mas alto en propina fue {mesero_mas_propina["promedio"].idxmax()}\n")
print(f"\nEl mesero con el promedio mas alto en propina total fue {mesero_mas_propina["total"].idxmax()}\n\n")
print(mesero_mas_propina["promedio"].idxmax() == mesero_mas_propina["total"].idxmax())

condiciones = [
    (df["hora"].isin(range(11, 16))),
    (df["hora"].isin(range(16, 19))),
    (df["hora"].isin(range(19, 23)))
]

resultados = [
    "almuerzo",
    "tarde",
    "noche"
]

df["franja"] = np.select(condiciones, resultados, default="sin clasificar")

com_franjas = df.groupby("franja", as_index=False)["total"].sum().sort_values(by="total", ascending=False)
print(f"\nLa franja en la que entra mas dinero es en la de {com_franjas['franja'].iloc[0]}, adquiriendo un total de ${com_franjas["total"].iloc[0]:,} pesos\n\n")

tabla = df.pivot_table(
    index="franja",
    columns="plato",
    values="total",
    aggfunc="sum",
    margins=True,
    margins_name="Total",
    observed=True
)
print(tabla)

mes = {
    1: "Enero",
    2: "Febrero",
    3: "Marzo",
    4: "Abril",
    5: "Mayo",
    6: "Junio",
    7: "Julio",
    8: "Agosto",
    9: "Septiembre",
    10: "Octubre",
    11: "Noviembre",
    12: "Diciembre"
}
df["nombre_mes"] = df["mes"].map(mes)

total_por_mes = df.groupby("nombre_mes", as_index=False)["total"].sum().sort_values(by="total", ascending=False)
print(f"El peor mes fue el de {total_por_mes['nombre_mes'].iloc[-1]} con un total de ${total_por_mes['total'].iloc[-1]:,} pesos\n\n")
print(f"El mejor mes fue el de {total_por_mes['nombre_mes'].iloc[0]} con un total de ${total_por_mes['total'].iloc[0]:,} pesos\n\n")

titulo("CONCLUSIONES")

print(f"El plato que más dinero generó fue {tabla_platos['plato'].iloc[tabla_platos['dinero'].idxmax()]} con un total de ${tabla_platos['dinero'].max():,} pesos\n\n")
print(f"El plato que más unidades vendió fue {tabla_platos['plato'].iloc[tabla_platos['unidades'].idxmax()]} con un total de {tabla_platos['unidades'].max():,} unidades\n\n")
print(f"El mesero que más propina total recibió fue {mesero_mas_propina['total'].idxmax()} con un total de ${mesero_mas_propina['total'].max():,} pesos\n\n")
print(f"El mesero que más propina promedio recibió fue {mesero_mas_propina['promedio'].idxmax()} con un promedio de ${mesero_mas_propina['promedio'].max():,.2f} pesos\n\n")

tabla.to_csv("tabla_resultados.csv", index=True, encoding="utf-8-sig")
tabla_platos.to_csv("tabla_platos.csv", index=False, encoding="utf-8-sig")
mesero_mas_propina.to_csv("mesero_mas_propina.csv", index=True, encoding="utf-8-sig")
total_por_mes.to_csv("total_por_mes.csv", index=False, encoding="utf-8-sig")
