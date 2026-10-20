import numpy as np

nombres = np.array(["GTA V", "Minecraft", "Hollow Knight", "Call of Duty", "FIFA"])
precios = np.array([45000, 80000, 35000, 120000, 65000])

total = np.sum(precios)
promedio = np.mean(precios)
mas_caro = np.max(precios)
mas_bajo = np.min(precios)
cantidad_numeros = np.size(precios)

print(f"El total del precio es de: {total}")
print(f"El promedio es de: {int(promedio)}")
print(f"El precio mas caro es de: {mas_caro}")
print(f"El mas bajo es de: {mas_bajo}")
print(f"La cantidad de precios es de: {cantidad_numeros}")

posicion = np.where(precios == mas_caro)[0][0]
nombre_caro = nombres[posicion]
print(nombre_caro)
print(posicion)