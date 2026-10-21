import numpy as np

nombres = np.array(["GTA V", "Minecraft", "Hollow Knight", "Call of Duty", "FIFA"])
precios = np.array([45000, 80000, 35000, 120000, 65000])
unidades_vendidas = np.array([12, 8, 20, 5, 15])

ingresos = precios * unidades_vendidas

juego_mas_vendido = np.max(unidades_vendidas)
posicion_mas_vendido = np.where(unidades_vendidas == juego_mas_vendido)[0][0]
nombre_mas_vendido = nombres[posicion_mas_vendido]
dinero_mas_vendido = ingresos[posicion_mas_vendido]

print(f"El juego más vendido es {nombre_mas_vendido} generando ${dinero_mas_vendido}")

print(f"El ingreso total de todos los juegos es de ${sum(ingresos)}")