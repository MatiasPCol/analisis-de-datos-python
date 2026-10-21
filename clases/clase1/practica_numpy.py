import numpy as np

nombres = np.array(["GTA V", "Minecraft", "Hollow Knight", "Call of Duty", "FIFA"])
precios = np.array([45000, 80000, 35000, 120000, 65000])

juegos_nombre = nombres[(precios >= 40000) & (precios <= 100000)]
juegos_precio = precios[(precios >= 40000) & (precios <= 100000)]


juegos_dic = dict(zip(juegos_nombre, juegos_precio))

juego_maximo_precio = np.max(juegos_precio)
posicion_maximo = np.where(juegos_precio == juego_maximo_precio)[0][0]

juego_maximo = nombres[posicion_maximo]

print(f"El juego con mayor precio es el {juego_maximo} con un costo de ${juego_maximo_precio}\n")

for juego, precio in juegos_dic.items():
    print(f"Juego en rango: {juego}, Precio: {precio}")