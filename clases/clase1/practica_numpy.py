import numpy as np

nombres = np.array(["GTA V", "Minecraft", "Hollow Knight", "Call of Duty", "FIFA"])
precios = np.array([45000, 80000, 35000, 120000, 65000])

caro = np.max(precios)
posicion_caro = np.where(precios == caro)[0][0]
juego_caro = nombres[posicion_caro]

barato = np.min(precios)
posicion_barato = np.where(precios == barato)[0][0]
juego_barato = nombres[posicion_barato]

promedio = np.mean(precios)
cantidad_juegos = np.size(nombres)

mayor50k = nombres[precios < 50000]

print(f"\nEl juego de mayor precio es el {juego_caro}, con un precio de ${caro}")
print(f"El juego de menor precio es el {juego_barato}, con un precio de ${barato}")
print(f"El precio promedio de los juegos es de ${promedio}")
print(f"La cantidad de juegos es de {cantidad_juegos}\n")
print(f"\nJuegos por menos de $50000")
for i in mayor50k:
    print(f"{i}")
