import pandas as pd

ventas = pd.DataFrame({
    "venta_id": range(1, 13),
    "vendedor": ["Ana","Luis","Ana","Sara","Luis","Sara","Ana","Luis","Sara","Ana","Luis","Sara"],
    "precio":   [50, 55, 48, 52, 60, 47, 53, 900, 51, 49, 58, 54],
    "cantidad": [2, 3, 1, 2, 2, 3, 80, 1, 2, 3, 1, 2]
})

ventas["ingreso"] = ventas["precio"] * ventas["cantidad"]

for col in ventas:
    if not pd.api.types.is_numeric_dtype(ventas[col]) or col == "venta_id":
        continue
    print(f"---- {col} ----")
    print(f"{ventas[col].describe()}\n")
    print(f"fila sospechosa\n {ventas.loc[ventas[col].idxmax()]}")

#lo que pasa es que los datos de luis elevan el promedio de la columna precio porque son extremadamente altos mientras que en la columna de cantidad se eleva el promedio por ana con su gran cantidad de vender y el 50% busca es el dato intermedio entre un punto y el otro, no lleva una cuenta de 1, 2, 3 ordena los datos buscando una mediana y Ana infla ingreso

#si fuera 9000 no pasaria casi nada porque es como comparar 1 10 100000 el 50% busca es el dato central y lanzaria 10

cantidad_ventas = ventas["vendedor"].value_counts()
maximo = cantidad_ventas.max()
print(cantidad_ventas[cantidad_ventas == maximo])
