import pandas as pd
import numpy as np

rng = np.random.default_rng(42)
n = 1000


def titulo(texto):
    print(f"\n{'=' * 50}\n{texto}\n{'=' * 50}")


ventas = pd.DataFrame({
    "fecha": pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D"),
    "ciudad": rng.choice(["Pereira", "Cali", "Medellín", "Bogotá"], n),
    "producto": rng.choice(["Mouse", "Teclado", "Monitor", "Audífonos"], n),
    "cantidad": rng.integers(1, 6, n)
})
precios = pd.DataFrame({
    "producto": ["Mouse", "Teclado", "Monitor", "Audífonos"],
    "precio": [50, 80, 300, 120]
})

# Unión de ventas con precios (una fila por venta)
df = ventas.merge(precios, on="producto", how="left")
df["precio"] = df["precio"].astype("int64")
df["ciudad"] = df["ciudad"].astype("category")
df["producto"] = df["producto"].astype("category")
df["cantidad"] = df["cantidad"].astype("int8")
df["ingreso"] = df["cantidad"] * df["precio"]
df["mes"] = df["fecha"].dt.month.astype("int8")

umbral = np.percentile(df["ingreso"], 75)
df["tipo_venta"] = np.where(df["ingreso"] >= umbral, "grande", "pequeña")

dinero_recaudado_total = df["ingreso"].sum()
unidades_vendidas = int(df["cantidad"].sum())
numero_ventas = len(df)

meses = {
    1: "enero", 2: "febrero", 3: "marzo", 4: "abril",
    5: "mayo", 6: "junio", 7: "julio", 8: "agosto",
    9: "septiembre", 10: "octubre", 11: "noviembre", 12: "diciembre"
}
df["nombre_mes"] = df["mes"].map(meses)

resumen_meses_ciudades = df.pivot_table(
    index="mes",
    columns="ciudad",
    values="ingreso",
    aggfunc="sum",
    margins=True,
    margins_name="Total",
    observed=True
).rename(index=meses)

tipos_venta = df.pivot_table(
    index="ciudad",
    columns="tipo_venta",
    values="ingreso",
    aggfunc="count",
    observed=True
)
tipos_venta.loc["Total"] = tipos_venta.sum()

dinero_productos = df.pivot_table(
    index="ciudad",
    columns="producto",
    values="ingreso",
    aggfunc=["sum", "count"],
    margins=True,
    margins_name="Total",
    observed=True
)

tabla_productos = df.groupby("producto", as_index=False, observed=True).agg(
    cantidad=("cantidad", "sum"),
    dinero=("ingreso", "sum")
).sort_values(by="cantidad", ascending=False)

# Conclusiones: cada una sale de los datos, no está escrita a mano
producto_top = tabla_productos.iloc[0]
porcentaje_top = producto_top["dinero"] / dinero_recaudado_total * 100

dinero_por_ciudad = df.groupby("ciudad", observed=True)["ingreso"].sum()
ciudad_top = dinero_por_ciudad.idxmax()

dinero_por_mes = df.groupby("mes")["ingreso"].sum()
mes_top = meses[int(dinero_por_mes.idxmax())]

# Igual que la 1, pero ordenando por dinero en vez de unidades
productos_por_dinero = tabla_productos.sort_values(by="dinero", ascending=False)
producto_rico = productos_por_dinero.iloc[0]
porcentaje_rico = producto_rico["dinero"] / dinero_recaudado_total * 100
puesto_unidades = tabla_productos["producto"].tolist().index(producto_rico["producto"]) + 1

# ---------- Impresión ----------
titulo("Resumen meses y ciudades")
print(resumen_meses_ciudades)

titulo("Tipos de venta (cantidad de ventas)")
print(tipos_venta)

titulo("Datos por producto y ciudad")
print("Dinero recaudado (sum):")
print(dinero_productos["sum"])
print("\nNúmero de ventas (count):")
print(dinero_productos["count"])

titulo("Totales")
print(f"Dinero recaudado en total: ${dinero_recaudado_total:,.0f}")
print(f"Unidades vendidas:         {unidades_vendidas:,}")
print(f"Número de ventas:          {numero_ventas:,}")

titulo("Conclusiones")
print(f"1. El producto que más unidades vendió fue {producto_top['producto'].lower()}: "
    f"{int(producto_top['cantidad']):,} unidades, "
    f"${producto_top['dinero']:,.0f} recaudados ({porcentaje_top:.1f}% del total).")
print(f"2. La ciudad con más ingresos fue {ciudad_top}: "
    f"${dinero_por_ciudad.max():,.0f}.")
print(f"3. El mes con más ingresos fue {mes_top}: "
    f"${dinero_por_mes.max():,.0f}.")
print(f"4. El producto que más dinero dejó fue {producto_rico['producto'].lower()}: "
    f"${producto_rico['dinero']:,.0f} ({porcentaje_rico:.1f}% del total), "
    f"aunque quedó en el puesto {puesto_unidades} de {len(tabla_productos)} en unidades vendidas.")
