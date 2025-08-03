#Programa: Tema2_11.py
#Propósito: Calcule las características geométricas de un canal trapezoidal. (Área y perímetro de mojado).
#Autor: Adrián Losada Álvarez
#Fecha: 17/09/2021

#Enunciado.
print("\nPrograma que calcula el área y el perímetro de un canal trapezoidal.\n")

#Importamos la raiz cuadrada del módulo math.
from math import sqrt

while True: #Generamos un bucle en el programa.

    try: #Le pedimos al programa que intente realizar las siguientes órdenes.

        #Petición de datos.
        ancho_inferior = float(input("¿Qué anchura inferior tiene el canal trapezoidal?\n"))
        ancho_superior = float(input("¿Qué anchura superior tiene el canal trapezoidal?\n"))
        altura = float(input("¿Qué altura tiene el canal trapezoidal?\n"))

        break #Si no hay problemas al realizar las ordenes, el bucle finaliza y se ignora la excepción.

    except ValueError: #Si hay algún problema, el programa realiza las siguientes acciones.

        print("\t**************************************")
        print("\t**Error, introduzca valores válidos.**") #Mostramos el error.
        print("\t**************************************")

        #Como al principio generamos el bucle, si la excepción se activa el bucle también y el programa volverá a empezar.

if ancho_inferior < 0 or ancho_superior < 0 or altura < 0: #Miramos si los valores introducidos son negativos.

    print("Por favor, introduzca un valor positivo para las medidas.") #Mostramos el mensaje.

else: #Si los valores introducidos son correctos, el programa sigue.

    #Aplicamos la fórmula para calcular el perímetro.
    perimetro = (ancho_inferior) + 2 * (sqrt((((ancho_superior - ancho_inferior) / 2) ** 2) + (altura ** 2)))

    #Aplicramos la fórmula para calcular el área.
    area = ((ancho_superior + ancho_inferior) / 2) * (altura)

    #Mostramos los resultados.
    print("El perímetro del canal trapezoidal es:",round(perimetro,3),"unidades, y su área es:",area,"unidades al cuadrado.")

#FIN