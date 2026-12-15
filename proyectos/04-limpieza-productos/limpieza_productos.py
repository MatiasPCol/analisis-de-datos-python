import numpy as np
import pandas as pd

productos = pd.DataFrame({
    "codigo": [101, 102, 103, 104, 105, 106, 104, 107, 108],
    "producto": ["  mouse inalámbrico", "TECLADO MECÁNICO", "monitor 24 pulgadas ",
                 "audífonos gamer", np.nan, "Silla Ergonómica",
                 "  Audífonos Gamer ", "parlante bluetooth", "webcam hd"],
    "categoria": ["periféricos", "Periféricos ", " pantallas", "audio", "accesorios",
                  "MUEBLES", "Audio", "audio ", "periféricos"],
    "precio": ["45000", "abc", "620000", "180000", "25000", "", "180000", "95000", "120000"],
    "stock": [30, 12, np.nan, 8, 50, 5, 8, np.nan, 15],
    "ingreso": ["2026-01-15", "15/02/2026", "2026-03-03", "2026-04-10", "dato malo",
                "May 20 2026", "2026/04/10", "2026-06-01", "2026/07/18"]
})

productos.info()
duplicados_antes = productos.duplicated().sum()
print(duplicados_antes)
print(productos.isnull().sum())
# 0 duplicados antes de limpiar el texto

productos["producto"] = productos["producto"].str.strip().str.title()
productos["categoria"] = productos["categoria"].str.strip().str.title()
productos["precio"] = (pd.to_numeric(productos["precio"], errors='coerce')).astype('UInt32')
productos["stock"] = productos["stock"].astype('UInt8')
productos["ingreso"] = pd.to_datetime(productos["ingreso"], errors="coerce", format="mixed")
productos = productos.drop_duplicates().reset_index(drop=True)
mediana = productos.groupby("categoria")["precio"].median()
productos["precio_mediana"] = productos["categoria"].map(mediana)
mediana_precio = productos["precio"].median()
productos["precio"] = productos["precio"].fillna(productos["precio_mediana"])
productos["precio"] = productos["precio"].fillna(mediana_precio)
productos = productos.drop(columns=["precio_mediana"])
productos["producto"] = productos["producto"].fillna("Sin nombre")

productos.to_csv("productos_limpio.csv", index=False, encoding="utf-8-sig")
productos.info()
print(productos[productos["producto"] == "Silla Ergonómica"])

# La Silla quedó con precio 107500, rellenado con la mediana general porque Muebles no tenía un precio real para calcular su mediana de categoría; se eligió la mediana por ser más robusta ante el valor extremo 620000, pero este relleno es una estimación y no representa el precio real de la Silla

# el numero de duplicados antes de organizar los textos era 0 y depues de organizarlos paso a ser 1 porque habian datos que estaban ocultos en los textos y en la columna ingreso, y al organizar los textos y normalizar ingreso se hicieron visibles y se eliminaron.

# elegi mediana porque es un valor que no se ve afectado por el valor extremo 620000, que elevaria mucho el promedio y lo alejaría del resto de los datos.
