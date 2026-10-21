import numpy as np

nombres = np.array(["GTA V", "Minecraft", "Hollow Knight", "Call of Duty", "FIFA"])
precios = np.array([45000, 80000, 35000, 120000, 65000])
unidades_vendidas = np.array([12, 8, 20, 5, 15])

ingresos = precios * unidades_vendidas
promedio_unidades = np.mean(unidades_vendidas)

posicion_mas_vendido = np.argmax(ingresos)
nombre_mas_vendido = nombres[posicion_mas_vendido]
dinero_mas_vendido = ingresos[posicion_mas_vendido]

print(f"El juego más vendido es {nombre_mas_vendido} generando ${dinero_mas_vendido}")
print(f"El ingreso total de todos los juegos es de ${ingresos.sum()}")
print(f"El promedio de unidades vendidas es: {promedio_unidades}")

sobre_promedio = unidades_vendidas > promedio_unidades
juegos_sobre_promedio = nombres[sobre_promedio]
unidades_sobre_promedio = unidades_vendidas[sobre_promedio]

print("Los videojuegos que superan el promedio son:")
print("Nombres:", *juegos_sobre_promedio)
print("Unidades vendidas:", *unidades_sobre_promedio)