import pandas as pd
import numpy as np

clientes = pd.DataFrame({
    "id": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 4],
    "nombre": ["  ana gómez", "LUIS PÉREZ ", "maría lópez", "Carlos Ruiz",
               "sofía díaz", "  PEDRO MORA", "laura castro", np.nan,
               "juan rojas ", "Camila Vega", "andrés silva", "Carlos Ruiz"],
    "ciudad": ["pereira", "Bogotá", "MEDELLIN", "Cali", "pereira ",
               "bogota", "Medellín", "Cali", "PEREIRA", "Bogotá", "cali", "Cali"],
    "edad": ["25", "34", "abc", "41", "29", "", "38", "50", "22", "31", "45", "41"],
    "compras": [120000, 85000, np.nan, 230000, 54000, 99000,
                np.nan, 150000, 47000, 310000, 76000, 230000],
    "registro": ["2026-01-15", "2026/02/03", "15-03-2026", "2026-04-10",
                 "2026-05-22", "2026-06-01", "fecha", "2026-07-19",
                 "2026-08-05", "2026-09-30", "2026-10-12", "2026-04-10"]
})

print(clientes.head(),"\n")
clientes.info()
print("\n",clientes.isnull().sum(),"\n")
print(clientes[clientes.duplicated()],"\n")

clientes["nombre"] = clientes["nombre"].str.strip().str.title()
clientes["ciudad"] = clientes["ciudad"].str.strip().str.title()

print(clientes[["nombre", "ciudad"]])
print(clientes["ciudad"].value_counts())

clientes["ciudad"] = clientes["ciudad"].replace({"Bogota": "Bogotá", "Medellin": "Medellín"})
print(clientes["ciudad"].value_counts())


clientes["edad"] = pd.to_numeric(clientes["edad"], errors="coerce")
print(clientes["edad"], '\n',clientes["edad"].isnull().sum())


clientes["edad"] = clientes["edad"].fillna(clientes["edad"].median())
clientes["edad"] = clientes["edad"].astype("int8")
print(clientes["edad"])
print(clientes["edad"].isnull().sum())

clientes["compras"] = (clientes["compras"].fillna(clientes["compras"].median())).astype("int32")

# elegi la mediana porque donde este una compra que resalte mucho esa elevaria el promedio y no seria tan nivelado
print(clientes["compras"])
print(clientes["compras"].isnull().sum())

clientes["registro_1"] = pd.to_datetime(clientes["registro"], errors="coerce")
print(clientes["registro_1"].isnull().sum())

clientes["registro_2"] = pd.to_datetime(clientes["registro"], errors="coerce", format="mixed")
print(clientes["registro_2"].isnull().sum())

print(clientes[["registro", "registro_2"]])
clientes["registro"] = clientes["registro_2"]
clientes = clientes.drop(columns=["registro_1", "registro_2"])
clientes["mes"] = clientes["registro"].dt.month.astype("UInt8")
print(clientes["mes"])

print(clientes.duplicated().sum())
clientes = clientes.drop_duplicates().reset_index(drop=True)
print(clientes.shape)
print(clientes["id"].is_unique)
print(clientes.head())

clientes["nombre"] = clientes["nombre"].fillna("Sin nombre")
print(clientes.isnull().sum())

clientes.to_csv("clientes_limpio.csv", index=False, encoding="utf-8-sig")
clientes.info()
