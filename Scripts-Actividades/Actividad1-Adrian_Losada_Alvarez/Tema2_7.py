#Programa: Tema2_7.py
#Propósito: Escriba un programa en Python que calcule la siguiente expresión trigonométrica: (sin x * cos x) / (tan x)
#Autor: Adrián Losada Álvarez
#Fecha: 16/09/2021

#Enunciado.
print("\nPrograma que calcula la expresión trigonométrica: (sin x * cos x) / (tan x)\n")

#Importamos el módulo de math.
from math import *

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        grados = float(input("¿Con que ángulo desea trabajar? (En grados)\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t******************************************************")
        print("\t**Error, introduzca un valor válido para los grados.**") #Mostramos el error.
        print("\t******************************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

if grados <= 0: #Miramos si el valor introducido es negativo o 0.

    print("Por favor, introduzca valores positivos distintos a cero.") #Mostramos el error.

else: #Si el valor introducido es correcto el programa sigue.

    #Conversión de grados a radianes.
    radianes = (grados * pi) / 180

    #Aplicamos la fórmula.
    resultado = ((sin(radianes) * cos(radianes)) / tan(radianes))

    #Mostramos el resultado de la operación.
    print("El resultado de la operación es:\n", round(resultado,3))

#FIN